# Timeline of KV-D005-E: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=1128; TOT=NF/FPS; END=1044/24
A,B,C,D,E,F='s01-l01-raju','s01-l02-chacha-ji','s02-l03-sagar','s03-l04-chacha-ji','s03-l05-raju','s04-l06-sagar'
# (file, speed, from, to, reel start); from/to are in the recorded voice
P=[(A,.86,0,.585,.05),(A,.95,.585,1.80,1.12),(A,1.13,1.86,3.76,2.56),(A,1,3.76,4.86,4.33),(A,.92,4.90,6.74,5.52),
(B,.82,0,.93,7.62),(B,.86,.98,1.68,8.76),(B,.92,1.70,5.78,9.90),(C,1.10,0,1.08,14.55),(C,1.12,1.10,5.78,15.72),(C,1.12,5.80,7.18,20.02),(C,1.14,7.19,9.55,21.36),(C,1,9.58,11.43,23.55),
(D,1.08,0,2.12,25.55),(D,.97,2.18,4.86,27.92),(D,.95,4.93,7.41,31.0),(E,.82,0,1.28,33.40),(E,.82,1.28,2.80,35.30),(F,.92,0,2.40,37.58),(F,1,2.40,5.12,40.68)]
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
'a':('s1a',0,180,[(0,.0)]+d('a1',A,1)+d('a2',A)+d('a3',A)+d('a4',A)+d('a5',A)+[(7.6,7.66)],[(0,720),(7.5,704)]),
'b':('s1b',180,348,[(7.4,.12)]+d('b1',B)+d('b2',B,1)+d('b3',B)+[(14.6,7.75)],[(7.5,720),(14.5,700)]),
'c':('s2a',348,542,[(14.42,.0)]+d('c1',C)+d('c2',C)+d('c3',C)+d('c4',C)+d('c5',C)+[(22.8,7.75)],[(14.5,720),(22.6,692)]),
'c_':('s2a',542,612,[(22.5,2.65),(25.6,4.95)],[(22.58,456),(25.5,462)]),
'd':('s3a',612,797,[(25.45,.0)]+d('d1',D)+d('d2',D)+d('d3',D)+[(33.8,7.93)],[(25.5,720),(33.2,692)]),
'e':('s3b',797,900,[(33.15,.0)]+d('e1',E)[:-1]+[(o(E,1.25),1.84)]+d('e2',E)+[(37.6,5.0)],[(33.2,712),(37.5,700)]),
'f':('s4a',900,NF,[(37.43,.0)]+d('f1',F)+d('f2',F)+[(43.53,6.45),(47.0,7.93)],[(37.5,700),(43.5,720),(47.0,720)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
CUE=[(A,0,2),(A,2,6),(A,6,9),(A,9,11),(A,11,13),(A,13,17),(B,0,1),(B,1,3),(B,3,6),(B,6,10),(B,10,14),(C,0,3),(C,3,7),(C,7,9),(C,9,14),(C,14,17),(C,17,20),(C,20,23),(C,23,25),(C,25,28),(C,28,30),(D,0,3),(D,3,6),(D,6,9),(D,9,12),(D,12,15),(D,15,18),(E,0,4),(E,4,7),(E,7,11),(F,0,2),(F,2,5),(F,5,8),(F,8,12),(F,12,15),(F,15,18)]
SUB=[]
for f,i,j in CUE:
    X=AL[f+'.wav']['w'][i:j]; x=[[q[0],round(o(f,q[1]+.02),3)] for q in X]; SUB.append([round(max(x[0][1]-.04,.03),3),round(o(f,X[-1][1]+.02)+(X[-1][2]-X[-1][1])+.22,3),x])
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
