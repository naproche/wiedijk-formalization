#!/usr/bin/env python3
"""Check the Wiedijk library with Naproche, E and Vampire of an Isabelle release.

Run it in this folder (wiedijk/isabelle-check); the folder above must be
called "wiedijk".

  python3 run_check.py --try      trial: 8 small files (a few minutes)
  python3 run_check.py            check all files
  python3 run_check.py --status   show the state (from a second Terminal window)

The run can be stopped at any time with Ctrl-C. The same command continues
it later: files that were verified with the same text and the same programs
are not checked again.

Every file is checked in its own Naproche run, with Naproche's default
options, as "isabelle naproche_test" does it. Files brought in by [read ...]
are parsed and trusted there; they are checked in their own run.

Options:
  -j N              number of parallel runs (default: from the processor)
  --memory N        GB that all runs together may use (default: installed
                    memory minus 7)
  --isabelle PATH   the Isabelle to use, e.g. /Applications/Isabelle2026.app
                    (default: the newest one found)
  --only TEXT       only files whose name contains TEXT
  --eprover-only    only files that use E
  --fresh           forget the results of earlier runs

Results are in the folder "results": REPORT.md, state.json and logs/.
Only the Python standard library is used (Python 3.8 or later).
"""
import argparse
import glob
import hashlib
import json
import os
import platform
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))     # estimates.tsv and results
ROOT = os.path.dirname(os.path.dirname(HERE))         # the folder that contains "wiedijk"
SUFFIX = '.ftl.tex'
READ = re.compile(r'\[read\s+(?:\\path\{([^}]*)\}|([^\]\s]+))\s*\]')
TRY = ['library/basis/sets', 'library/basis/functions', 'library/basis/natural-numbers',
       'library/set-theory/fixed-points', 'library/combinatorics/set-sums',
       'library/analysis/inside-intervals', 'theorems/001-irrationality-of-sqrt-2',
       'theorems/063-cantors-theorem']


def run(cmd, timeout=120):
    try:
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
                           universal_newlines=True, errors='replace')
        return p.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ''


def number(cmd, default):
    s = run(cmd)
    return int(s) if s.isdigit() else default


