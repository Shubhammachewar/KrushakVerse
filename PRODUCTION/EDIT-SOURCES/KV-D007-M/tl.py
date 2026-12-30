# Timeline of KV-D007-M: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=1090; TOT=NF/FPS; END=1006/24
A,B,C,D,E,F,G,H='s01-l01-chacha-ji','s01-l02-ganesh','s02-l03-laxman','s02-l04-ganesh','s02-l05-raju','s03-l06-raju','s03-l07-sagar','s04-l08-chacha-ji'
P=[(A,.95,0,5.15,.10),(A,.95,5.38,6.54,5.72),(B,.90,0,.76,7.2),(B,1.05,.84,2.84,8.5),(C,.82,0,.88,10.65),(C,.88,1.0,2.90,11.95),(C,.98,2.92,4.74,14.14),(D,.88,0,.66,16.3),(D,.88,.77,2.90,17.3),(E,.76,0,.82,19.95),(E,.76,.92,2.2,21.2),(F,1.0,0,1.93,23.65),(F,1.0,1.98,2.69,25.7),(F,1.0,2.70,4.15,26.65),(F,1.0,4.2,6.9,28.3),(G,1.1,0,1.28,31.0),(G,1.1,1.34,2.64,32.15),(G,1.1,2.77,4.40,33.35),(H,1.15,0,2.24,34.95),(H,1.12,2.27,3.63,37.15),(H,1.0,3.64,6.44,38.8)]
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
'a':('s1a',0,168,[(0,.0)]+d('a1',A,3)+d('a2',A,2)+[(7.05,7.45)],[(0,640),(7,590)]),
'b':('s1b',168,252,[(6.95,.70)]+d('b1',B,1)+d('b2',B,2)+[(10.55,4.95)],[(7,720),(10.5,700)]),
'c':('s2a',252,387,[(10.45,.0)]+d('c1',C,2)+d('c2',C,3)+d('c3',C,2)+[(16.2,6.25)],[(10.5,712),(16.1,690)]),
'd':('s2b',387,475,[(16.1,.50)]+d('d1',D,1)+d('d2',D,2)+[(19.85,4.85)],[(16.1,716),(19.8,698)]),
'e':('s2c',475,566,[(19.75,.0)]+d('e1',E,1)+d('e2',E,1)+[(23.65,5.2)],[(19.8,690),(23.6,650)]),
'f':('s3a',566,744,[(23.5,.0)]+d('f1',F,3)+d('f2',F,1)+d('f3',F,2)+d('f4',F,3)+[(31.05,7.75)],[(23.6,705),(31,680)]),
'g':('s2x',744,837,[(30.95,.02),(34.9,3.02)],[(31,430),(34.9,418)]),
'h':('s4a',837,NF,[(34.85,.0)]+d('h1',H,3)+d('h2',H,2)+d('h3',H,3)+[(42.0,7.45),(45.4,7.93)],[(34.9,712),(41.9,690),(45.4,690)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
CUE=[(A,0,2),(A,2,5),(A,5,8),(A,8,12),(A,12,15),(B,0,3),(B,3,6),(B,6,9),(C,0,3),(C,3,8),(C,8,10),(C,10,13),(C,13,16),(D,0,3),(D,3,7),(D,7,9),(D,9,12),(E,0,2),(E,2,4),(E,4,6),(F,0,3),(F,3,7),(F,7,9),(F,9,13),(F,13,15),(F,15,17),(F,17,19),(F,19,21),(G,0,3),(G,3,6),(G,6,9),(H,0,2),(H,2,4),(H,4,6),(H,6,9),(H,9,11),(H,11,13),(H,13,15)]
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
    for u in SUB:
        if u[2][0][0].startswith('मंज़ूर'): u[2].insert(0,['सागर:',u[2][0][1]]); print('label ok')
    json.dump([dict(a=a,b=b,w=x) for a,b,x in SUB],open('words.json','w',encoding='utf-8'),ensure_ascii=False)
    f=lambda t:'00:00:%02d,%03d'%(int(t),round(t%1*1000)%1000)
    open('subs.srt','w',encoding='utf-8').write('\n'.join(f"{i}\n{f(a)} --> {f(b)}\n{' '.join(y[0] for y in x)}\n" for i,(a,b,x) in enumerate(SUB,1))); print('subtitles',len(SUB))
