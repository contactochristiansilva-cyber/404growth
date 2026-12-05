"""Anuncio 1 de Intenso completo («Tenemos que hablar»), con la edición aprobada el 5/12/2026:
un plano por frase, voz de Martin Osborne (ElevenLabs) a 1,25x sin silencios, subtítulos blancos sin borde palabra a palabra,
música de cine bajita con efectos discretos y cierre con logo, buscador e intensofragancias.com.
Fuentes de plano: 'vid/X.mp4' (B-roll de Kling), 'img/X.png' (foto) o 'seq:<carpeta>:<de>:<a>' (grabación de la web, fotograma a fotograma).
Uso: python3 edit_full.py <carpeta de trabajo con img/ vid/ rec/ vo4/ aud/ ed/subs_full/> <salida.mp4>"""
import os, sys, subprocess

FPS = 30
REC = 'rec/intenso-rec4'
# (inicio, fin, fuente, desde, velocidad, zoom)
SHOTS = [
    (0.00, 0.94, 'vid/V1.mp4', 0.0, 1.0, 'in'),          # Tenemos que hablar
    (0.94, 1.74, 'vid/V3.mp4', 0.9, 1.0, 'in'),          # Soy tu perfume
    (1.74, 2.50, 'vid/V2.mp4', 0.0, 1.0, 'in'),          # Sí, el caro
    (2.50, 3.50, 'vid/K7.mp4', 0.4, 1.0, 'in'),          # Llevamos años juntos
    (3.50, 3.81, 'img/C1.png', 0, 1, 'out'),             # y te lo he puesto difícil (carrusel)
    (3.81, 4.12, 'img/C3.png', 0, 1, 'out'),
    (4.12, 4.43, 'img/C2.png', 0, 1, 'out'),
    (4.43, 4.74, 'img/C4.png', 0, 1, 'out'),
    (4.74, 5.38, 'vid/K8.mp4', 0.3, 1.0, 'in'),          # Más de 100 euros
    (5.38, 6.44, 'vid/V4.mp4', 0.5, 1.0, 'in'),          # cada vez que me acabo
    (6.44, 7.54, 'vid/K5.mp4', 0.0, 0.5, 'in'),          # Me echas una sola pulverización
    (7.54, 8.46, 'img/S2.png', 0, 1, 'in'),              # para que no me vaya
    (8.46, 9.74, 'vid/K6.mp4', 1.5, 1.3, 'in'),          # y me guardas para los sábados
    (9.74, 11.65, 'vid/K9.mp4', 0.2, 1.0, 'in'),         # Y ahora hay una web que me tiene muy nervioso
    (11.65, 13.30, f'seq:{REC}:0:5', 0, 1, 'in'),        # intensofragancias.com (la portada)
    (13.30, 15.26, f'seq:{REC}:6:20', 0, 1, 'none'),     # Tocas la lupa, escribes mi nombre y…
    (15.26, 16.12, f'seq:{REC}:21:34', 0, 1, 'in'),      # …me encuentras (Nº 222, 6,95 €)
    (16.12, 17.60, 'vid/K10.mp4', 0.3, 1.0, 'in'),       # Pero desde 6,95 €
    (17.60, 18.14, 'vid/K12.mp4', 0.2, 1.0, 'in'),       # ¿Que dura?
    (18.14, 19.24, 'img/C07.png', 0, 1, 'in'),           # De 8 a 12 horas
    (19.24, 19.74, 'img/N2.png', 0, 1, 'out'),           # Tanto como yo
    (19.74, 22.12, 'vid/K11.mp4', 0.3, 1.0, 'in'),       # Y encima, en cada pedido te regalan dos decants
    (22.12, 23.42, 'img/N3.png', 0, 1, 'in'),            # Yo solo te regalaba la caja
    (23.42, 23.92, 'vid/K12.mp4', 1.6, 1.0, 'in'),       # Haz la prueba
    (23.92, 25.10, 'vid/K13.mp4', 0.0, 1.0, 'in'),       # Y si no notas la diferencia
    (25.10, 26.66, 'img/S1.png', 0, 1, 'in'),            # es que me estabas pagando el nombre
    (26.66, 30.40, 'img/C09.png', 0, 1, 'in'),           # Intenso. Fragancias para cada día + cierre
]
END = 30.40
ENDCARD = ('img/END.png', 26.66)  # logo, buscador y web desde «Intenso»
# (archivo, desde, duración, volumen dB, momento)
SFX = [
    ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 1.95),
    ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -21, 3.38),
    ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 3.81),
    ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 4.12),
    ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 4.43),
    ('aud/sfx_shimmer_0.wav', 0.0, 1.2, -23, 4.95),
    ('aud/sfx_spray_1.wav', 0.0, 1.2, -18, 6.50),
    ('aud/sfx_whoosh_1.wav', 0.10, 1.0, -22, 8.35),
    ('aud/sfx_glass_1.wav', 0.05, 0.8, -21, 9.05),
    ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -22, 11.55),
    *[('aud/sfx_tick_1.wav', 0.0, 0.25, -28, 13.75 + 0.18 * k) for k in range(7)],   # teclas
    ('aud/sfx_shimmer_1.wav', 0.0, 1.2, -22, 16.10),
    ('aud/sfx_spray_0.wav', 0.0, 1.2, -19, 17.62),
    ('aud/sfx_boom_1.wav', 0.0, 2.0, -18, 19.22),
    ('aud/sfx_glass_0.wav', 0.05, 0.8, -21, 22.15),
    ('aud/sfx_spray_1.wav', 0.0, 1.0, -19, 23.44),
    ('aud/sfx_whoosh_1.wav', 0.10, 1.0, -22, 23.85),
    ('aud/sfx_boom_0.wav', 0.0, 2.4, -16, 26.62),
    ('aud/sfx_shimmer_0.wav', 0.0, 1.6, -22, 28.40),
]


