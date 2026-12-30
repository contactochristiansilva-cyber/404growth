C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709"
V="-c:v libx264 -preset medium -b:v 6300k -maxrate 11M -bufsize 20M"
ffmpeg -nostdin -v error -y -i v4/baseA.mp4 -vf hqdn3d=1:0.8:2:2 -an $V $C -pass 1 -passlogfile v4/p2 -f null /dev/null &&
ffmpeg -nostdin -v error -y -i v4/baseA.mp4 -i v4/mixA.wav -map 0:v -map 1:a -vf hqdn3d=1:0.8:2:2 $V $C -pass 2 -passlogfile v4/p2 -c:a aac -b:a 256k -shortest -movflags +faststart v4/metaA2.tmp.mp4 && mv v4/metaA2.tmp.mp4 v4/metaA2.mp4 && echo ok > v4/meta.ok
