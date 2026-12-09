# python3 patch_s12b.py <worker con SEED12> <rows.js> <salida>
# 9/12/2026: cambia las dos líneas del SEED12 (misma clave, aún sin subir) por las de rows.js (ya con slug/pageUrl del lote 51).
import sys
src, rows, out = sys.argv[1:4]
lines = open(src, encoding='utf-8').read().split('\n')
new = [l for l in open(rows, encoding='utf-8').read().split('\n') if l.startswith('const SEED12')]
assert len(new) == 2
i = [k for k, l in enumerate(lines) if l.startswith('const SEED12_KEY = ')]
assert len(i) == 1 and lines[i[0] + 1].startswith('const SEED12 = ')
lines[i[0]:i[0] + 2] = new
open(out, 'w', encoding='utf-8').write('\n'.join(lines))
print('ok')
