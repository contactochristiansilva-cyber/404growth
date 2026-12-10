# python3 patch_s14.py <worker con SEED13> <rows.js> <salida>
# 10/12/2026: mete el SEED14 (seed_20261216, scrapeo del 10/12 por la tarde) justo después del SEED13 y lo añade a la lista de seedOnce.
import sys
src, rows, out = sys.argv[1:4]
w = open(src, encoding='utf-8').read()
assert 'SEED14' not in w, 'ya tiene SEED14'
new = [l for l in open(rows, encoding='utf-8').read().split('\n') if l.startswith('const SEED14')]
assert len(new) == 2
lines = w.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('const SEED13 = ')]
assert len(idx) == 1
lines[idx[0] + 1:idx[0] + 1] = new
w = '\n'.join(lines)
old = '[SEED13_KEY, SEED13]]) {'
assert w.count(old) == 1
w = w.replace(old, '[SEED13_KEY, SEED13], [SEED14_KEY, SEED14]]) {')
open(out, 'w', encoding='utf-8').write(w)
print('ok', len(w))
