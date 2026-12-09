#!/usr/bin/env python3
"""Proof-check all ForTheL files (*.ftl.tex) of a folder with Naproche.

Every file is checked in its own Naproche run, as in Isabelle/jEdit: files
brought in by [read ...] are parsed and trusted, not proved again.

Usage examples
  python3 naproche_check.py wiedijk/theorems
  python3 naproche_check.py -r wiedijk/library          # with subfolders
  python3 naproche_check.py -r -j 2 wiedijk             # two runs in parallel
  python3 naproche_check.py --all wiedijk/theorems      # ignore the checksums
  python3 naproche_check.py --list -r wiedijk           # only show what would run

Where Naproche and the provers come from (first match wins):
  1. the options --naproche, --vampire, --eprover;
  2. the environment variables NAPROCHE (or NAPROCHE_EXE), NAPROCHE_VAMPIRE,
     NAPROCHE_EPROVER, NAPROCHE_SPASS;
  3. the settings of Isabelle (isabelle getenv NAPROCHE_EXE ...), with the
     isabelle executable from --isabelle, from ISABELLE, from the PATH, or
     /Applications/Isabelle*.app/bin/isabelle (the newest).

[read \\path{...}] paths are relative to a root folder. For every file the
script takes the nearest folder above it from which all of its [read] paths
exist (for the Wiedijk files: the folder that contains "wiedijk"); --root
fixes it. Naproche is run in that folder with NAPROCHE_FORMALIZATIONS set to it.

Logs go to <folder>/logs (or --logdir): one .log per file, a .sum with a
checksum after a successful run, and summary.txt. A file whose own text, the
texts of all files it reads and the toolchain are unchanged since its last
successful run is skipped (use --all to check it again). Like check.sh, a run
that ends with "No prover response" is repeated (up to three runs).

Exit status: 0 if every file was verified (or skipped as unchanged), 1 otherwise.
Only the Python standard library is used (Python 3.8 or later).
"""

import argparse
import concurrent.futures
import glob
import hashlib
import os
import re
import shutil
import subprocess
import sys
import threading
import time

READ_RE = re.compile(r'\[read\s+(?:\\path\{([^}]*)\}|([^\]\s]+))\s*\]')
VERDICT_RE = re.compile(r'verification (successful|failed)')
GOALS_RE = re.compile(r'\[Main\] sections \d+ - goals (\d+)')
ERROR_RE = re.compile(r'Error: \(line (\d+), column (\d+)\)')
SUFFIX = '.ftl.tex'
print_lock = threading.Lock()


def say(*a):
    with print_lock:
        print(*a, flush=True)


def strip_comments(text):
    # remove LaTeX comments (an unescaped % up to the end of the line)
    return re.sub(r'(?<!\\)%.*', '', text)


def read_paths(path):
    try:
        text = strip_comments(open(path, encoding='utf-8', errors='replace').read())
    except OSError:
        return []
    return [m.group(1) or m.group(2) for m in READ_RE.finditer(text)]


def find_root(path, fixed_root=None):
    """The folder relative to which the [read] paths of the file exist."""
    if fixed_root:
        return fixed_root
    reads = read_paths(path)
    d = os.path.dirname(os.path.abspath(path))
    if not reads:
        return d
    a = d
    while True:
        if all(os.path.isfile(os.path.join(a, r)) for r in reads):
            return a
        parent = os.path.dirname(a)
        if parent == a:
            return None
        a = parent


def closure(path, root, memo):
    """All files that the file reads, directly or indirectly (absolute paths), and itself."""
    path = os.path.abspath(path)
    if path in memo:
        return memo[path]
    memo[path] = {path}
    result = {path}
    for r in read_paths(path):
        q = os.path.join(root, r)
        if os.path.isfile(q):
            result |= closure(q, root, memo)
    memo[path] = result
    return result


def sha256_file(path, h=None):
    h = h or hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h


