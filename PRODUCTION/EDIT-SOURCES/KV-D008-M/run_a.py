import json
from dtw import dtw,feat,segs,rd
print('clip speech',segs(feat(rd('s1a.mp4'))[1])); 
W=json.load(open('dtw.json')); import numpy as np
J={'a1':(.09,1.33,.0,1.36),'a2':(1.55,3.65,1.88,4.84),'a3':(3.88,4.57,5.16,6.25)}
for k,(a,b,c,d) in J.items():
    p=dtw('s01-l01-raju.wav',a,b,'s1a.mp4',c,d); t=np.arange(a,b,.15); W[k]=[[round(float(x),2),round(float(np.median(p[np.abs(p[:,0]-x)<.03,1])),2)] for x in t]; print(k,W[k])
json.dump(W,open('dtw.json','w'))
