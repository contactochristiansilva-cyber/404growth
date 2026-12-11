"""Grabación de la web reducida (pantalla con esquinas redondeadas arriba) sobre la misma imagen desenfocada y oscura,
para que los subtítulos de abajo (SUBY=1560) no tapen la web. Mismos tiempos: copia el .json de marcas.
Uso: python3 phone.py <rec3/nombre.mp4> <rec3/nombreP.mp4>"""
import shutil, subprocess, sys
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
SC, TOP, R = 0.74, 78, 46
w, h = round(1080 * SC) // 2 * 2, round(1920 * SC) // 2 * 2
m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (R, 0), (w - R, h), 255, -1); cv2.rectangle(m, (0, R), (w, h - R), 255, -1)
for x, y in ((R, R), (w - R, R), (R, h - R), (w - R, h - R)): cv2.circle(m, (x, y), R, 255, -1, cv2.LINE_AA)
mk = out[:-4] + '_mask.png'; cv2.imwrite(mk, m)
fc = (f"[0:v]split=2[a][b];[a]scale=1080:1920,boxblur=40:2,eq=brightness=-0.32:saturation=0.8[bg];"
      f"[b]scale={w}:{h}:flags=lanczos,format=rgba[fg0];[1:v]format=gray,scale={w}:{h}[mk];[fg0][mk]alphamerge[fg];"
      f"[bg][fg]overlay=(W-w)/2:{TOP}:format=auto,format=yuv420p[v]")
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-loop', '1', '-i', mk, '-filter_complex', fc, '-map', '[v]', '-t', dur,
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-r', '30', out], check=True)
shutil.copy(src[:-4] + '.json', out[:-4] + '.json')
print('ok', out)