def find_isabelle(opt):
    if opt:
        return opt
    if os.environ.get('ISABELLE'):
        return os.environ['ISABELLE']
    w = shutil.which('isabelle')
    if w:
        return w
    apps = sorted(glob.glob('/Applications/Isabelle*.app/bin/isabelle'))
    return apps[-1] if apps else None


def isabelle_settings(isabelle, names):
    try:
        out = subprocess.run([isabelle, 'getenv'] + names, capture_output=True, text=True, timeout=120).stdout
    except (OSError, subprocess.TimeoutExpired):
        return {}
    vals = {}
    for line in out.splitlines():
        if '=' in line:
            k, v = line.split('=', 1)
            if v:
                vals[k] = v
    return vals


def toolchain(args):
    names = ['NAPROCHE_EXE', 'NAPROCHE_HOME', 'NAPROCHE_VAMPIRE', 'NAPROCHE_EPROVER', 'NAPROCHE_SPASS']
    env = {}
    need_isabelle = not (args.naproche or os.environ.get('NAPROCHE') or os.environ.get('NAPROCHE_EXE'))
    isa = {}
    if need_isabelle or not (args.vampire or os.environ.get('NAPROCHE_VAMPIRE')):
        isabelle = find_isabelle(args.isabelle)
        if isabelle:
            isa = isabelle_settings(isabelle, names)
    exe = args.naproche or os.environ.get('NAPROCHE') or os.environ.get('NAPROCHE_EXE') or isa.get('NAPROCHE_EXE')
    env['NAPROCHE_VAMPIRE'] = args.vampire or os.environ.get('NAPROCHE_VAMPIRE') or isa.get('NAPROCHE_VAMPIRE', '')
    env['NAPROCHE_EPROVER'] = args.eprover or os.environ.get('NAPROCHE_EPROVER') or isa.get('NAPROCHE_EPROVER', '')
    env['NAPROCHE_SPASS'] = os.environ.get('NAPROCHE_SPASS') or isa.get('NAPROCHE_SPASS', '')
    home = os.environ.get('NAPROCHE_HOME') or isa.get('NAPROCHE_HOME')
    if home:
        env['NAPROCHE_HOME'] = home
    return exe, env


def tool_hash(exe, env):
    h = hashlib.sha256()
    for p in [exe, env.get('NAPROCHE_VAMPIRE'), env.get('NAPROCHE_EPROVER')]:
        if p and os.path.isfile(p):
            sha256_file(p, h)
        else:
            h.update((p or '').encode())
    return h.hexdigest()


def file_checksum(path, root, tools):
    h = hashlib.sha256(tools.encode())
    for p in sorted(closure(path, root, {})):
        h.update(('== ' + os.path.relpath(p, root) + '\n').encode())
        sha256_file(p, h)
    return h.hexdigest()


def log_name(path, folder):
    rel = os.path.relpath(path, folder)
    return rel[:-len(SUFFIX)].replace(os.sep, '--') if rel.endswith(SUFFIX) else rel.replace(os.sep, '--')


def parse_log(text):
    verdicts = VERDICT_RE.findall(text)
    goals = GOALS_RE.findall(text)
    first_error = None
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = ERROR_RE.search(line)
        if m:
            goal = ''
            for j in range(i - 1, max(i - 6, -1), -1):
                if lines[j].startswith('goal:'):
                    goal = lines[j][5:].strip()
                    break
            first_error = 'line %s: %s' % (m.group(1), goal or line.strip())
            break
    if first_error is None:
        for line in lines:
            if 'Error' in line or 'error' in line:
                first_error = line.strip()[:200]
                break
    return (verdicts[-1] if verdicts else None), (int(goals[-1]) if goals else None), first_error


