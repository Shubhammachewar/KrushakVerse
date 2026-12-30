# Timeline of KV-D008-E: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=1094; TOT=NF/FPS; END=1010/24
A,B,C,D,E,F,G,H='s01-l01-raju','s01-l02-sagar','s02-l03-sagar','s02-l04-sagar','s03-l05-raju','s03-l06-sagar','s04-l07-sagar','s04-l08-raju'
M='s04-l07n-sagar'   # new take: बहुत नाज़ुक
P=[(A,1.0,0,.80,.10),(A,1.08,.94,3.0,1.15),(A,1.0,3.19,4.30,3.33),(B,1.08,0,2.2,4.55),(B,1.10,2.29,4.15,6.85),
(C,1.10,.06,.70,8.80),(C,1.0,.90,1.55,9.65),(C,1.05,1.72,4.68,10.85),(C,.88,4.72,6.25,13.85),(D,1.0,0,5.1,15.9),(E,1.0,.02,1.32,21.25),(E,.95,1.66,2.35,22.80),(F,1.05,.04,7.1,23.9),
(M,1.20,0,2.36,30.94),(G,1.08,1.87,4.55,33.0),(G,1.10,4.70,6.3,35.85),(G,1.05,6.35,7.5,37.45),(H,1.0,0,.85,39.0),(H,1.0,1.03,2.30,40.2)]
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
'a':('s1a',0,209,[(0,.0)]+d('a1',A,2)+[q for q in d('a2',A,2) if q[0]<o(A,2.3)]+[(o(A,2.96),2.60)]+d('a3',A,2)+d('b1',B,2)+d('b2',B,2)+[(8.8,7.95)],[(0,700),(8.7,640)]),
'b':('s2a',209,378,[(8.65,.0)]+d('c1',C,2)+d('c2',C,2)+[q for q in d('c3',C,2) if q[0]<o(C,4.0)]+[(o(C,4.6),5.23)]+d('c4',C,2)+[(15.8,7.75)],[(8.7,716),(15.7,690)]),
'c':('s2b',378,506,[(15.7,.3),(21.1,5.7)],[(15.7,716),(21.1,660)]),
'e':('s3a',506,570,[(21.05,.03)]+d('e1',E,2)+[(o(E,1.69),1.55),(o(E,2.13),1.88)]+[(23.8,2.75)],[(21.1,700),(23.7,670)]),
'f':('s3b',570,742,[(23.7,.3),(31.0,7.6)],[(23.7,716),(30.9,660)]),
'g':('s4a',742,930,[(30.88,.0)]+d('g1',M,2)+d('g2',G,2)+d('g3',G,2)+d('g4',G,2)+[(38.8,7.45)],[(30.9,716),(38.7,714)]),
'h':('s4b',930,NF,[(38.7,.62)]+d('h1',H,1)+d('h2',H,2)+[(42.1,4.1),(45.6,7.0)],[(38.75,716),(42,680),(45.6,680)]),
}
AL={}
for p in (0,1,2,7):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
for f,i,t in ((A,2,.97),(A,10,3.22),(B,8,2.31),(C,0,.08),(C,1,.92),(C,2,1.74),(C,10,4.75),(C,11,5.08),(E,0,.04),(E,4,1.69),(F,0,.07),(F,1,.8),(G,7,1.89),(G,8,2.1),(G,17,4.74),(G,20,6.39),(H,3,1.06)): AL[f+'.wav']['w'][i][1]=t   # words that begin a new voice piece
CUE=[(A,0,2),(A,2,6),(A,6,10),(A,10,15),(B,0,3),(B,3,8),(B,8,12),(B,12,14),(C,0,2),(C,2,6),(C,6,10),(C,10,16),(D,0,4),(D,4,10),(D,10,15),(E,0,4),(E,4,5),(F,0,2),(F,2,5),(F,5,10),(F,10,14),(F,14,17),(M,0,4),(M,4,7),(G,7,12),(G,12,17),(G,17,20),(G,20,24),(H,0,3),(H,3,7)]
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
