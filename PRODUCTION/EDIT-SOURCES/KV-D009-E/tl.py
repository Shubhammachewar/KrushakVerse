# Timeline of KV-D009-E: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=900; TOT=NF/FPS; END=810/24
A,B,C,D,E,F='s01-l01-ganesh','s02-l02-sagar','s03-l03-sagar','s03-l04-ganesh','s04-l05-sagar','s04-l06-ganesh'
P=[(A,.95,0,1.895,.12),(A,.90,1.905,2.895,2.45),(A,.90,2.905,4.07,3.85),(B,1.10,0,1.98,5.6),(B,1.10,2.04,2.6,7.65),(B,1.10,2.66,4.54,8.65),(B,1.10,4.64,6.44,10.87),
(C,1.10,0,.66,12.75),(C,1.12,.67,4.34,13.48),(C,1.12,4.42,6.15,16.95),(D,1.0,0,2.02,18.65),(D,1.0,2.25,3.48,20.8),(E,1.10,0,4.54,22.45),(E,1.10,4.56,7.1,26.75),(F,.88,0,1.455,29.35),(F,.88,1.46,2.095,31.2),(F,.88,2.105,3.21,32.1)]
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
'a':('s1a',0,132,[(0,.0)]+d('a1',A)+d('a2',A)+d('a3',A)+[(5.6,6.1)],[(0,712),(5.5,665)]),
'b':('s2a',132,304,[(5.45,.0)]+d('b1',B)+d('b2',B,1)+d('b3',B)+d('b4',B)+[(12.72,7.6)],[(5.5,716),(12.67,650)]),
'c':('s3a',304,533,[(12.6,.0)]+d('c1',C,1)+d('c2',C)+d('c3',C)+d('d1',D)+d('d2',D)+[(22.25,7.95)],[(12.67,716),(22.2,665)]),
'd':('s4a',533,702,[(22.15,.1)]+d('e1',E)+d('e2',E)+[(29.3,7.3)],[(22.2,716),(29.25,665)]),
'e':('s4b',702,NF,[(29.2,.2)]+d('f1',F)+d('f2',F,1)+d('f3',F)+[(33.7,5.1),(37.5,7.95)],[(29.25,716),(33.7,680),(37.5,680)]),
}
AL={}
for p in range(3):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
for f,i,t in ((A,7,1.92),(A,10,2.93),(A,11,3.0),(B,6,2.06),(B,7,2.71),(B,13,4.67),(C,1,.7),(C,11,4.48),(D,9,2.32),(E,11,4.63),(F,5,1.48),(F,7,2.12)): AL[f+'.wav']['w'][i][1]=t
CUE=[(A,0,4),(A,4,7),(A,7,10),(A,10,13),(A,13,16),(B,0,3),(B,3,6),(B,6,7),(B,7,13),(B,13,18),(C,0,1),(C,1,6),(C,6,11),(C,11,16),(D,0,4),(D,4,9),(D,9,13),(E,0,4),(E,4,6),(E,6,11),(E,11,13),(E,13,17),(F,0,5),(F,5,7),(F,7,10)]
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