def fmt_time(s):
    s = int(round(s))
    return '%d:%02d:%02d' % (s // 3600, s % 3600 // 60, s % 60) if s >= 3600 else '%d:%02d' % (s // 60, s % 60)


def check_one(job, exe, env_extra, args, procs):
    path, root, log, sumfile, csum = job['path'], job['root'], job['log'], job['sum'], job['csum']
    rel = os.path.relpath(path, root)
    env = dict(os.environ)
    env.update({k: v for k, v in env_extra.items() if v})
    env['NAPROCHE_FORMALIZATIONS'] = root
    if os.path.exists(sumfile):
        os.remove(sumfile)
    start = time.time()
    status = None
    for attempt in range(1, 4):
        with open(log, 'w') as out:
            p = subprocess.Popen([exe, '--dialect=tex', rel], cwd=root, env=env, stdout=out, stderr=subprocess.STDOUT)
            procs.add(p)
            try:
                p.wait(timeout=args.timeout)
                status = None
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
                status = 'timeout'
            finally:
                procs.discard(p)
        text = open(log, errors='replace').read()
        if status == 'timeout' or 'No prover response' not in text:
            break
        say('   (no prover response in %s, run %d; repeating)' % (job['name'], attempt))
    elapsed = time.time() - start
    verdict, goals, err = parse_log(text)
    if status == 'timeout':
        result = 'timeout'
    elif verdict == 'successful':
        result = 'successful'
        with open(sumfile, 'w') as f:
            f.write(csum + '\n')
    elif verdict == 'failed':
        result = 'FAILED'
    else:
        result = 'ERROR (rc %s)' % p.returncode
        if p.returncode and p.returncode < 0:
            result = 'KILLED (signal %d)' % -p.returncode
    return dict(job, result=result, goals=goals, error=err, time=elapsed)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('folder', help='folder with the *.ftl.tex files')
    ap.add_argument('-r', '--recursive', action='store_true', help='also the files in subfolders')
    ap.add_argument('-j', '--jobs', type=int, default=1, help='number of parallel Naproche runs (default 1; each run may need about 2 GB)')
    ap.add_argument('--all', action='store_true', help='check every file, also unchanged ones')
    ap.add_argument('--list', action='store_true', help='only list the files in checking order and whether they would be skipped')
    ap.add_argument('--timeout', type=float, default=None, help='seconds after which a run is stopped (default: none)')
    ap.add_argument('--root', help='folder relative to which [read] paths are resolved (default: found per file)')
    ap.add_argument('--logdir', help='folder for logs and checksums (default: <folder>/logs)')
    ap.add_argument('--naproche', help='Naproche executable')
    ap.add_argument('--vampire', help='vampire executable')
    ap.add_argument('--eprover', help='eprover executable')
    ap.add_argument('--isabelle', help='isabelle executable (to read the Naproche settings)')
    args = ap.parse_args()

    folder = os.path.abspath(args.folder)
    if not os.path.isdir(folder):
        sys.exit('not a folder: ' + args.folder)
    logdir = os.path.abspath(args.logdir or os.path.join(folder, 'logs'))
    pattern = os.path.join(folder, '**', '*' + SUFFIX) if args.recursive else os.path.join(folder, '*' + SUFFIX)
    files = sorted(p for p in glob.glob(pattern, recursive=args.recursive)
                   if not os.path.abspath(p).startswith(logdir + os.sep))
    if not files:
        sys.exit('no *%s files in %s' % (SUFFIX, folder))

    exe, env_extra = toolchain(args)
    if not args.list:
        if not exe or not os.path.isfile(exe):
            sys.exit('Naproche executable not found (give --naproche, set NAPROCHE, or --isabelle)')
        if not env_extra.get('NAPROCHE_VAMPIRE'):
            print('warning: no vampire executable known (give --vampire or set NAPROCHE_VAMPIRE)')
    tools = tool_hash(exe, env_extra) if exe else ''
    fixed_root = os.path.abspath(args.root) if args.root else None

    # jobs in dependency order: a file after the files of the folder that it reads
    jobs, roots = {}, {}
    for p in files:
        root = find_root(p, fixed_root)
        if root is None:
            say('cannot resolve the [read] paths of %s; give --root' % os.path.relpath(p, folder))
            root = os.path.dirname(os.path.abspath(p))
        roots[os.path.abspath(p)] = root
    order, seen = [], set()
    selected = set(roots)

    def visit(p):
        if p in seen:
            return
        seen.add(p)
        for d in sorted(closure(p, roots[p], {})):
            if d != p and d in selected:
                visit(d)
        order.append(p)
    for p in sorted(selected):
        visit(p)

    os.makedirs(logdir, exist_ok=True)
    todo, skipped = [], []
    for p in order:
        name = log_name(p, folder)
        job = dict(path=p, root=roots[p], name=name, log=os.path.join(logdir, name + '.log'),
                   sum=os.path.join(logdir, name + '.sum'))
        job['csum'] = file_checksum(p, job['root'], tools)
        unchanged = False
        if not args.all and os.path.exists(job['sum']) and os.path.exists(job['log']):
            prev = open(job['sum']).read().strip()
            verdict, goals, _ = parse_log(open(job['log'], errors='replace').read())
            if prev == job['csum'] and verdict == 'successful':
                unchanged = True
                job.update(result='unchanged', goals=goals, error=None, time=0.0)
        (skipped if unchanged else todo).append(job)

    if args.list:
        skip = set(j['path'] for j in skipped)
        for p in order:
            say('%-60s %s' % (os.path.relpath(p, folder), 'skip (unchanged)' if p in skip else 'check'))
        say('%d to check, %d unchanged; Naproche: %s' % (len(todo), len(skipped), exe or 'not found'))
        return 0

    say('Naproche: %s' % exe)
    say('vampire:  %s' % (env_extra.get('NAPROCHE_VAMPIRE') or '-'))
    say('eprover:  %s' % (env_extra.get('NAPROCHE_EPROVER') or '-'))
    say('%d files: %d to check, %d unchanged; logs in %s' % (len(order), len(todo), len(skipped), logdir))
    results = {j['path']: j for j in skipped}
    procs = set()
    t0 = time.time()
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            futs = {}
            for j in todo:
                futs[pool.submit(check_one, j, exe, env_extra, args, procs)] = j
            done = 0
            for f in concurrent.futures.as_completed(futs):
                r = f.result()
                done += 1
                results[r['path']] = r
                say('[%d/%d] %-44s %-12s %6s goals  %s%s' % (
                    done, len(todo), os.path.relpath(r['path'], folder), r['result'],
                    r['goals'] if r['goals'] is not None else '-', fmt_time(r['time']),
                    ('\n        ' + r['error']) if r['result'] != 'successful' and r['error'] else ''))
    except KeyboardInterrupt:
        for p in list(procs):
            p.kill()
        say('interrupted')
        return 1

    rows = [results[p] for p in order if p in results]
    bad = [r for r in rows if r['result'] not in ('successful', 'unchanged')]
    total_goals = sum(r['goals'] or 0 for r in rows)
    lines = ['%-50s %-14s %7s %9s' % ('file', 'result', 'goals', 'time')]
    for r in rows:
        lines.append('%-50s %-14s %7s %9s' % (os.path.relpath(r['path'], folder), r['result'],
                                             r['goals'] if r['goals'] is not None else '-',
                                             fmt_time(r['time']) if r['result'] != 'unchanged' else ''))
        if r in bad and r['error']:
            lines.append('    ' + r['error'])
    lines.append('%d files, %d goals; %d checked, %d unchanged, %d not verified; elapsed %s' % (
        len(rows), total_goals, len(todo), len(skipped), len(bad), fmt_time(time.time() - t0)))
    summary = '\n'.join(lines)
    with open(os.path.join(logdir, 'summary.txt'), 'w') as f:
        f.write(summary + '\n')
    say('\n' + summary)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
