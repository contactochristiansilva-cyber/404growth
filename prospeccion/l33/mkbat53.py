# Lote 53: browser_batch para Flow (como mkbat52.py) con espera por trabajo. python3 mkbat53.py <tabId> <a-b> [espera ms, 9000] [y, 684]
import json, sys
T = int(sys.argv[1]); a, b = map(int, sys.argv[2].split('-')); w = int(sys.argv[3]) if len(sys.argv) > 3 else 9000; y = int(sys.argv[4]) if len(sys.argv) > 4 else 684
acts = []
for i in range(a, b):
    t = f"await __gj({i}, {w})" + ("; [__sent.length, __nores.length, __err()]" if i == b - 1 else "")
    acts.append({"name": "javascript_tool", "input": {"action": "javascript_exec", "tabId": T, "text": t}})
    acts.append({"name": "computer", "input": {"action": "left_click", "coordinate": [1032, y], "tabId": T, "action_summary": "Sends the image generation request"}})
print(json.dumps(acts, ensure_ascii=False))
