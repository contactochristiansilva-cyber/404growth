# uso: mux.sh <archivo> <s1> <s2> <s3> <s4>
F=$1; o=0; i=1; shift; mkdir -p out
declare -A N=([1]="Reel 1 - El puntero roto" [2]="Reel 2 - Los zapatos que no tenia" [3]="Reel 3 - La abuela de 72" [4]="Reel 4 - La campana")
for s in "$@"; do tail -c +$((o+1)) "$F" | head -c $s > /tmp/r$i.h264; o=$((o+s))
ffmpeg -v error -y -r 30 -f h264 -i /tmp/r$i.h264 -i a/f$i.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "out/${N[$i]}.mp4"; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,color_space -of csv=p=0 "out/${N[$i]}.mp4"; i=$((i+1)); done; ls -la out
