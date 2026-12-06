"""Pasa una grabación de rec_node.js (fotogramas con su hora, grabados SLOW veces más despacio) a un vídeo de 30 fps
a velocidad real, y sus marcas (home, tap, type, typed, pick, product, size, scroll, end) a segundos de ese vídeo.
Uso: python3 rec2mp4.py <carpeta de la grabación> <salida.mp4>   (escribe también <salida>.json)"""
import json, os, subprocess, sys

d, out = sys.argv[1], sys.argv[2]
rows = [l.split() for l in open(os.path.join(d, 'frames.txt')) if l.strip()]
M = json.load(open(os.path.join(d, 'marks.json'))); slow = M['slow']; marks = M['marks']
t0 = marks[0][1]
rows = [(f, float(t)) for f, t in rows if float(t) >= t0 - 0.05]
lst = os.path.join(d, 'concat.txt')
with open(lst, 'w') as fh:
    for (f, t), (_, tn) in zip(rows, rows[1:] + [(None, marks[-1][1])]):
        fh.write(f"file '{os.path.abspath(os.path.join(d, 'frames', f))}'\nduration {max(tn - t, 0.001) / slow:.5f}\n")
    fh.write(f"file '{os.path.abspath(os.path.join(d, 'frames', rows[-1][0]))}'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'fps=30,format=yuv420p',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', out], check=True)
json.dump({k: round((t - t0) / slow + (rows[0][1] < t0) * 0, 3) for k, t in marks}, open(out[:-4] + '.json', 'w'))
print(out, {k: round((t - t0) / slow, 2) for k, t in marks})
