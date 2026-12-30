# Timeline of KV-D008-M: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=986; TOT=NF/FPS; END=902/24
A,B,C,D,E,F,G='s01-l01-raju','s02-l02-sagar','s02-l03-raju','s03-l04-chacha-ji','s03-l05-sagar','s04-l06-raju','s04-l07-chacha-ji'
P=[(A,.95,0,1.42,.12),(A,.85,1.45,3.76,1.95),(A,.88,3.78,4.73,4.72),(B,1.0,0,.66,6.1),(B,.90,.70,3.88,7.15),(C,1.08,0,1.74,10.85),(D,1.0,0,.75,13.5),(D,1.08,.85,2.80,14.35),(D,1.12,2.86,4.35,16.3),(E,1.15,0,1.25,19.35),(E,.88,1.3,4.6,20.5),(E,.95,4.7,6.73,24.3),(F,.85,0,.85,26.8),(F,.88,.9,2.35,28.05),(F,.95,2.4,4.28,29.95),(G,1.0,0,4.15,32.6)]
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
'a':('s1a',0,144,[(0,.0)]+d('a1',A,2)+d('a2',A,2)+d('a3',A,2)+[(6.1,6.95)],[(0,704),(6.0,640)]),
'b':('s2a',144,322,[(5.95,.0)]+d('b1',B,2)+d('b2',B,2)+d('b3',C,2)+[(13.5,7.6)],[(6,716),(13.4,680)]),
'c':('s3a',322,462,[(13.35,.0)]+d('c1',D,2)+d('c2',D,2)+d('c3',D,2)+[(19.3,5.75)],[(13.4,716),(19.25,700)]),
'd':('s3bf',462,640,[(19.2,.0)]+d('d1',E,2)+d('d2',E,2)+d('d3',E,2)+[(26.75,7.95)],[(19.25,716),(26.7,680)]),
'e':('s4a',640,778,[(26.65,.0)]+d('e1',F,1)+d('e2',F,2)+d('e3',F,2)+[(32.5,6.9)],[(26.7,716),(32.4,684)]),
'f':('s4b',778,NF,[(32.35,.72)]+d('f1',G,2)+[(37.6,5.9),(41.1,7.95)],[(32.4,716),(37.6,660),(41.1,660)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
for f,i,t in ((A,4,1.55),(A,13,3.88),(B,1,.78),(D,1,.93),(D,5,2.92),(E,3,1.42),(E,13,4.78),(F,3,.98),(F,8,2.47)): AL[f+'.wav']['w'][i][1]=t   # words that begin a new voice piece
CUE=[(A,0,4),(A,4,6),(A,6,9),(A,9,13),(A,13,16),(B,0,1),(B,1,4),(B,4,7),(B,7,9),(B,9,11),(C,0,3),(C,3,6),(D,0,1),(D,1,5),(D,5,8),(E,0,3),(E,3,5),(E,5,9),(E,9,13),(E,13,17),(E,17,19),(F,0,3),(F,3,6),(F,6,8),(F,8,12),(F,12,14),(G,0,2),(G,2,4),(G,4,8),(G,8,11)]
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
