"""Landing «Intenso · Acceso a Meta Business» (404growth.com/brief/intenso-meta/?k=<clave>).
Uso: python3 build.py <salida index.html> [brief_q.json]
Usa el sistema de briefs del admin (/l/brief): cada casilla se guarda en el servidor y Chris la ve en directo."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(H, 'pasos.json')))
logo = open(os.path.join(H, '..', 'logo-k.svg')).read()
logo = re.sub(r'<title>.*?</title>', '', logo)
cfg = {'id': P['id'], 'wa': P['wa'], 'partner': P['partner'], 'steps': P['steps']}
t = open(os.path.join(H, 'tpl.html')).read()
t = t.replace('{{LOGO}}', logo).replace('{{PID}}', P['partner']['id']).replace('{{PNAME}}', P['partner']['name'])
t = t.replace('{{CFG}}', json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/'))
assert '{{' not in t
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[1])), exist_ok=True)
open(sys.argv[1], 'w').write(t)
if len(sys.argv) > 2:   # las preguntas para BRIEF_Q del admin
    secs = [{'id': 's0', 't': 'Antes de empezar', 'q': [{'id': 'quien', 't': '¿Quién lo está haciendo?', 'type': 'text', 'nopend': True}]}]
    for i, s in enumerate(P['steps'], 1):
        q = [{'id': c[0], 't': c[1], 'type': 'text', 'nopend': True} for c in s['c']]
        if s.get('text'): q.append({'id': s['text'][0], 't': 'Presupuesto y fechas', 'type': 'long', 'nopend': True})
        secs.append({'id': s['id'], 't': f"{i} · {s['t']}", 'q': q})
    json.dump({'id': P['id'], 'name': P['name'], 'live': True, 'sections': secs}, open(sys.argv[2], 'w'), ensure_ascii=False)
print('ok')
