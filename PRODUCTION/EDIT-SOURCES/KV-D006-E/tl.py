# Timeline of KV-D006-E: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=1146; TOT=NF/FPS; END=1062/24
A,B,C,D,E='s01-l01-sagar','s01-l02-sarpanch','s02-l03-sagar','s03-l04-sarpanch','s04-l05-sagar'
P=[(A,.92,0,1.85,0.12),(A,.92,1.85,2.24,2.37),(A,.92,2.24,4.08,2.92),(B,1.0,0,1.25,5.15),(B,1.0,1.33,7.5,6.60),(C,1.05,0,13.95,13.0),(D,1.18,0,2.88,26.5),(D,1.18,2.93,7.52,29.15),(D,1.18,7.68,8.50,33.14),(D,1.18,8.64,9.10,33.90),(D,1.18,9.24,11.85,34.32),(E,.88,0,1.56,36.9),(E,.88,1.80,4.55,39.05),(E,.88,4.70,6.12,42.42)]
nm=lambda f,t:f'{f}_{int(round(t*100))}'
VO=[(nm(f,t),a/t,b/t,s) for f,t,a,b,s in P]
def o(f,v):   # recorded-voice time -> reel; a time inside a removed silence moves to the next piece
    Q=[p for p in P if p[0]==f]
    for _,t,a,b,s in Q:
        if v<b-.015: return s+max(v-a,0)/t
    _,t,a,b,s=Q[-1]; return s+(v-a)/t
try: W=json.load(open('dtw.json'))
except Exception: W={}
d=lambda k,f,step=2:[(o(f,x),y) for x,y in W[k][::step]]+[(o(f,W[k][-1][0]),W[k][-1][1])] if W else []
S={ # name:(source, first frame, last frame, [(reel time, clip time)], [(time, crop width)])
'a':('s1a',0,121,[(0,.03)]+d('a1',A,2)+d('a2',A,1)+d('a3',A,2)+[(5.1,6.6)],[(0,720),(5,702)]),
'b':('s1b',121,309,[(5.0,.0)]+d('b1',B,2)+d('b2',B,3)+[(12.95,7.93)],[(5.04,720),(12.9,694)]),
'c':('s2a',309,456,[(12.85,.0)]+d('c1',C,3)+[(19.05,5.62)],[(12.88,720),(19,690)]),
'j':('s2b',456,633,[(19.0,.02),(26.4,7.9)],[(19,720),(26.4,720)]),
'd':('s3a',633,882,[(26.35,.0)]+d('d1',D,3)+d('d2',D,3)+d('d3',D,3)+d('d5',D,3)+[(36.8,7.8)],[(26.4,720),(36.7,690)]),
'e':('s4a',882,NF,[(36.75,.0)]+d('e1',E,3)+d('e2',E,3)+d('e3',E,2)+[(44.3,7.3),(47.75,7.93)],[(36.75,660),(44.2,684),(47.7,684)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
CUE=[(A,0,2),(A,2,4),(A,4,7),(A,7,11),(A,11,13),(B,0,4),(B,4,8),(B,8,12),(B,12,16),(B,16,19),(B,19,22),(C,0,3),(C,3,7),(C,7,10),(C,10,15),(C,15,18),(C,18,21),(C,21,23),(C,23,25),(C,25,28),(C,28,32),(C,32,36),(C,36,39),(D,0,3),(D,3,6),(D,6,8),(D,8,11),(D,11,14),(D,14,18),(D,18,20),(D,20,22),(D,22,27),(E,0,2),(E,2,4),(E,4,7),(E,7,9),(E,9,13),(E,13,15),(E,15,17)]
SUB=[]
for f,i,j in CUE:
    X=AL[f+'.wav']['w'][i:j]; x=[[q[0].replace('केवीके','KVK'),round(o(f,q[1]+.02),3)] for q in X]; SUB.append([round(max(x[0][1]-.04,.03),3),round(o(f,X[-1][1]+.02)+(X[-1][2]-X[-1][1])+.22,3),x])
for u,v in zip(SUB,SUB[1:]): u[1]=round(min(u[1],v[0]-.02),3)
for u in SUB:
    for c in [v[1]/FPS for v in S.values()]:
        if u[2][-1][1]+.25<c<u[1]: u[1]=round(c,3)
    for q in u[2]: q[1]=round(min(q[1],u[1]-.15),3)
if __name__=='__main__':
    for (a,b,x),(a2,_,_) in zip(SUB,SUB[1:]+[(99,0,0)]): assert a<b<=a2 and all(a-.06<=y[1]<b for y in x) and b-a>.3,(a,b,x)
    for u in SUB: print(u[0],u[1],' '.join(f'{p}@{q}' for p,q in u[2]))
    json.dump([dict(a=a,b=b,w=x) for a,b,x in SUB],open('words.json','w',encoding='utf-8'),ensure_ascii=False)
    f=lambda t:'00:00:%02d,%03d'%(int(t),round(t%1*1000)%1000)
    open('subs.srt','w',encoding='utf-8').write('\n'.join(f"{i}\n{f(a)} --> {f(b)}\n{' '.join(y[0] for y in x)}\n" for i,(a,b,x) in enumerate(SUB,1))); print('subtitles',len(SUB))
