# Timeline of KV-D007-E: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=1114; TOT=NF/FPS; END=1030/24
A,B,C,D,E,F,G='s01-l01-chacha-ji','s02-l02-sagar','s02-l03-ganesh','s02-l04-laxman','s02-l05-raju','s03-l06-chacha-ji','s04-l07-sagar'
P=[(A,1.0,0,1.85,.12),(A,1.0,2.02,3.445,2.35),(A,1.0,3.445,5.56,4.10),(B,1.12,0,1.47,6.7),(B,.92,1.5,2.82,8.3),(B,1.1,2.82,4.75,9.78),(C,.80,0,2.42,11.85),(C,.85,2.52,3.3,15.0),(D,.85,0,1.08,16.2),(D,.85,1.15,3.55,17.75),(E,.88,0,1.632,20.85),(E,.84,1.632,3.86,22.72),(F,1.0,0,8.52,25.75),(G,1.05,0,2.32,34.65),(G,1.05,2.45,4.68,36.95),(G,1.05,4.9,8.26,39.25)]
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
'a':('s1a',0,158,[(0,.0)]+d('a1',A,2)+d('a2',A,2)+d('a3',A,3)+[(6.65,7.35)],[(0,716),(6.6,680)]),
'b':('s2a',158,282,[(6.5,.0)]+d('b1',B,2)+d('b2',B,2)+d('b3',B,2)+[(11.85,5.75)],[(6.6,720),(11.75,694)]),
'c':('s2b',282,386,[(11.7,.0)]+d('c1',C,2)+d('c2',C,1)+[(16.2,5.95)],[(11.75,720),(16.1,694)]),
'd':('s2c',386,498,[(16.0,.40)]+d('d1',D,2)+d('d2',D,2)+[(20.85,5.15)],[(16.1,720),(20.75,694)]),
'e':('s2d',498,616,[(20.7,.0)]+d('e1',E,2)+d('e2',E,1)+d('e3',E,1)+d('e4',E,1)+[(25.75,6.45)],[(20.75,720),(25.7,694)]),
'f':('s3a',616,830,[(25.6,.0)]+d('f1',F,3)+[(34.65,7.95)],[(25.7,720),(34.6,676)]),
'g':('s4a',830,NF,[(34.55,.0)]+d('g1',G,3)+d('g2',G,3)+d('g3',G,3)+[(42.9,7.85),(46.4,7.95)],[(34.6,676),(42.9,700),(46.4,700)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
for f,i,t in ((A,8,3.47),(D,3,1.19),(E,5,1.66)): AL[f+'.wav']['w'][i][1]=t   # words that begin a new voice piece
CUE=[(A,0,2),(A,2,4),(A,4,8),(A,8,10),(A,10,12),(A,12,14),(B,0,3),(B,3,5),(B,5,9),(B,9,11),(C,0,3),(C,3,5),(C,5,8),(C,8,11),(D,0,3),(D,3,6),(D,6,9),(E,0,3),(E,3,5),(E,5,8),(E,8,11),(E,11,13),(F,0,1),(F,1,5),(F,5,8),(F,8,10),(F,10,14),(F,14,16),(F,16,18),(F,18,21),(G,0,2),(G,2,5),(G,5,7),(G,7,10),(G,10,14),(G,14,16),(G,16,19),(G,19,22),(G,22,25)]
SUB=[]
for f,i,j in CUE:
    X=AL[f+'.wav']['w'][i:j]; x=[[q[0].replace('—',''),round(o(f,q[1]+.02),3)] for q in X]; SUB.append([round(max(x[0][1]-.04,.03),3),round(o(f,X[-1][1]+.02)+(X[-1][2]-X[-1][1])+.22,3),x])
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
