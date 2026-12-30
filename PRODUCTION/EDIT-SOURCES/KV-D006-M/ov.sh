# draw graphics in 16 pieces, 5 at once, then join with the sound -> m1.mp4
rm -f o_*.mp4; python -c "
c=[round(1054*i/16) for i in range(17)]
for i in range(16): print(c[i]/24,c[i+1]/24,'o_%02d.mp4'%i)" | tr -d '\r' | xargs -P 5 -L 1 node overlay.mjs > ov.log 2>&1
ls o_*.mp4 | sed "s/.*/file '&'/" > ol.txt; ffmpeg -v error -y -f concat -i ol.txt -c copy ov.mp4
ffmpeg -v error -y -i ov.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart m1.mp4
grep -iv "^drawn" ov.log | head; ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration,color_space -of csv=p=0 m1.mp4
