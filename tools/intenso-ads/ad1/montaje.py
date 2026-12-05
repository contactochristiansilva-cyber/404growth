"""Montador común de los anuncios de Intenso (edición aprobada el 5/12/2026 con el anuncio 1):
un plano por frase, voz de Martin Osborne a 1,25x sin silencios, subtítulos blancos palabra a palabra,
música de cine bajita con efectos discretos y cierre con logo, buscador e intensofragancias.com.

Plano: (inicio, fin, fuente, desde, velocidad, zoom[, opciones])
  fuente: 'vid/X.mp4' · 'img/X.png' · 'seq:<carpeta>:<de>:<a>' (grabación de la web) · 'xf:img/A.png:img/B.png' (fundido de A a B)
  zoom: 'in' (acerca despacio) · 'out' (se abre) · 'none'
  opciones: fy (altura del centro, 0–1) y z0 (zoom de partida) para encuadrar algo que está abajo.
Uso: from montaje import render; render(carpeta, AD, salida)"""
import os, subprocess

FPS = 30
PRE = 'scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,setsar=1'


def zp(kind, n, o):
    p = f'(on/{max(n - 1, 1)})'; e = f'(1-pow(1-{p},3))'; z0 = o.get('z0', 1.0)
    z = {'in': f'{z0}*(1.0+0.08*{p})', 'out': f'{z0}*(1.16-0.16*{e})', 'none': f'{z0}'}[kind]
    fy = o.get('fy', 0.5)
    y = f"max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))"
    return f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='{y}':d=1:s=1080x1920:fps={FPS}"


def shot(k, s, tmp):
    a, b, src, ss, sp, z = s[:6]; o = s[6] if len(s) > 6 else {}
    n = round(b * FPS) - round(a * FPS); d = n / FPS
    out = os.path.join(tmp, f'{k:02d}.mp4')
    web = src.startswith('seq:')
    post = ('' if web else 'eq=contrast=1.05:saturation=1.04,vignette=PI/5,noise=alls=5:allf=t,') + 'format=yuv420p'
    Z = zp(z, n, o)
    if src.startswith('vid/'):
        cmd = ['-ss', str(ss), '-i', src, '-vf', f"setpts=PTS/{sp},fps={FPS},{PRE},{Z},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"]
    elif src.startswith('img/'):
        cmd = ['-loop', '1', '-framerate', str(FPS), '-i', src, '-vf', f"{PRE},{Z},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"]
    elif src.startswith('xf:'):
        _, A, B = src.split(':'); f = min(0.45, d * 0.45); off = max(0.05, d * 0.42 - f / 2)
        cmd = ['-loop', '1', '-framerate', str(FPS), '-t', f'{d + 0.5:.3f}', '-i', A, '-loop', '1', '-framerate', str(FPS), '-t', f'{d + 0.5:.3f}', '-i', B,
               '-filter_complex', f"[0:v]{PRE},{Z},format=yuv420p[a];[1:v]{PRE},{Z},format=yuv420p[b];"
                                  f"[a][b]xfade=transition=fade:duration={f:.3f}:offset={off:.3f},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"]
    else:
        _, dd, i0, i1 = src.split(':'); fr = list(range(int(i0), int(i1) + 1))
        lst = os.path.join(tmp, f'{k:02d}.txt'); du = d / len(fr)
        open(lst, 'w').write(''.join(f"file '{os.path.abspath(dd)}/{i:04d}.jpg'\nduration {du:.4f}\n" for i in fr)
                             + f"file '{os.path.abspath(dd)}/{fr[-1]:04d}.jpg'\n")
        cmd = ['-f', 'concat', '-safe', '0', '-i', lst, '-vf', f"fps={FPS},{PRE},{Z},trim=end_frame={n},setpts=PTS-STARTPTS,{post}"]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *cmd, '-frames:v', str(n), '-an', '-c:v', 'libx264', '-preset', 'fast',
                    '-crf', '14', '-r', str(FPS), out], check=True)
    return out


def auto_sfx(shots):
    """Efectos discretos según el plano: fundido de «quitar» → soplo; teclas en la grabación del buscador."""
    sx = []
    for s in shots:
        a, b, src = s[:3]
        if src.startswith('xf:'):
            sx.append(('aud/sfx_whoosh_1.wav', 0.10, 0.9, -24, a + (b - a) * 0.3))
        if src.startswith('seq:') and s[6:] and s[6].get('keys'):
            k0, nk = s[6]['keys']
            sx += [('aud/sfx_tick_1.wav', 0.0, 0.25, -28, a + k0 + 0.16 * i) for i in range(nk)]
    return sx


def render(D, AD, OUT):
    os.chdir(D); tmp = os.path.join(D, 'ed', 'tmp_' + AD['id']); os.makedirs(tmp, exist_ok=True)
    shots, END = AD['shots'], AD['end']
    parts = [shot(k, s, tmp) for k, s in enumerate(shots)]
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    base = os.path.join(tmp, 'base.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
    et = AD['endcard']
    ins = ['-i', base, '-framerate', str(FPS), '-i', AD['subs'] + '/%05d.png', '-loop', '1', '-framerate', str(FPS), '-i', 'img/END.png',
           '-i', AD['vo'], '-i', 'aud/music_1.wav']
    fc = [f"[2:v]format=rgba,fade=t=in:st={et}:d=0.5:alpha=1,trim=0:{END}[ec]",
          f"[0:v][ec]overlay=0:0:enable='gte(t,{et})'[v1]",
          f"[v1][1:v]overlay=0:0:eof_action=pass,trim=0:{END},setpts=PTS-STARTPTS,format=yuv420p[vout]",
          f"[3:a]apad=whole_dur={END},atrim=0:{END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[vo][vok]",
          f"[4:a]atrim={AD.get('music_at', 4)}:{AD.get('music_at', 4) + END},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
          f"volume=-10dB,afade=t=in:d=0.3,afade=t=out:st={END - 1.2}:d=1.2[mu]",
          "[mu][vok]sidechaincompress=threshold=0.04:ratio=4:attack=15:release=300[mud]"]
    labs = ['[vo]', '[mud]']
    for i, (f, fr, du, vol, at) in enumerate(AD['sfx'] + auto_sfx(shots)):
        ins += ['-i', f]; j = 5 + i; ms = int(at * 1000)
        fc.append(f"[{j}:a]atrim={fr}:{fr + du},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                  f"volume={vol}dB,afade=t=out:st={max(du - 0.2, 0)}:d=0.2,adelay={ms}|{ms}[s{i}]")
        labs.append(f'[s{i}]')
    fc.append(''.join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9,"
              "aresample=48000,asetpts=N/SR/TB[aout]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(END), '-movflags', '+faststart', OUT], check=True)
