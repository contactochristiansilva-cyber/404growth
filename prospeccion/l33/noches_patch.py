# python3 noches_patch.py <p-slug.html> ...  → cambia el vídeo de la propuesta v42 por «Lo que facturan nuestros
# clientes por las noches» y quita la garantía (noches42.py). Se puede pasar dos veces.
import sys
import noches42 as N

for f in sys.argv[1:]:
    h = open(f, encoding='utf-8').read()
    if 'id="z4scn"' not in h:
        print('sin vídeo v42, no se toca:', f); continue
    h2 = N.apply(h)
    if h2 != h:
        open(f, 'w', encoding='utf-8').write(h2); print('ok', f)
    else:
        print('ya estaba', f)
