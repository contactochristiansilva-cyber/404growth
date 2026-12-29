C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
while [ "$(grep -l '^ok' v3/rA.log v3/rB.log | wc -l)" -lt 2 ]; do sleep 3; done
for v in A B; do
ffmpeg -nostdin -v error -y -i v3/base$v.mp4 -i v3/mix$v.wav -filter_complex "[0:v]split[x][y];[y]hqdn3d=2:1.5:3:3[z]" -map "[x]" -map 1:a -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 28M -c:a aac -b:a 256k -shortest $C v3/meta$v.mp4 -map "[z]" -map 1:a -c:v libx264 -preset medium -b:v 3M -maxrate 4M -bufsize 7M -c:a aac -b:a 160k -shortest $C v3/wa$v.mp4
done; echo ok > v3/fin.ok
