"""Anuncio 1 · tramo 1, ritmo de la v1 (un plano por frase), subtítulos en negativo (la letra invierte el vídeo), voz de Martin Osborne (ElevenLabs) a 1,25x.
Cada plano se renderiza aparte (recorte 9:16, velocidad, zoom con curva, destello) y luego se unen con subtítulos, voz, música y efectos.
Uso: python3 edit1c.py <carpeta de trabajo con img/ vid/ vo4/ aud/ ed/subs1c/> <salida.mp4>"""
import os, sys, subprocess

FPS = 30
# (inicio, fin, fuente, desde (s, solo vídeo), velocidad, zoom, destello)
# zoom: 'in' acerca despacio · 'out' golpe que se abre · 'punch' acercamiento rápido · 'pan' deriva lateral
SHOTS = [
    (0.00, 1.14, 'vid/V1.mp4', 0.0, 1.0, 'in', 0),        # Tenemos que hablar
    (1.14, 2.08, 'vid/V3.mp4', 0.9, 1.0, 'in', 0),        # Soy tu perfume
    (2.08, 3.16, 'vid/V2.mp4', 0.0, 1.0, 'in', 0),        # Sí, el caro
    (3.16, 4.24, 'vid/K7.mp4', 0.4, 1.0, 'in', 0),        # Llevamos años juntos
    (4.24, 4.61, 'img/C1.png', 0, 1, 'out', 0),           # y te lo he puesto difícil (carrusel)
    (4.61, 4.97, 'img/C3.png', 0, 1, 'out', 0),
    (4.97, 5.33, 'img/C2.png', 0, 1, 'out', 0),
    (5.33, 5.70, 'img/C4.png', 0, 1, 'out', 0),
    (5.70, 6.62, 'vid/K8.mp4', 0.3, 1.0, 'in', 0),        # Más de 100 euros
    (6.62, 7.50, 'vid/V4.mp4', 0.5, 1.0, 'in', 0),        # cada vez que me acabo
    (7.50, 8.66, 'vid/K5.mp4', 0.0, 0.5, 'in', 0),        # Me echas una sola pulverización
    (8.66, 9.68, 'img/S2.png', 0, 1, 'in', 0),            # para que no me vaya
    (9.68, 11.20, 'vid/K6.mp4', 1.5, 1.3, 'in', 0),       # y me guardas para los sábados
]
END = 11.20
# (archivo, desde, duración, volumen dB, momento)
SFX = [
    ('aud/sfx_boom_0.wav', 0.0, 2.0, -17, 2.60),
    ('aud/sfx_whoosh_0.wav', 0.15, 1.0, -21, 4.10),
    ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 4.61),
    ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 4.97),
    ('aud/sfx_tick_0.wav', 0.0, 0.4, -25, 5.33),
    ('aud/sfx_shimmer_0.wav', 0.0, 1.2, -23, 5.90),
    ('aud/sfx_spray_1.wav', 0.0, 1.2, -18, 7.55),
    ('aud/sfx_whoosh_1.wav', 0.10, 1.0, -22, 9.55),
    ('aud/sfx_glass_1.wav', 0.05, 0.8, -21, 10.40),
]


def zexpr(kind, n):
    p = f'(on/{max(n - 1, 1)})'
    e = f'(1-pow(1-{p},3))'
    return {'in': f'1.0+0.08*{p}', 'out': f'1.16-0.16*{e}', 'punch': f'1.0+0.22*{e}', 'pan': '1.10'}[kind]


def shot(k, s, tmp):
    a, b, src, ss, sp, z, fl = s
    d = b - a; n = round(b * FPS) - round(a * FPS)
    out = os.path.join(tmp, f'{k:02d}.mp4')
    pre = 'scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,setsar=1'
    x = "iw/2-(iw/zoom/2)" if z != 'pan' else f"(iw-iw/zoom)*(0.15+0.7*on/{max(n - 1, 1)})"
    zp = f"zoompan=z='{zexpr(z, n)}':x='{x}':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS}"
    post = f"eq=contrast=1.05:saturation=1.04,vignette=PI/5,noise=alls=5:allf=t,format=yuv420p"
    if fl:
        post += ",fade=t=in:st=0:d=0.1:color=0xFFF4D6,format=yuv420p"
    if src.startswith('vid/'):
        inp = ['-ss', str(ss), '-i', src]
        vf = f"setpts=PTS/{sp},fps={FPS},{pre},{zp},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"
    else:
        inp = ['-loop', '1', '-framerate', str(FPS), '-i', src]
        vf = f"{pre},{zp},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-vf', vf, '-frames:v', str(n), '-an',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-r', str(FPS), out], check=True)
    return out


def main(D, OUT):
    os.chdir(D); tmp = os.path.join(D, 'ed', 'tmp1c'); os.makedirs(tmp, exist_ok=True)
    parts = [shot(k, s, tmp) for k, s in enumerate(SHOTS)]
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    base = os.path.join(tmp, 'base.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
    ins = ['-i', base, '-framerate', str(FPS), '-i', 'ed/subs1n/%05d.png', '-i', 'vo4/vo_final.wav', '-i', 'aud/music_1.wav']
    fc = [f"[0:v]format=gbrp,split=2[va][vb];[vb]negate[vn];[1:v]format=rgba,alphaextract,format=gbrp[mk];"
          f"[va][vn][mk]maskedmerge,format=yuv420p,trim=0:{END},setpts=PTS-STARTPTS[vout]",
          f"[2:a]atrim=0:{END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[vo][vok]",
          f"[3:a]atrim=4:{4 + END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume=-10dB,"
          f"afade=t=in:d=0.3,afade=t=out:st={END - 0.6}:d=0.6[mu]",
          "[mu][vok]sidechaincompress=threshold=0.04:ratio=4:attack=15:release=300[mud]"]
    labs = ['[vo]', '[mud]']
    for i, (f, fr, du, vol, at) in enumerate(SFX):
        ins += ['-i', f]; j = 4 + i; ms = int(at * 1000)
        fc.append(f"[{j}:a]atrim={fr}:{fr + du},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                  f"volume={vol}dB,afade=t=out:st={max(du - 0.25, 0)}:d=0.25,adelay={ms}|{ms}[s{i}]")
        labs.append(f'[s{i}]')
    fc.append(''.join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000,asetpts=N/SR/TB[aout]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT], check=True)


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]))
