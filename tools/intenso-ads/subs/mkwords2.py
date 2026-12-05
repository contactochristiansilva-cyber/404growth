"""Palabras de Whisper → subtítulos palabra a palabra con los inicios reales (mínimo 0,12 s por palabra).
Uso: mkwords2.py <tr.json> <n palabras> <fin> <salida> [doradas,separadas,por,comas]"""
import json, sys
src, n, end, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
GOLD = set(sys.argv[5].lower().split(',')) if len(sys.argv) > 5 else set()
w = json.load(open(src))['words'][:n]
FIX = {'decans': 'decants', 'décans': 'decants', 'intenso': 'Intenso'}
toks = []; i = 0
while i < len(w):
    t = w[i]['word'].strip('.,¿?¡!')
    nx = lambda k: w[i + k]['word'].lower().strip('.,¿?') if i + k < len(w) else ''
    if t.isdigit() and nx(1) == '95':  # «6 95 (euros)» → «6,95 €»
        toks.append(dict(t=t + ',95 €', a=w[i]['start'], g=1)); i += 3 if nx(2) == 'euros' else 2; continue
    if nx(1) == 'com' and t.lower().endswith('fragancias'):  # «Intensofragancias com» → una sola palabra
        toks.append(dict(t=t + '.com', a=w[i]['start'], g=0)); i += 2; continue
    if t.replace(',', '').isdigit() and i + 1 < len(w) and w[i + 1]['word'].lower().strip('.,') == 'euros':
        toks.append(dict(t=t + ' €', a=w[i]['start'], g=1)); i += 2; continue
    t = FIX.get(t, t)
    toks.append(dict(t=t, a=w[i]['start'], g=1 if t.lower() in GOLD else 0)); i += 1
for k in range(1, len(toks)):  # separa palabras pegadas
    if toks[k]['a'] - toks[k - 1]['a'] < 0.12:
        toks[k]['a'] = toks[k - 1]['a'] + 0.12
for k, d in enumerate(toks):
    d['a'] = round(d['a'], 3)
    d['b'] = round(toks[k + 1]['a'] if k + 1 < len(toks) else end, 3)
json.dump(toks, open(out, 'w'), ensure_ascii=False)
print([(d['t'], d['a'], d['b']) for d in toks])
