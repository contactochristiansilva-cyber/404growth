timeout 280 node cap.js ${2:-540} ${3:-4} still $1 | grep -v -e GL -e non-ind -e 404
IFS=, read -ra T <<< "$1"; ffmpeg -v error -y -i s_${T[0]}.jpg -i s_${T[1]}.jpg -i s_${T[2]}.jpg -i s_${T[3]}.jpg -i s_${T[4]}.jpg -i s_${T[5]}.jpg -filter_complex "[0][1][2]hstack=3[a];[3][4][5]hstack=3[b];[a][b]vstack,scale=1620:-2" st.jpg
