rm -f seg*.mp4; python -c "
from tl import S,CARD; S[CARD[0]]=('',)+CARD[1:]
for k,v in S.items():
    a,b=v[1],v[2]; n=max(1,round((b-a)/75))
    for i in range(n): print(k,a+(b-a)*i//n,a+(b-a)*(i+1)//n)" | tr -d '\r' | xargs -P 8 -L 1 python join.py
ls seg*.mp4 | sed "s/.*/file '&'/" > sl.txt; ffmpeg -v error -y -f concat -i sl.txt -c copy base.mp4; ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 base.mp4
