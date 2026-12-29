N=$(python3 -c "import montar as M,math;print(math.ceil(M.E*30-1e-6))")
python3 montar.py r $N cola.mp4 > render2.log 2>&1
F="[0:v]trim=end_frame=$N,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[v]"
C="-pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
ffmpeg -v error -y -i base.mp4 -i cola.mp4 -i out_meta.mp4 -filter_complex "$F;[v]split[x][y];[y]hqdn3d=2:1.5:3:3[z]" -map "[x]" -map 2:a -c:v libx264 -preset medium -crf 19 -maxrate 14M -bufsize 28M -c:a copy $C n_meta.mp4 -map "[z]" -map 2:a -c:v libx264 -preset medium -b:v 5M -maxrate 6M -bufsize 10M -c:a copy $C n_wa.mp4
echo $N > fin.ok
