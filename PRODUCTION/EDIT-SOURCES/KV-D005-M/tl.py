# Timeline of KV-D005-M: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=958; TOT=NF/FPS; END=874/24
A,G1,R1,C1,G2,C2,C3='s01-l01-chacha-ji','s02-l02-ganesh','s02-l03-raju','s02-l04-chacha-ji','s03-l05-ganesh','s03-l06-chacha-ji','s04-l07-chacha-ji'
# (file, speed, from, to, reel start); from/to are in the recorded voice
P=[(A,1.15,0,4.86,.05),(A,1.13,5.06,8.60,4.36),(A,1.02,8.84,10.5,7.70),
(G1,.92,0,.90,9.683),(G1,.86,1.04,1.72,10.803),(R1,.82,0,.72,11.903),(R1,.86,.80,2.10,13.203),(R1,.80,2.19,3.05,15.283),
(C1,.84,0,1.0,16.933),(C1,.95,1.12,2.60,18.983),(G2,.96,0,1.92,23.003),(C2,.82,0,2.26,25.633),(C3,.92,0,1.12,29.003),(C3,.90,1.14,3.52,31.103),(C3,.92,3.60,5.5,34.103)]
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
'a':('s1a',0,182,[(0,.06)]+d('a1',A)+d('a2',A)[:-1]+d('a3',A)[:-2]+d('a4',A)[1:]+[(7.7,7.74)],[(0,720),(7.6,702)]),
'b':('s2a',182,225,[(7.5,2.35),(9.5,4.2)],[(7.6,434),(9.4,448)]),
'c':('s2a',225,283,[(9.28,4.05)]+d('c1',G1,1)+d('c2',G1,1)+[(11.88,6.5)],[(9.4,712),(11.8,694)]),
'd':('s2b',283,401,[(11.74,.0)]+d('d1',R1,1)+d('d2',R1)+d('d3',R1,1)+[(16.78,5.95)],[(11.8,720),(16.7,704)]),
'e':('s2c',401,545,[(16.58,.0)]+d('e1',C1,1)+d('e2',C1)+[(22.78,6.85)],[(16.7,720),(22.7,650)]),
'f':('s3a',545,694,[(22.68,.0),(24.95,2.0)]+d('g1',C2)+[(28.98,6.6)],[(22.7,470),(23.1,476),(24.3,590),(25.6,718),(28.9,708)]),
'h':('s4a',694,NF,[(28.83,.0)]+d('h1',C3,1)+d('h2',C3)[:-2]+d('h3',C3)[2:]+d('h4',C3)+[(36.6,7.42),(39.9,7.93)],[(28.9,720),(36.4,700),(39.9,696)]),
}
AL={}
for p in range(4):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
CUE=[(A,0,4),(A,4,9),(A,9,12),(A,12,15),(A,15,18),(A,18,20),(A,20,23),(A,23,27),(G1,0,3),(G1,3,5),(R1,0,2),(R1,2,7),(R1,7,9),(C1,0,2),(C1,2,4),(G2,0,2),(G2,2,4),(G2,4,9),(C2,0,2),(C2,2,7),(C3,0,3),(C3,3,5),(C3,5,8),(C3,8,11),(C3,11,13)]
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
