# render.sh <shots…>: every shot in chunks, 9 at once, then chunks joined without re-encoding
for k in "$@"; do n=$(python -c "from tl import S;a=S['$k'];print(max(1,round((a[2]-a[1]+16)/50)))"); for ((c=0;c<n;c++)); do echo $k $c $n; done; done > rj.txt
xargs -P 9 -L 1 python shots.py < rj.txt
for k in "$@"; do ls sh_${k}_?.mp4 | sed "s/.*/file '&'/" > cl_$k.txt; ffmpeg -v error -y -f concat -i cl_$k.txt -c copy sh_$k.mp4; echo "$k $(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 sh_$k.mp4)"; done
