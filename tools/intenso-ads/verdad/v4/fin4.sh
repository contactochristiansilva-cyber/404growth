C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
for v in A B; do ffmpeg -nostdin -v error -y -i v4/base$v.mp4 -i v4/mix$v.wav -vf hqdn3d=2:1.5:3:3 -map 0:v -map 1:a -c:v libx264 -preset veryfast -b:v 3M -maxrate 4M -bufsize 7M -c:a aac -b:a 160k -shortest $C v4/wa$v.tmp.mp4 && mv v4/wa$v.tmp.mp4 v4/wa$v.mp4; done; echo ok > v4/fin.ok
