# Timeline of KV-D009-M: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=900; TOT=NF/FPS; END=814/24
A,B,C,D,E,F,G='s01-l01-ganesh','s02-l02-raju','s02-l03-sagar','s03-l04-ganesh','s03-l05-sagar','s04-l06-raju','s04-l07-ganesh'
P=[(A,.90,0,.88,.12),(A,.90,1.02,2.41,1.5),(A,.88,2.41,4.29,3.2),(B,1.10,0,1.42,5.6),(B,1.10,1.57,4.16,7.05),(C,1.10,0,2.82,9.6),(C,1.10,2.92,3.80,12.4),(C,1.15,3.87,5.6,13.35),
(D,1.10,0,.97,15.1),(D,1.0,.97,2.86,16.35),(E,1.05,0,.76,18.5),(E,1.0,.92,1.3,19.45),(E,1.10,1.42,2.84,20.15),(E,1.10,2.97,5.54,21.65),(F,1.0,0,1.215,24.2),(F,.90,1.225,2.28,25.75),(F,.88,2.37,2.74,27.2),(F,.88,2.76,3.25,27.8),(G,.85,0,1.24,29.35),(G,.85,1.41,3.14,31.1)]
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
'a':('s1a',0,132,[(0,.0)]+d('a1',A,2)+d('a2',A,2)+d('a3',A,2)+[(5.6,7.6)],[(0,710),(5.5,670)]),
'b':('s2a',132,360,[(5.45,.0)]+d('b1',B,2)+d('b2',B,2)+d('c1',C,2)+[(o(C,2.94),6.09),(o(C,3.75),6.62)]+d('c3',C,2)+[(15.05,7.95)],[(5.5,716),(15,650)]),
'c':('s3a',360,578,[(15.05,.0)]+d('d1',D,2)+d('d2',D,2)+d('e1',E,2)+d('e2',E,2)+d('e3',E,2)+d('e4',E,2)+[(24.1,7.85)],[(15,716),(24,660)]),
'd':('s4a',578,701,[(24.08,.0)]+d('f1',F,2)+d('f2',F,2)+d('f3',F,1)+d('f4',F,1)+[(29.25,5.6)],[(24.1,700),(29.2,660)]),
'e':('s4b',701,NF,[(29.2,.0)]+d('g1',G,2)+d('g2',G,2)+[(33.9,5.4),(37.5,7.95)],[(29.2,716),(33.9,670),(37.5,670)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
for f,i,t in ((A,4,1.05),(A,10,2.43),(B,4,1.6),(C,10,2.95),(C,11,3.92),(D,3,1.0),(E,3,.95),(E,4,1.46),(E,9,3.0),(F,3,1.26),(F,7,2.41),(F,8,2.81),(G,5,1.44)): AL[f+'.wav']['w'][i][1]=t   # words that begin a new voice piece
CUE=[(A,0,4),(A,4,7),(A,7,10),(A,10,13),(A,13,17),(B,0,4),(B,4,7),(B,7,11),(C,0,3),(C,3,7),(C,7,10),(C,10,11),(C,11,15),(D,0,3),(D,3,7),(D,7,10),(E,0,3),(E,3,4),(E,4,9),(E,9,12),(E,12,15),(E,15,17),(F,0,3),(F,3,7),(F,7,9),(G,0,3),(G,3,5),(G,5,8),(G,8,11)]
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
