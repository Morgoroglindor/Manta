"""Builds orcaapp/data/keywords.json from the Markdown manual: the simple-input (!) keywords and the %blocks with the
keywords used inside them, as they appear in the manual's example inputs, each with the sections that use it.
Run again when the manual is updated:  .venv/bin/python tools/build_keywords.py ../Manuals/orca7-manual/sections
(or whatever orcaapp/manual.find() reports, since the manual is kept outside the source folder)"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

src = sys.argv[1]
simple, blocks, where = Counter(), defaultdict(Counter), defaultdict(set)
TOK = re.compile(r'^[A-Za-z][A-Za-z0-9()/*+.,\-_\[\]]{1,40}$')
STOP = {'end', 'END', 'and', 'or', 'the', 'is', 'of', 'to', 'in', 'a', 'for', 'with', 'xyz', 'xyzfile', 'int', 'gzmt'}
for fn in sorted(os.listdir(src)):
    text = open(os.path.join(src, fn)).read()
    sec = fn[:-3]
    for m in re.finditer(r'(?:^|[\s>`])!\s*([^%*\n!]{2,300})', text):    # ! line up to the first % or *
        for tok in m.group(1).split():
            tok = tok.strip('`,;')
            if TOK.match(tok) and tok not in STOP and not tok.isdigit():
                simple[tok.upper()] += 1
                where[tok.upper()].add(sec)
    for m in re.finditer(r'%([A-Za-z_]{2,20})\b(.{0,600}?)\bend\b', text, re.S | re.I):
        b = m.group(1).lower()
        if b in ('maxcore',):
            continue
        blocks[b][''] += 1
        where['%' + b].add(sec)
        for km in re.finditer(r'(?:^|\s)([A-Za-z][A-Za-z0-9_\[\]]{1,30})\s+(?=[\-\d."A-Za-z{])', m.group(2)):
            k = km.group(1)
            if k.lower() not in ('end', 'true', 'false', 'the', 'and', 'of', 'to', 'is', 'in', 'a'):
                blocks[b][k] += 1
prose = Counter()                                           # words written in lower case in running text
for fn in os.listdir(src):
    prose.update(re.findall(r'(?<![%!\w-])([a-z]{2,})(?![\w(/-])', open(os.path.join(src, fn)).read()))
CORE = {'OPT', 'FREQ', 'NUMFREQ', 'SP', 'ENGRAD', 'SCAN', 'IRC', 'NEB', 'MD', 'GOAT', 'DOCKER', 'SOLVATOR', 'HF', 'MP2',
        'CCSD', 'CCSD(T)', 'CPCM', 'SMD', 'ALPB', 'XTB', 'XTB2', 'NMR', 'EPR', 'ESD', 'TDDFT', 'CIS', 'UHF', 'RHF', 'ROHF',
        'UKS', 'RKS', 'TIGHTSCF', 'VERYTIGHTSCF', 'LOOSEOPT', 'TIGHTOPT', 'VERYTIGHTOPT', 'AUTOAUX', 'RIJCOSX', 'RIJK',
        'MOREAD', 'NOITER', 'SLOWCONV', 'VERYSLOWCONV', 'KDIIS', 'SOSCF', 'NOSOSCF', 'TRAH', 'NORI', 'UNO', 'QRO',
        'PAL4', 'PAL8', 'PAL16', 'LARGEPRINT', 'MINIPRINT', 'NORMALPRINT', 'KEEPDENS', 'PRINTBASIS', 'XYZFILE', 'D3',
        'D3BJ', 'D3ZERO', 'D4', 'NL', 'TS', 'OPTTS', 'COPT', 'ZCOPT', 'GDIIS-OPT', 'DEFGRID1', 'DEFGRID2', 'DEFGRID3',
        'NOFROZENCORE', 'FROZENCORE', 'SMARTSCF', 'COSX', 'SOMF(1X)', 'DKH', 'ZORA', 'X2C', 'LED', 'EDA'}
def is_keyword(k, n):
    if k in CORE:
        return True
    if n < 2:
        return False
    if re.search(r'[\d()/\-+*,.\[\]]', k):                     # basis sets, functionals, options with symbols
        return not re.fullmatch(r'[A-Z]+[.,]', k)
    return prose[k.lower()] < 15                            # a plain word ORCA users write in lower case is prose
keep = {k: n for k, n in simple.items() if is_keyword(k, n)}
out = {'simple': sorted(keep, key=lambda k: -keep[k]),
       'blocks': {b: [k for k, n in c.most_common() if k and n >= 1][:150] for b, c in blocks.items() if c[''] >= 2},
       'where': {k: sorted(v)[:12] for k, v in where.items() if k in keep or k.startswith('%')}}
dst = os.path.join(os.path.dirname(__file__), '..', 'orcaapp', 'data', 'keywords.json')
json.dump(out, open(dst, 'w'), indent=0)
print(len(out['simple']), 'simple keywords;', len(out['blocks']), 'blocks')