def zexpr(kind, n):
    p = f'(on/{max(n - 1, 1)})'
    e = f'(1-pow(1-{p},3))'
    return {'in': f'1.0+0.08*{p}', 'out': f'1.16-0.16*{e}', 'none': '1.0'}[kind]


def shot(k, s, tmp):
    a, b, src, ss, sp, z = s
    n = round(b * FPS) - round(a * FPS)
    out = os.path.join(tmp, f'{k:02d}.mp4')
    pre = 'scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,setsar=1'
    zp = f"zoompan=z='{zexpr(z, n)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS}"
    grade = 'eq=contrast=1.05:saturation=1.04,vignette=PI/5,noise=alls=5:allf=t,' if not src.startswith('seq:') else ''
    post = f"{grade}format=yuv420p"
    if src.startswith('vid/'):
        inp = ['-ss', str(ss), '-i', src]
        vf = f"setpts=PTS/{sp},fps={FPS},{pre},{zp},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"
    elif src.startswith('img/'):
        inp = ['-loop', '1', '-framerate', str(FPS), '-i', src]
        vf = f"{pre},{zp},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"
    else:  # seq:<carpeta>:<de>:<a> → los fotogramas repartidos por igual en la duración del plano
        _, d, i0, i1 = src.split(':'); fr = list(range(int(i0), int(i1) + 1))
        lst = os.path.join(tmp, f'{k:02d}.txt'); dur = (b - a) / len(fr)
        open(lst, 'w').write(''.join(f"file '{os.path.abspath(d)}/{i:04d}.jpg'\nduration {dur:.4f}\n" for i in fr)
                             + f"file '{os.path.abspath(d)}/{fr[-1]:04d}.jpg'\n")
        inp = ['-f', 'concat', '-safe', '0', '-i', lst]
        vf = f"fps={FPS},{pre},{zp},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-vf', vf, '-frames:v', str(n), '-an',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-r', str(FPS), out], check=True)
    return out


def main(D, OUT):
    os.chdir(D); tmp = os.path.join(D, 'ed', 'tmp_full'); os.makedirs(tmp, exist_ok=True)
    parts = [shot(k, s, tmp) for k, s in enumerate(SHOTS)]
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    base = os.path.join(tmp, 'base.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
    ec, et = ENDCARD
    ins = ['-i', base, '-framerate', str(FPS), '-i', 'ed/subs_full/%05d.png', '-loop', '1', '-framerate', str(FPS), '-i', ec,
           '-i', 'vo4/vo_final.wav', '-i', 'aud/music_1.wav']
    fc = [f"[2:v]format=rgba,fade=t=in:st={et}:d=0.5:alpha=1,trim=0:{END}[ec]",
          f"[0:v][ec]overlay=0:0:enable='gte(t,{et})'[v1]",
          f"[v1][1:v]overlay=0:0:eof_action=pass,trim=0:{END},setpts=PTS-STARTPTS,format=yuv420p[vout]",
          f"[3:a]apad=whole_dur={END},atrim=0:{END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[vo][vok]",
          f"[4:a]atrim=4:{4 + END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume=-10dB,"
          f"afade=t=in:d=0.3,afade=t=out:st={END - 1.2}:d=1.2[mu]",
          "[mu][vok]sidechaincompress=threshold=0.04:ratio=4:attack=15:release=300[mud]"]
    labs = ['[vo]', '[mud]']
    for i, (f, fr, du, vol, at) in enumerate(SFX):
        ins += ['-i', f]; j = 5 + i; ms = int(at * 1000)
        fc.append(f"[{j}:a]atrim={fr}:{fr + du},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                  f"volume={vol}dB,afade=t=out:st={max(du - 0.2, 0)}:d=0.2,adelay={ms}|{ms}[s{i}]")
        labs.append(f'[s{i}]')
    fc.append(''.join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,"
              "aresample=48000,asetpts=N/SR/TB[aout]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(END), '-movflags', '+faststart', OUT], check=True)


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]))
