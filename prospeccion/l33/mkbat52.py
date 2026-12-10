# Lote 52: lote de browser_batch para Flow: por trabajo, JS __gj(i) + clic real en la flecha de enviar.
# python3 mkbat52.py <tabId> <i,i,…|a-b> [y de la flecha, 741]
import json, sys
T = int(sys.argv[1]); arg = sys.argv[2]; y = int(sys.argv[3]) if len(sys.argv) > 3 else 741
idx = list(range(*map(int, arg.split('-')))) if '-' in arg else [int(x) for x in arg.split(',')]
acts = []
for n, i in enumerate(idx):
    t = f"await __gj({i})" + ("; [__sent.length, __nores.length, __err()]" if n == len(idx) - 1 else "")
    acts.append({"name": "javascript_tool", "input": {"action": "javascript_exec", "tabId": T, "text": t}})
    acts.append({"name": "computer", "input": {"action": "left_click", "coordinate": [1032, y], "tabId": T, "action_summary": "Sends the image generation request"}})
print(json.dumps(acts, ensure_ascii=False))
