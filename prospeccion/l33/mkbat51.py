# Lote 51 (9/12/2026): lotes de browser_batch. Por trabajo: JS __gj(i) (escribe el texto y elige las referencias por JS) + clic REAL en enviar.
# python3 mkbat51.py <tab> <fmt actual> <i,i,...|a-b> [Y del botón de enviar] [y de las opciones del menú de formato] [x del chip]
import json, sys
tab = int(sys.argv[1]); cur = sys.argv[2]
a = sys.argv[3]
idx = list(range(int(a.split('-')[0]), int(a.split('-')[1]) + 1)) if '-' in a else [int(x) for x in a.split(',')]
Y = int(sys.argv[4]) if len(sys.argv) > 4 else 741
YO = int(sys.argv[5]) if len(sys.argv) > 5 else Y - 222
XC = int(sys.argv[6]) if len(sys.argv) > 6 else 867
Q = json.load(open('flow/q51.json'))
A = []
K = lambda t, s: A.append({"name": "computer", "input": {"action": "key", "text": t, "action_summary": s, "tabId": tab}})
J = lambda t: A.append({"name": "javascript_tool", "input": {"action": "javascript_exec", "tabId": tab, "text": t}})
C = lambda: A.append({"name": "computer", "input": {"action": "left_click", "coordinate": [1032, Y], "action_summary": "Sends the image request", "tabId": tab}})
for i in idx:
    f = Q[i]['f']
    if f != cur:
        J("await __s(2300); 1"); A.append({"name": "computer", "input": {"action": "left_click", "coordinate": [XC, Y], "action_summary": "Opens the format menu", "tabId": tab}})
        J("await __s(800); 1"); A.append({"name": "computer", "input": {"action": "left_click", "coordinate": [{'16:9': 699, '3:4': 868, '9:16': 924}[f], YO], "action_summary": "Picks the image format", "tabId": tab}})
        K('Escape', 'Closes the format menu'); cur = f
    J(f"await __gj({i})"); C()
J("await __s(2500); [__F, __busy()]")
print(json.dumps(A, separators=(',', ':')))
