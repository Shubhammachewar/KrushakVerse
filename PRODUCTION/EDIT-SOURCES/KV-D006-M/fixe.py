# fast head turns: Veo smeared the pupils pale for a few frames; put a soft dark iris back
import numpy as np
E={'s2a':(180,560,{8:[(255,148)],9:[(267,145)],10:[(275,138),(480,148)],11:[(314,134)],12:[(350,127)],13:[(392,121)],14:[(418,114)],15:[(430,104)]}),
's2c':(200,520,{74:[(368,240)],75:[(314,210),(470,238)],76:[(278,190),(452,235)],77:[(258,174),(430,218)]})}
def eyes(c,v):
    if c not in E: return
    x0,y0,D=E[c]; yy,xx=np.mgrid[0:1280,0:720].astype(np.float32)
    for n,L in D.items():
        for j,(x,y) in enumerate(L):
            x,y=x0+x/5,y0+y/5; r,g=(2.7,.78) if j==0 else (2.1,.6); s=np.s_[int(y)-8:int(y)+9,int(x)-8:int(x)+9]; d=np.hypot(xx[s]-x,yy[s]-y); m=(g*np.clip((r+.9-d)/1.8,0,1))[...,None]; v[n][s]=(v[n][s]*(1-m)+np.array([40,26,22])*m+.5).astype(np.uint8)
