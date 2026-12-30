# Timeline of KV-D004-M: voice pieces, shots, subtitles. One place for every time.
import json
FPS=24; NF=936; TOT=NF/FPS; END=852/FPS
A0,A,B,C,D,E,F,G='v0','v1','v1b','v2','v3','v4','v5','v6'
VO=[(A0,0,.46,.10),(A,0,1.25,1.05),(A,1.31,3.60,2.58),(B,3.85,5.62,4.85),(B,5.74,7.42,6.85),(C,0,1.25,8.80),(C,1.31,4.13,10.20),(C,4.32,6.42,13.22),
(D,0,.40,15.60),(D,.50,1.595,16.65),(D,1.595,2.155,17.98),(D,2.155,3.27,18.80),(E,0,1.25,20.35),(E,1.30,2.826,21.85),(E,2.826,6.02,23.72),(F,0,2.11,27.20),(G,0,1.33,29.90),(G,1.61,5.02,31.45)]
def at(f,v): return next(s+v-a for g,a,b,s in VO if g==f and a-1e-6<=v<b+1e-6)
try: W=json.load(open('dtw.json'))
except Exception: W={}
d=lambda k,f,step=2:[(at(f,x),y) for x,y in W[k][::step]]+[(at(f,W[k][-1][0]),W[k][-1][1])]
S={ # name:(source, first frame, last frame, [(reel time, clip time)], [(time, crop width)])
'a':('s1a',0,118,[(0,.09)]+d('s1a_A',A0,1)+[(.78,.98)]+d('s1a_B',A)+d('s1a_C',A)+[(5.05,6.68)],[(0,720),(4.9,684)]),
'b':('s1b',112,207,[(4.60,.12)]+d('s1b_A',B)+d('s1b_B',B)+[(8.72,5.02)],[(4.6,716),(8.7,676)]),
'c':('s2a',207,370,[(8.55,.0)]+d('s2a_A',C)+d('s2a_B',C)+d('s2a_C',C)+[(15.5,6.82)],[(8.6,720),(15.5,676)]),
'e':('s2b',370,482,[(15.35,.08)]+d('s2b_A',D,1)+d('s2b_B',D)+d('s2b_C',D,1)+d('s2b_D',D)+[(20.2,7.12)],[(15.4,700),(20.1,668)]),
'f':('s3a',482,650,[(20.0,.0)]+d('s3a_A',E)+d('s3a_B',E)+d('s3a_C',E)+[(27.2,7.4)],[(20.1,720),(27.1,668)]),
'g':('s3b',650,714,[(27.05,.0)]+d('s3b_A',F)+[(29.85,2.62)],[(27.1,716),(29.8,690)]),
'h':('s4a',714,752,[(29.70,3.52)]+d('s4a_A',G)+[(31.42,5.28)],[(29.7,720),(31.4,712)]),
'i':('s4a',752,NF,[(31.25,2.08)]+d('s4a_B',G)+[(34.80,6.46),(35.35,6.95),(38.9,7.40)],[(31.3,648),(35.3,626),(38.8,620)]),
}
SH=.25   # everything after the opening moves by this much
S={k:v if k=='a' else (v[0],v[1]+6,v[2]+6 if v[2]!=NF else NF,[(t+SH,c) for t,c in v[3]],[(t+SH,c) for t,c in v[4]]) for k,v in S.items()}
VO=[(g,a,b,s if g in(A0,A) else round(s+SH,3)) for g,a,b,s in VO]
AL={}
for p in range(4):
    try: AL.update(json.load(open(f'al{p}.json',encoding='utf-8')))
    except Exception: pass
TEMPO={A0:.82,A:1.,B:.90,C:1.05,D:.84,E:.86,F:.84,G:.86}; WAV={A0:'x0.wav',A:'x1.wav',B:'s01-l01-laxman.wav',C:'s02-l02-raju.wav',D:'s02-l03-laxman.wav',E:'s03-l04-laxman.wav',F:'s03-l05-raju.wav',G:'s04-l06-laxman.wav'}
CUE=[(A0,0,1),(A,0,4),(A,4,7),(A,7,11),(B,12,17),(B,17,21),(C,0,3),(C,3,7),(C,7,13),(C,13,16),(C,16,19),(D,0,1),(D,1,4),(D,4,8),(E,0,4),(E,4,9),(E,9,13),(E,13,17),(E,17,20),(F,0,4),(F,4,6),(G,0,3),(G,3,7),(G,7,10),(G,10,13),(G,13,16)]
FIX={'चीफ़':"'चीफ़",'टेस्टर':"टेस्टर'"}; SUB=[]
def near(f,v):   # a word start that falls in a removed silence moves to the next piece
    P=[(a,b,s) for g,a,b,s in VO if g==f]
    for a,b,s in P:
        if v<b-.03: return s+max(v-a,0)
    return P[-1][2]+v-P[-1][0]
if AL:
    for f,i,j in CUE:
        X=AL[WAV[f]]['w'][i:j]; x=[[FIX.get(q[0],q[0]),round(near(f,q[1]/TEMPO[f]),3)] for q in X]
        if f==D and i==1: x[1][0]="'मुफ़्त"; x[2][0]="टेस्ट'"
        SUB.append([round(max(x[0][1]-.04,.05),3),round(near(f,X[-1][1]/TEMPO[f])+(X[-1][2]-X[-1][1])/TEMPO[f]+.22,3),x])
    for u,v in zip(SUB,SUB[1:]): u[1]=round(min(u[1],v[0]-.02),3)
    for u in SUB:
        for c in [v[1]/FPS for v in S.values()]:
            if u[2][-1][1]+.25<c<u[1]: u[1]=round(c,3)   # no words left over on the next shot
        for q in u[2]: q[1]=round(min(q[1],u[1]-.15),3)
if __name__=='__main__':
    for (a,b,x),(a2,_,_) in zip(SUB,SUB[1:]+[(99,0,0)]): assert a<b<=a2 and all(a-.06<=y[1]<b for y in x) and b-a>.3,(a,b,x)
    for u in SUB: print(u[0],u[1],' '.join(f'{p}@{q}' for p,q in u[2]))
    json.dump([dict(a=a,b=b,w=x) for a,b,x in SUB],open('words.json','w',encoding='utf-8'),ensure_ascii=False)
    f=lambda t:'00:00:%02d,%03d'%(int(t),round(t%1*1000)%1000)
    open('subs.srt','w',encoding='utf-8').write('\n'.join(f"{i}\n{f(a)} --> {f(b)}\n{' '.join(y[0] for y in x)}\n" for i,(a,b,x) in enumerate(SUB,1))); print('subtitles',len(SUB))
