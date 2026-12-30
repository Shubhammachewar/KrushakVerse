# Timeline of KV-D004-E: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=948; TOT=NF/FPS; END=864/24
F1,F2,F3,F4,F5='s01-l01-laxman','s02-l02-laxman','s03-l03-laxman','s04-l04-laxman','s04-l04b-laxman'
SPL=json.load(open('spl.json'))   # quietest points for the splices
# (file, speed, from, to, reel start); from/to are in the recorded voice
P=[(F1,.95,0,SPL['a'],.05),(F1,.88,SPL['a'],4.40,2.74),(F1,.92,4.56,5.18,5.36),(F1,.92,5.36,SPL['n'],6.14),(F1,.95,SPL['n'],7.14,7.02),(F1,.95,7.28,9.10,8.28),
(F2,1.03,0,2.24,10.45),(F2,1.03,2.42,3.52,12.72),(F2,1.03,3.68,4.10,14.00),(F2,1.03,4.24,5.60,14.60),(F2,1.03,5.62,7.02,15.96),(F2,1.03,7.10,8.24,17.36),(F2,1.,8.36,8.80,18.72),(F2,1.,8.92,11.50,19.22),
(F3,1.05,0,.71,22.05),(F3,1.10,.72,3.46,22.98),(F3,1.10,3.62,4.94,25.68),(F3,1.10,5.12,8.32,27.04),(F4,.84,0,SPL['d'],30.22),(F5,.80,0,.80,34.60)]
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
'a':('s1a',0,124,[(0,.14)]+d('a1',F1)+d('a2',F1)+[(5.3,5.40)],[(0,690),(5.1,612)]),
'b':('s4a',124,168,[(5.1,4.20)]+d('b1',F1,1)+d('b2',F1,1)+[(7.1,6.50)],[(5.2,612),(7,600)]),
'c':('s2b',168,247,[(6.9,.05),(10.5,3.65)],[(7,720),(10.3,716)]),
'd':('s2a',247,445,[(10.2,.0)]+d('d1',F2)+d('d2',F2)+d('d3',F2,1)+d('d4',F2)+d('d5',F2)+d('d6',F2)+[(18.7,7.93)],[(10.3,720),(18.5,664)]),
'e':('s2b',445,549,[(18.4,3.40),(22.94,7.94)],[(18.5,716),(22.9,720)]),
'f':('s3a',549,722,[(22.8,.80)]+d('f1',F3)+d('f2',F3)+d('f3',F3)+[(30.2,7.50)],[(22.9,720),(30,672)]),
'g':('s4a',722,NF,[(30.0,.02)]+d('g1',F4)+d('g2',F5,1)+[(35.75,6.70),(36.5,7.0),(39.5,7.45)],[(30.1,720),(35.9,694),(39.4,688)]),
}
AL={}
for p in range(4):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
CUE=[(F1,0,4),(F1,4,7),(F1,7,11),(F1,11,16),(F1,16,17),(F1,17,20),(F1,20,26),(F1,26,29),(F1,29,32),(F2,0,4),(F2,4,9),(F2,9,13),(F2,13,14),(F2,14,18),(F2,18,23),(F2,23,27),(F2,27,31),(F2,31,34),(F2,34,36),(F3,0,2),(F3,2,6),(F3,6,10),(F3,10,15),(F3,15,18),(F3,18,21),(F3,21,25),(F4,0,2),(F4,2,6),(F4,6,10),(F4,10,15),(F5,0,3)]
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
