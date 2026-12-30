# Timeline of KV-D006-M: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=1054; TOT=NF/FPS; END=970/24
A,B,C,D,E,F,G='s01-l01-sarpanch','s02-l02-raju','s02-l03-laxman','s02-l04-ganesh','s03-l05-sarpanch','s03-l06-raju','s04-l07-sagar'
# (file, speed, from, to, reel start); from/to are in the recorded voice
P=[(A,.92,0,1.18,.15),(A,1.05,1.24,4.61,1.75),(A,1.10,4.61,7.89,5.15),(B,.92,0,.95,8.42),(B,.92,1.02,3.33,9.96),(C,.80,0,.52,12.60),(C,.80,.62,2.26,13.42),(D,.86,0,3.27,15.62),
(E,.95,0,.90,19.70),(E,.98,.96,1.92,20.80),(E,1.12,1.97,5.2,21.95),(E,.95,5.25,5.95,25.10),(E,1.05,5.97,8.34,26.20),(F,.82,0,.52,28.60),(F,.82,.53,1.68,29.60),(F,.85,1.70,3.33,31.35),(G,.92,0,1.185,34.25),(G,.86,1.185,4.78,35.90)]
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
'a':('s1a',0,200,[(0,.05)]+[(o(A,.04),.21),(o(A,.5),.9),(o(A,1.05),1.69)]+d('a2',A)+d('a3',A,5)+[(8.4,7.62)],[(0,720),(8.3,690)]),
'b':('s2a',200,226,[(8.25,.0)]+d('b1',B,1)+[(9.5,1.12)],[(8.3,720),(9.4,714)]),
'r':('s1a',226,239,[(9.35,7.46),(10.0,7.93)],[(9.4,660),(10,656)]),
'k':('s2a',239,299,[(9.9,3.62)]+d('b2',B)+[(12.55,6.35)],[(9.96,712),(12.5,700)]),
'c':('s2b',299,372,[(12.38,.88)]+d('c1',C,1)+d('c2',C)+[(15.6,4.80)],[(12.46,720),(15.5,706)]),
'd':('s2c',372,470,[(15.42,.12)]+d('d1',D,2)+[(19.65,4.30)],[(15.5,720),(19.6,704)]),
'e':('s3a',470,686,[(19.5,.0)]+d('e1',E,1)+d('e2',E,1)+d('e3',E,5)+d('e4',E,1)+d('e5',E)+[(28.65,7.8)],[(19.6,720),(28.6,694)]),
'f':('s3b',686,818,[(28.45,.0)]+d('f1',F)+d('f2',F)+d('f3',F)+[(34.15,5.95)],[(28.6,720),(34,704)]),
'g':('s4a',818,NF,[(34.0,.05)]+d('g1',G)[:-1]+[(o(G,1.16),1.22)]+d('g2',G,4)+[(40.42,6.5),(43.9,7.93)],[(34.1,704),(40.4,720),(43.9,720)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
CUE=[(A,0,2),(A,2,5),(A,5,8),(A,8,12),(A,12,16),(A,16,19),(A,19,21),(B,0,2),(B,2,6),(B,6,10),(C,0,1),(C,1,3),(C,3,8),(D,0,2),(D,2,4),(D,4,6),(D,6,9),(E,0,2),(E,2,4),(E,4,8),(E,8,12),(E,12,14),(E,14,19),(E,19,22),(F,0,1),(F,1,3),(F,3,6),(F,6,9),(F,9,12),(G,0,3),(G,3,5),(G,5,9),(G,9,11),(G,11,14)]
SUB=[]
for f,i,j in CUE:
    X=AL[f+'.wav']['w'][i:j]; x=[[q[0].replace('डॉक्टर','डॉ.'),round(o(f,q[1]+.02),3)] for q in X]; SUB.append([round(max(x[0][1]-.04,.03),3),round(o(f,X[-1][1]+.02)+(X[-1][2]-X[-1][1])+.22,3),x])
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