def fmt(s):
    s = int(round(s))
    if s >= 3600:
        return '%d h %02d min' % (s // 3600, s % 3600 // 60)
    return '%d min %02d s' % (s // 60, s % 60) if s >= 60 else '%d s' % s


# ---------------------------------------------------------------- the programs

def find_isabelle(opt):
    if opt:
        p = os.path.expanduser(opt)
        for q in (os.path.join(p, 'bin', 'isabelle'), p):
            if os.path.isfile(q):
                return q
        sys.exit('No Isabelle found in ' + opt)
    pats = ['/Applications/Isabelle*.app', '~/Applications/Isabelle*.app', '~/Isabelle/Isabelle*.app',
            '~/Desktop/Isabelle*.app', '~/Downloads/Isabelle*.app', '~/A/Isabelle*.app', '~/Isabelle20*']
    found = [os.path.join(p, 'bin', 'isabelle') for pat in pats for p in glob.glob(os.path.expanduser(pat))]
    found = [p for p in found if os.path.isfile(p)]

    def key(p):
        name = os.path.basename(os.path.dirname(os.path.dirname(p)))
        return [int(x) for x in re.findall(r'\d+', name)]
    if found:
        return max(found, key=key)
    w = shutil.which('isabelle')
    if w:
        return w
    sys.exit('No Isabelle found. Give its place, for example\n'
             '  python3 run_check.py --isabelle /Applications/Isabelle2026.app')


def programs(opt):
    isabelle = find_isabelle(opt)
    names = ['NAPROCHE_EXE', 'NAPROCHE_HOME', 'NAPROCHE_EPROVER', 'NAPROCHE_VAMPIRE', 'NAPROCHE_SPASS',
             'ISABELLE_IDENTIFIER', 'E_HOME', 'VAMPIRE_HOME']
    env = {}
    for line in run([isabelle, 'getenv'] + names, 300).splitlines():
        if '=' in line:
            k, v = line.split('=', 1)
            env[k] = v
    for k in ('NAPROCHE_EXE', 'NAPROCHE_EPROVER', 'NAPROCHE_VAMPIRE'):
        p = env.get(k, '')
        if not os.path.isfile(p):
            sys.exit('%s does not give a program (%r = %r).\nIf this Isabelle was just installed, start it once '
                     'and open a Naproche file, then try again.' % (isabelle, k, p))
    tools = []
    for title, k in (('Naproche', 'NAPROCHE_EXE'), ('E', 'NAPROCHE_EPROVER'), ('Vampire', 'NAPROCHE_VAMPIRE')):
        p = env[k]
        version = ''
        if title != 'Naproche':
            out = run([p, '--version'])
            version = out.splitlines()[0] if out else 'does not start'
        else:
            m = re.search(r'naproche-[0-9a-z]+', p)
            version = m.group(0) if m else ''
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        tools.append(dict(name=title, version=version, path=p, sha256=h))
    info = dict(isabelle=isabelle, identifier=env.get('ISABELLE_IDENTIFIER') or '?', tools=tools)
    return env, info


def machine():
    if platform.system() == 'Darwin':
        # cores that are not efficiency cores
        fast = 0
        for i in range(number(['sysctl', '-n', 'hw.nperflevels'], 1)):
            if run(['sysctl', '-n', 'hw.perflevel%d.name' % i]) != 'Efficiency':
                fast += number(['sysctl', '-n', 'hw.perflevel%d.physicalcpu' % i], 0)
        return dict(processor=run(['sysctl', '-n', 'machdep.cpu.brand_string']),
                    model=run(['sysctl', '-n', 'hw.model']),
                    system='macOS ' + run(['sw_vers', '-productVersion']),
                    memory=number(['sysctl', '-n', 'hw.memsize'], 16 << 30) / float(1 << 30),
                    cores=number(['sysctl', '-n', 'hw.physicalcpu'], 4),
                    fast=fast or 4)
    mem = os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES') / float(1 << 30)
    n = os.cpu_count() or 1
    return dict(processor=platform.processor(), model='', system=platform.platform(), memory=mem, cores=n, fast=n)


# ---------------------------------------------------------------- the files

def load_files():
    est = []
    for line in open(os.path.join(HERE, 'estimates.tsv'), encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            f, t, s = line.rstrip('\n').split('\t')
            est.append((f, float(t), int(s)))
    texts, reads, hashes = {}, {}, {}

    def scan(rel):
        if rel in reads:
            return
        with open(os.path.join(ROOT, rel), 'rb') as fh:
            data = fh.read()
        hashes[rel] = hashlib.sha256(data).hexdigest()
        t = re.sub(r'(?<!\\)%.*', '', data.decode('utf-8', 'replace'))
        texts[rel] = t
        reads[rel] = [m.group(1) or m.group(2) for m in READ.finditer(t)]
        for r in reads[rel]:
            if not os.path.isfile(os.path.join(ROOT, r)):
                sys.exit('%s reads %s, which does not exist' % (rel, r))
            scan(r)

    jobs = []
    sys.setrecursionlimit(10000)
    for f, t, s in est:
        rel = 'wiedijk/' + f + SUFFIX
        if not os.path.isfile(os.path.join(ROOT, rel)):
            sys.exit('missing file: ' + rel)
        scan(rel)
        todo, seen = [rel], {rel}
        while todo:
            for r in reads[todo.pop()]:
                if r not in seen:
                    seen.add(r)
                    todo.append(r)
        h = hashlib.sha256()
        for r in sorted(seen):
            h.update((r + ' ' + hashes[r] + '\n').encode())
        compact = s > 60000
        jobs.append(dict(file=f, rel=rel, name=f.replace('definition-check/', 'definition-check-').split('/')[-1], est=t, symbols=s, text=h.hexdigest(),
                         e='[prover eprover]' in texts[rel], compact=compact, tries=0, noresp=0))
    listed = {j['rel'] for j in jobs}
    for d in ('library/*/*', 'theorems/*', 'definition-check/*'):
        for p in glob.glob(os.path.join(ROOT, 'wiedijk', d + SUFFIX)):
            if os.path.relpath(p, ROOT) not in listed:
                sys.exit('not in estimates.tsv: ' + p)
    return jobs


def weight(job):
    # GB for one run: Naproche (measured on Linux) and one prover process
    k = job['symbols'] / 1000.0
    return (0.3 + (0.025 if job['compact'] else 0.042) * k) * (1.5 ** job.get('killed', 0)) + 1.0


# Vampire 4.8 sometimes crashes when it starts, above all on a busy computer
# (seen on Linux: segmentation fault in Lib::Environment::timeLimitReached).
# Naproche then stops with "No prover response". The provers are therefore
# called through this script. It starts the same program with the same task
# again if it ended without any output, and notes this in the log.
AGAIN = """#!/bin/bash
real=%s
task=$(mktemp "${TMPDIR:-/tmp}/task.XXXXXX") || exit 1
trap 'rm -f "$task"' EXIT
cat > "$task"
for i in 1 2 3 4 5 6; do
  out=$("$real" "$@" < "$task"); rc=$?
  if [ -n "$out" ]; then break; fi
  echo "%s $rc" >> "$RESTARTS"
done
printf '%%s\\n' "$out"
exit $rc
"""


def prover_scripts(env, res):
    d = os.path.join(res, 'provers')
    os.makedirs(d, exist_ok=True)
    for k, name in (('NAPROCHE_VAMPIRE', 'vampire'), ('NAPROCHE_EPROVER', 'eprover')):
        p = os.path.join(d, name)
        write(p, AGAIN % (shlex.quote(env[k]), name))
        os.chmod(p, 0o755)
        env[k] = p


# ---------------------------------------------------------------- one run

def start(job, env, logs):
    e = dict(os.environ)
    e.pop('GHCRTS', None)
    for k in ('NAPROCHE_EPROVER', 'NAPROCHE_VAMPIRE', 'NAPROCHE_SPASS', 'NAPROCHE_HOME'):
        if env.get(k):
            e[k] = env[k]
    e['NAPROCHE_FORMALIZATIONS'] = ROOT
    if job['compact']:
        e['GHCRTS'] = '-c'      # compacting garbage collection: half the memory
    job['log'] = os.path.join(logs, job['name'] + '.log')
    cmd = [env['NAPROCHE_EXE'], '--dialect=tex']
    if job.get('diagnose'):
        cmd.append('--skipfail=on')
        job['log'] = os.path.join(logs, job['name'] + '.all-failures.log')
    elif os.path.exists(job['log']):
        n = 1
        while os.path.exists(job['log'] + '.%d' % n):
            n += 1
        os.replace(job['log'], job['log'] + '.%d' % n)
    e['RESTARTS'] = job['log'] + '.restarts'
    if os.path.exists(e['RESTARTS']):
        os.remove(e['RESTARTS'])
    out = open(job['log'], 'wb')
    job['p'] = subprocess.Popen(cmd + [job['rel']], cwd=ROOT, env=e, stdin=subprocess.DEVNULL, stdout=out,
                                stderr=subprocess.STDOUT, start_new_session=True)
    out.close()
    job['t0'] = time.time()
    job['tries'] += 1


def stop(job):
    try:
        os.killpg(job['p'].pid, signal.SIGKILL)
    except OSError:
        pass


def failures(text):
    """The goals before each failure message: (line, goal)."""
    res, line, goal = [], '?', ''
    for t in text.splitlines():
        m = re.search(r'\(line (\d+), column \d+\)', t)
        if m:
            line = m.group(1)
        if t.startswith('goal:'):
            goal = t[5:].strip()
        if 'goal failed' in t:
            res.append((line, goal))
    return res


def finish(job, status, usage):
    code = -(status & 127) if status & 127 else status >> 8
    job['time'] = time.time() - job['t0']
    unit = 1 << 30 if platform.system() == 'Darwin' else 1 << 20
    job['rss'] = round(usage.ru_maxrss / float(unit), 2)
    text = open(job['log'], encoding='utf-8', errors='replace').read()
    v = re.findall(r'verification (successful|failed)', text)
    g = re.findall(r'\[Main\] sections \d+ - goals (\d+)', text)
    job['goals'] = int(g[-1]) if g else None
    job['error'] = ''
    f = job['log'] + '.restarts'
    job['restarts'] = len(open(f).readlines()) if os.path.exists(f) else 0
    if job.get('timeout'):
        r = 'TIMEOUT'
    elif 'No prover response' in text or 'hPutBuf: resource vanished' in text:
        # the prover process died; this is not a failed proof attempt
        r = 'NO RESPONSE'
    elif v and v[-1] == 'successful' and code == 0:
        r = 'verified'
    elif v and v[-1] == 'failed':
        r = 'FAILED'
    elif code == -9 or code == 137 or re.search(r'out of memory|[Hh]eap (overflow|exhausted)|Cannot allocate', text):
        r = 'KILLED'
    else:
        r = 'ERROR'
        job['error'] = 'exit code %d: ' % code + ' '.join(text.splitlines()[-2:])[:200]
    if r == 'FAILED':
        fs = failures(text)
        if fs:
            job['error'] = 'line %s: %s' % fs[-1]
        job['failures'] = fs
    job['result'] = r
    return r


# ---------------------------------------------------------------- the report

def report(jobs, info, mach, state, args, running=()):
    ok = [j for j in jobs if j.get('result') == 'verified']
    bad = [j for j in jobs if j.get('result') not in (None, 'verified')]
    open_ = [j for j in jobs if j.get('result') is None]
    L = ['# Check of the Wiedijk library with ' + info['identifier'], '']
    L.append('**%d of %d files verified, %s goals.** %s' % (
        len(ok), len(jobs), format(sum(j['goals'] or 0 for j in ok), ','),
        ('%d not verified. ' % len(bad) if bad else '') + ('%d not checked yet.' % len(open_) if open_ else '')))
    for title, part in (('Library and theorems', [j for j in jobs if not j['file'].startswith('definition-check/')]),
                        ('Existence and uniqueness for definitions by description (folder definition-check)',
                         [j for j in jobs if j['file'].startswith('definition-check/')])):
        if part:
            v = [j for j in part if j.get('result') == 'verified']
            L += ['', '%s: %d of %d files verified, %s goals.' % (title, len(v), len(part), format(sum(j['goals'] or 0 for j in v), ','))]
    L += ['', '| | |', '|---|---|',
          '| Computer | %s, %s, %.0f GB, %s |' % (mach['processor'], mach['model'], mach['memory'], mach['system']),
          '| Isabelle | %s, %s |' % (info['identifier'], info['isabelle'])]
    for t in info['tools']:
        L.append('| %s | %s, `%s`, sha256 `%s` |' % (t['name'], t['version'], t['path'], t['sha256']))
    L.append('| Parallel runs | %d |' % args.j)
    L.append('| Started | %s |' % state['started'])
    L.append('| Last result | %s |' % time.strftime('%Y-%m-%d %H:%M'))
    L.append('| Sum of all runs | %s |' % fmt(sum(j.get('time') or 0 for j in ok + bad)))
    again = [j for j in ok if j['tries'] > 1]
    L += ['', 'Verified only in a later run: %d files.' % len(again) + ''.join('\n- `%s` (run %d)' % (
        j['file'], j['tries']) for j in again)]
    L += ['', 'Prover calls that ended without any output (a crash of the prover) and were started again with the '
          'same task: %d.' % sum(j.get('restarts') or 0 for j in jobs)]
    if bad:
        L += ['', '## Not verified', '']
        for j in bad:
            L.append('- `%s`: %s after %d runs. %s' % (j['file'], j['result'], j['tries'], j.get('error') or ''))
            for line, goal in (j.get('all') or []):
                L.append('  - line %s: %s' % (line, goal))
    L += ['', '## All files', '', '| File | Result | Goals | Time | Memory (GB) | Runs | Restarted prover calls |',
          '|---|---|---|---|---|---|---|']
    for j in jobs:
        if j.get('result'):
            L.append('| %s | %s | %s | %s | %s | %d | %d |' % (j['file'], j['result'], j['goals'] if j['goals'] is not None
                                                           else '-', fmt(j['time']), j['rss'], j['tries'],
                                                                j.get('restarts') or 0))
        else:
            L.append('| %s | open | | | | | |' % j['file'])
    write(os.path.join(HERE, args.results, 'REPORT.md'), '\n'.join(L) + '\n')


def write(path, text):
    with open(path + '.tmp', 'w', encoding='utf-8') as fh:
        fh.write(text)
    os.replace(path + '.tmp', path)


KEEP = ('result', 'restarts', 'goals', 'time', 'rss', 'tries', 'noresp', 'error', 'all', 'text', 'killed')


def save(jobs, state, args):
    state['files'].update({j['file']: {k: j[k] for k in KEEP if k in j} for j in jobs if j.get('result')})
    write(os.path.join(HERE, args.results, 'state.json'), json.dumps(state, indent=0))


# ---------------------------------------------------------------- the queue

def check(jobs, all_jobs, env, info, mach, state, args, slots, title):
    """Run the jobs, the longest first, within the limits for runs and memory."""
    logs = os.path.join(HERE, args.results, 'logs')
    todo = sorted(jobs, key=lambda j: -j['est'])
    running, done, total = [], 0, len(todo)
    t0, est_done = time.time(), 0.0
    if not todo:
        return
    print('\n%s: %d files, up to %d at a time' % (title, total, slots), flush=True)
    try:
        while todo or running:
            free = args.memory - sum(weight(j) for j in running)
            while len(running) < slots:
                j = next((x for x in todo if weight(x) <= free or not running), None)
                if j is None:
                    break
                todo.remove(j)
                start(j, env, logs)
                running.append(j)
                free -= weight(j)
            time.sleep(0.2)
            for j in list(running):
                pid, status, usage = os.wait4(j['p'].pid, os.WNOHANG)
                if pid == 0:
                    if time.time() - j['t0'] > max(14400, 5 * j['est']) and not j.get('timeout'):
                        j['timeout'] = True
                        stop(j)
                    continue
                j['p'].returncode = 0
                stop(j)                      # provers that are left over
                running.remove(j)
                old = {k: j.get(k) for k in KEEP}
                r = finish(j, status, usage)
                if j.get('diagnose'):
                    j['all'] = j.get('failures') or failures(open(j['log'], errors='replace').read())
                    n = len(j['all'])
                    j.update({k: old[k] for k in KEEP if k not in ('all',)})
                    j['diagnose'] = False
                    r = '%d goals fail' % n
                elif r == 'NO RESPONSE':
                    j['noresp'] += 1
                    j['streak'] = j.get('streak', 0) + 1
                    if j['streak'] < 3:
                        j['result'] = None
                        todo.insert(0, j)
                        print('      %s: a prover gave no answer; the file is started again' % j['file'], flush=True)
                        continue
                elif r == 'KILLED' and j.get('killed', 0) < 2:
                    j['killed'] = j.get('killed', 0) + 1
                    j['compact'] = True
                    j['result'] = None
                    todo.append(j)
                    print('      %s: not enough memory; the file is started again later' % j['file'], flush=True)
                    continue
                done += 1
                est_done += j['est']
                rest = sum(x['est'] for x in todo) + sum(max(0, x['est'] * 0.3) for x in running)
                left = (time.time() - t0) * rest / est_done
                print('[%d/%d] %-52s %-12s %5s goals %12s   %s' % (
                    done, total, j['file'], r, j['goals'] if j['goals'] is not None else '-', fmt(j['time']),
                    'about %s left' % fmt(left) if done >= 5 and todo else ''), flush=True)
                if r not in ('verified',) and j.get('error'):
                    print('        ' + j['error'][:200], flush=True)
                save(all_jobs, state, args)
                report(all_jobs, info, mach, state, args)
    except KeyboardInterrupt:
        for j in running:
            stop(j)
        save(all_jobs, state, args)
        report(all_jobs, info, mach, state, args)
        print('\nStopped. The same command continues the check.')
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--try', dest='trial', action='store_true')
    ap.add_argument('--status', action='store_true')
    ap.add_argument('-j', type=int)
    ap.add_argument('--memory', type=float)
    ap.add_argument('--isabelle')
    ap.add_argument('--only')
    ap.add_argument('--eprover-only', action='store_true')
    ap.add_argument('--fresh', action='store_true')
    ap.add_argument('--results', default='results', help=argparse.SUPPRESS)
    args = ap.parse_args()
    res = os.path.join(HERE, args.results)
    statefile = os.path.join(res, 'state.json')

    if args.status:
        if not os.path.exists(statefile):
            sys.exit('No results yet.')
        fs = json.load(open(statefile, encoding='utf-8'))['files']
        good = sum(f['result'] == 'verified' for f in fs.values())
        n = sum(1 for l in open(os.path.join(HERE, 'estimates.tsv')) if l.strip() and l[0] != '#')
        print('%d of %d files verified, %d not verified' % (good, n, len(fs) - good))
        for k, f in sorted(fs.items()):
            if f['result'] != 'verified':
                print('  %-50s %s  %s' % (k, f['result'], (f.get('error') or '')[:120]))
        return 0

    mach = machine()
    env, info = programs(args.isabelle)
    args.memory = args.memory or max(6.0, mach['memory'] - 7)
    # not more runs than fast cores: Vampire measures its time slices in real time
    args.j = args.j or min(12, mach['fast'] - 1 if mach['fast'] > 6 else mach['fast'])
    print('Computer:  %s, %d cores (%d fast), %.0f GB, %s' % (
        mach['processor'], mach['cores'], mach['fast'], mach['memory'], mach['system']))
    print('Isabelle:  %s  (%s)' % (info['identifier'], info['isabelle']))
    for t in info['tools']:
        print('%-10s %s  (%s)' % (t['name'] + ':', t['version'], t['path']))
    print('Limits:    %d runs at a time, %.0f GB' % (args.j, args.memory))
    if shutil.disk_usage(HERE).free < 3 << 30:
        sys.exit('Less than 3 GB of free disk space.')

    toolkey = hashlib.sha256(' '.join(t['sha256'] for t in info['tools']).encode()).hexdigest()
    jobs = load_files()
    os.makedirs(os.path.join(res, 'logs'), exist_ok=True)
    state = dict(tools=toolkey, started=time.strftime('%Y-%m-%d %H:%M'), files={})
    if os.path.exists(statefile) and not args.fresh:
        old = json.load(open(statefile, encoding='utf-8'))
        if old['tools'] == toolkey:
            state = old
        else:
            print('The programs have changed since the last run, so every file is checked again.')
    for j in jobs:
        o = state['files'].get(j['file'])
        if o and o.get('text') == j['text']:
            j.update({k: v for k, v in o.items() if k in KEEP})
            if o['result'] != 'verified':
                j['result'] = None
        elif o:
            del state['files'][j['file']]

    chosen = jobs
    if args.trial:
        chosen = [j for j in chosen if j['file'] in TRY]
    if args.only:
        chosen = [j for j in chosen if args.only in j['file']]
    if args.eprover_only:
        chosen = [j for j in chosen if j['e']]
    todo = [j for j in chosen if j.get('result') != 'verified']
    print('Files:     %d chosen, %d already verified, %d to check' % (
        len(chosen), len(chosen) - len(todo), len(todo)))

    prover_scripts(env, res)
    awake = None
    if todo and platform.system() == 'Darwin':
        awake = subprocess.Popen(['caffeinate', '-i', '-s', '-w', str(os.getpid())])

    check(todo, jobs, env, info, mach, state, args, args.j, 'First pass')
    # A step can fail because of the load: run such files again with fewer runs at a time.
    second = [j for j in todo if j.get('result') not in (None, 'verified')]
    for j in second:
        j.update(timeout=False, streak=0)
    check(second, jobs, env, info, mach, state, args, max(1, args.j // 2), 'Second pass, less load')
    # Files that failed again: list all failing goals of the file, not only the first.
    third = [j for j in second if j.get('result') == 'FAILED']
    for j in third:
        j['diagnose'] = True
        j['timeout'] = False
    check(third, jobs, env, info, mach, state, args, max(1, args.j // 2), 'List of all failing goals')

    save(jobs, state, args)
    report(jobs, info, mach, state, args)
    if awake:
        awake.terminate()
    good = sum(j.get('result') == 'verified' for j in chosen)
    print('\n%d of %d chosen files verified. Report: %s' % (good, len(chosen), os.path.join(res, 'REPORT.md')))
    for j in chosen:
        if j.get('result') != 'verified':
            print('  NOT VERIFIED  %s  %s' % (j['file'], (j.get('error') or '')[:150]))
    return 0 if good == len(chosen) else 1


if __name__ == '__main__':
    sys.exit(main())
