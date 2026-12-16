# Mete «El precio» (precio42.py) en propuestas v42 ya hechas, sin rehacerlas: dentro de la sección del vídeo,
# después del vídeo y su botón y antes de la agenda («Elige día y hora»).
# Se puede pasar dos veces: si ya la llevan, la cambia por la versión actual.
# python3 precio_patch.py <p-slug.html> [...]
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import precio42 as P

for f in sys.argv[1:]:
    h = open(f, encoding='utf-8').read()
    if 'id="z4scn"' not in h or h.count('<!--ag-->') != 1:
        print('no es v42 con agenda, no se toca:', f); continue
    h = re.sub(r'<style id="z4p">.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<div id="precio">.*?</div>\n', '', h, count=1, flags=re.S) if '<div id="precio">' in h else h
    h = h.replace('</head>', P.CSS + '</head>', 1)
    i = h.index('<!--ag-->'); v = h.rindex('id="z4scn"', 0, i)  # la agenda que va dentro del vídeo
    h = h[:i] + P.HTML + h[i:]
    open(f, 'w', encoding='utf-8').write(h)
    print('ok', f, h.count('id="precio"'))
