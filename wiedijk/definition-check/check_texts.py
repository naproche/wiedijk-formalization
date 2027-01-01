#!/usr/bin/env python3
"""Do the texts of this folder still agree with the library?

  python3 check_texts.py

Run it after every change of the library. It reports
  - definitions by description that are new or have been changed since their
    existence and uniqueness were verified,
  - statements in this folder that differ from those in the library,
  - lemmas named in INDEX.tsv that do not exist.
It compares texts only; the lemmas themselves are verified by Naproche.
"""
import glob
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.dirname(HERE)
SUFFIX = '.ftl.tex'
ENV = re.compile(r'\\begin\{(definition|axiom|lemma|theorem|proposition|corollary|signature)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}', re.S)
# a sentence "$t$ is a N $v$ such that ..."; set abstractions {x | ...} do not count
DESCRIPTION = re.compile(r"(?:^|\. )\s*\$[^$]*\$ is (?:an?|the) (?:(?!\biff\b)[^.])*(?:\bsuch that\b|\.|$)")


def text(path):
    with open(path, encoding='utf-8') as fh:
        t = fh.read()
    t = re.sub(r'(?<!\\)%.*', '', t)
    return re.sub(r'\\begin\{proof\}.*?\\end\{proof\}', '', t, flags=re.S)


def norm(s):
    return ' '.join(s.split())


def main():
    problems = []
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'INDEX.tsv'), encoding='utf-8') if l[0] != '#']
    library = {}
    for d in ('library/*/*', 'theorems/*'):
        for p in glob.glob(os.path.join(LIB, d + SUFFIX)):
            library[os.path.relpath(p, LIB)[:-len(SUFFIX)].replace(os.sep, '/')] = [
                (k, n, norm(s)) for k, n, s in ENV.findall(text(p))]
    checks = {os.path.basename(p)[:-len(SUFFIX)]: [(k, n, norm(s)) for k, n, s in ENV.findall(text(p))]
              for p in glob.glob(os.path.join(HERE, '*' + SUFFIX))}
    index = {}
    for f, name, ex, un, digest in rows:
        index[f, name] = digest
        for ref in (ex, un):
            if ref.startswith('definition-check/'):
                b, lemma = ref[len('definition-check/'):].split(': ')
                if not any(n == lemma for _, n, _ in checks.get(b, [])):
                    problems.append('%s, %s: lemma %s is missing' % (f, name, ref))
            elif ' in ' in ref:
                lemma, g = ref.split(' in ')
                if not any(n == lemma for _, n, _ in library.get(g, [])):
                    problems.append('%s, %s: lemma %s is missing' % (f, name, ref))
    seen = set()
    for f, envs in sorted(library.items()):
        for k, n, s in envs:
            if k != 'definition':
                continue
            if (f, n) in index:
                seen.add((f, n))
                if hashlib.sha256(s.encode()).hexdigest()[:16] != index[f, n]:
                    problems.append('%s, %s: the definition has been changed' % (f, n))
            elif DESCRIPTION.search(re.sub(r'\\\{.*', '', s)):
                problems.append('%s, %s: definition by description without an entry in INDEX.tsv' % (f, n))
    for f, n in sorted(set(index) - seen):
        problems.append('%s, %s: the definition does not exist any more' % (f, n))
    files = {}
    for f in library:
        files.setdefault(f.split('/')[-1], []).append(f)
    for b, envs in sorted(checks.items()):
        have = {(k, n, s) for f in files.get(b, []) for k, n, s in library[f]}
        if not have:
            problems.append('%s: no library file of this name' % b)
        for k, n, s in envs:
            if (k, n, s) not in have and not (k == 'lemma' and re.search('(Existence|Uniqueness)$', n)):
                problems.append('definition-check/%s, %s %s: differs from the library' % (b, k, n))
    for p in problems:
        print(p)
    print('%d definitions by description, %d files in this folder, %d problems' % (len(rows), len(checks), len(problems)))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
