"""Estimate the declarations that a Lean declaration of the release depends on.

The script reads the text of the release without building it. It indexes every
top-level declaration with its namespace and the namespaces its file opens,
then follows identifiers from the body of a starting declaration, resolving
each identifier against the current and opened namespaces. The trace can count
a declaration that the proof does not use (a name that matches by accident),
so its figures are estimates. Section 7.2 of the paper reports them.

Usage:
  python3 scripts/trace_dependencies.py RELEASE/src UpperTheory.V.SmallClassNumbers.bound
  python3 scripts/trace_dependencies.py RELEASE/src UpperTheory.FinalTheorems.riemannHypothesis

RELEASE is a checkout of leanprover-community/riemann-hypothesis at revision
40e56bab026552e089d7afcfeff08d2defb9c005 (scripts/check_release.sh fetches it).
Each run takes a few minutes and about 3 GB of memory.
"""

import collections
import os
import re
import sys

root, start = sys.argv[1], sys.argv[2]
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec)\s+)*'
                  r'(theorem|lemma|def|abbrev|structure|class|inductive|instance|opaque|axiom)\b\s*([^\s:({\[⦃]+)?')
NS = re.compile(r'^namespace\s+(\S+)')
SEC = re.compile(r'^(?:noncomputable\s+)?section\b(?:\s+(\S+))?')
END = re.compile(r'^end\b(?:\s+(\S+))?\s*$')
OPEN = re.compile(r'^open\s+(?:scoped\s+)?(.*?)\s*$')

files, decls, fopens = [], {}, []
for dp, dn, fn in os.walk(root):
    dn.sort()
    for f in sorted(fn):
        if not f.endswith('.lean'):
            continue
        p = os.path.join(dp, f)
        fid = len(files)
        files.append(os.path.relpath(p, root))
        stack, opens, cur = [], set(), None
        with open(p, encoding='utf-8', errors='replace') as fh:
            lines = fh.readlines()

        for i, L in enumerate(lines):
            if not L or L[0] in ' \t\n-/(|':
                continue
            m = DECL.match(L)
            if m:
                if cur:
                    decls[cur[0]] = (cur[1], cur[2], i, cur[3])
                ns = '.'.join(x for k, x in stack if k == 'ns')
                nm = m.group(2) or ('instance@%d' % i)
                if nm.startswith('_root_.'):
                    full = nm[7:]
                else:
                    full = ns + '.' + nm if ns else nm
                cur = (full, fid, i, ns)
                continue
            if cur:
                decls[cur[0]] = (cur[1], cur[2], i, cur[3])
                cur = None
            m = NS.match(L)
            if m:
                stack.append(('ns', m.group(1)))
                continue
            m = END.match(L)
            if m:
                if stack:
                    stack.pop()
                continue
            m = SEC.match(L)
            if m:
                stack.append(('sec', m.group(1)))
                continue
            m = OPEN.match(L)
            if m:
                body = re.sub(r'\bin\s*$', '', m.group(1))
                body = re.sub(r'\(.*?\)|hiding.*|renaming.*', '', body)
                for o in body.split():
                    opens.add(o)
        if cur:
            decls[cur[0]] = (cur[1], cur[2], len(lines), cur[3])
        fopens.append(opens)

print(len(files), 'files', len(decls), 'declarations indexed')
TOK = re.compile(r"[A-Za-z_𝓞ℚℝℂℤℕ«][\w'.!?₀-₉ᵢ-ᵪ'«»]*")
COMMENT = re.compile(r'/-.*?-/|--[^\n]*', re.S)
cache = {}

def body(name):
    fid, a, b, ns = decls[name]
    if fid not in cache:
        if len(cache) > 3000:
            cache.clear()
        cache[fid] = open(f'{root}/{files[fid]}', encoding='utf-8', errors='replace').read().split('\n')
    return '\n'.join(cache[fid][a:b])

def prefixes(ns):
    parts = ns.split('.') if ns else []
    return ['.'.join(parts[:k]) for k in range(len(parts), -1, -1)]

def resolve(tok, ns, opens):
    if tok.startswith('_root_.'):
        tok = tok[7:]
        segs = tok.split('.')
        for cut in range(len(segs), 0, -1):
            t = '.'.join(segs[:cut])
            if t in decls:
                return t
        return None
    segs = tok.split('.')
    for cut in range(len(segs), 0, -1):
        t = '.'.join(segs[:cut])
        for pre in prefixes(ns) + sorted(opens):
            full = f'{pre}.{t}' if pre else t
            if full in decls:
                return full
            # an opened namespace may itself be relative to the current one
            for p2 in prefixes(ns):
                f2 = f'{p2}.{full}' if p2 else full
                if f2 in decls:
                    return f2
    return None

seen, q = {start}, collections.deque([start])
while q:
    n = q.popleft()
    fid, a, b, ns = decls[n]
    txt = COMMENT.sub(' ', body(n))
    for tok in set(TOK.findall(txt)):
        r = resolve(tok, ns, fopens[fid])
        if r and r not in seen:
            seen.add(r)
            q.append(r)

lines = sum(decls[n][2] - decls[n][1] for n in seen)
fs = {decls[n][0] for n in seen}
print(f'declarations: {len(seen)}  files: {len(fs)}  lines: {lines}')
top = collections.Counter('/'.join(files[decls[n][0]].split('/')[:3]) for n in seen)
lt = collections.Counter()
for n in seen:
    lt['/'.join(files[decls[n][0]].split('/')[:3])] += decls[n][2] - decls[n][1]
for k, v in lt.most_common(30):
    print(f'{v:9d} lines {top[k]:7d} decls  {k}')
