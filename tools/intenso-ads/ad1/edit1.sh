#!/bin/bash
# Anuncio 1 · tramo 1 (0–9 s) montado: B-rolls de Kling + carrusel de fotos + voz + música + efectos + subtítulos.
# Uso: edit1.sh <carpeta de trabajo con img/ vid/ vo/ aud/ ed/subs1/> <salida.mp4>
set -e
D=$1; OUT=$2; cd "$D"
V="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p"
Z(){ echo "scale=1080:1920,zoompan=z='min(1.0+0.0045*on,1.2)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$1:s=1080x1920:fps=30,setsar=1,format=yuv420p"; }
ffmpeg -v error -y \
  -i vid/V1.mp4 -i vid/V2.mp4 -i vid/V3.mp4 -i vid/V4.mp4 \
  -i img/C1.png -i img/C2.png -i img/C3.png -i img/C4.png \
  -framerate 30 -i ed/subs1/%05d.png \
  -i vo/vo_final.wav -i aud/music_1.wav \
  -i aud/sfx_whoosh_0.wav -i aud/sfx_boom_0.wav -i aud/sfx_glass_1.wav -i aud/sfx_shimmer_0.wav \
  -filter_complex "
[0:v]trim=0:1.52,setpts=PTS-STARTPTS,$V[a];
[4:v]$(Z 9)[c1];[5:v]$(Z 9)[c2];[6:v]$(Z 10)[c3];[7:v]$(Z 10)[c4];
[1:v]trim=0:1.14,setpts=PTS-STARTPTS,$V[b];
[2:v]trim=1.0:3.90,setpts=PTS-STARTPTS,$V[c];
[3:v]trim=0.5:2.67,setpts=PTS-STARTPTS,$V[d];
[a][c1][c2][c3][c4][b][c][d]concat=n=8:v=1:a=0,eq=contrast=1.04:saturation=1.03,vignette=PI/5[base];
[base][8:v]overlay=0:0:shortest=0:eof_action=pass,trim=0:9.0,setpts=PTS-STARTPTS[vout];
[9:a]atrim=0:9.0,asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[vo][vok];
[10:a]atrim=0:9.0,asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume=-11dB,afade=t=in:d=0.6,afade=t=out:st=8.3:d=0.7[mu];
[mu][vok]sidechaincompress=threshold=0.04:ratio=4:attack=20:release=350[mud];
[11:a]atrim=0.15:1.6,asetpts=PTS-STARTPTS,volume=-17dB,adelay=1180|1180,aformat=sample_rates=48000:channel_layouts=stereo[s1];
[12:a]atrim=0:2.5,asetpts=PTS-STARTPTS,volume=-15dB,afade=t=out:st=1.8:d=0.7,adelay=2980|2980,aformat=sample_rates=48000:channel_layouts=stereo[s2];
[13:a]atrim=0.05:0.9,asetpts=PTS-STARTPTS,volume=-20dB,afade=t=out:st=0.6:d=0.25,adelay=4050|4050,aformat=sample_rates=48000:channel_layouts=stereo[s3];
[14:a]atrim=0:1.8,asetpts=PTS-STARTPTS,volume=-22dB,afade=t=out:st=1.2:d=0.6,adelay=6600|6600,aformat=sample_rates=48000:channel_layouts=stereo[s4];
[vo][mud][s1][s2][s3][s4]amix=inputs=6:normalize=0:duration=first,loudnorm=I=-14:TP=-1.2:LRA=9[aout]" \
  -map "[vout]" -map "[aout]" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
