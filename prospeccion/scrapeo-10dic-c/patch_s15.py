# python3 patch_s15.py <worker con SEED14> <rows.js> <salida>
# 11/12/2026: mete el SEED15 (seed_20261218, scrapeo del 10-11/12) justo después del SEED14 y lo añade a la lista de seedOnce.
import sys
src, rows, out = sys.argv[1:4]
w = open(src, encoding='utf-8').read()
assert 'SEED15' not in w, 'ya tiene SEED15'
new = [l for l in open(rows, encoding='utf-8').read().split('\n') if l.startswith('const SEED15')]
assert len(new) == 2
lines = w.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('const SEED14 = ')]
assert len(idx) == 1
lines[idx[0] + 1:idx[0] + 1] = new
w = '\n'.join(lines)
old = '[SEED14_KEY, SEED14]]) {'
assert w.count(old) == 1
w = w.replace(old, '[SEED14_KEY, SEED14], [SEED15_KEY, SEED15]]) {')
open(out, 'w', encoding='utf-8').write(w)
print('ok', len(w))
