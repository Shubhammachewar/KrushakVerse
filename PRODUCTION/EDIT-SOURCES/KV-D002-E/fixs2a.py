# shot s2a: Raju's near eye turns murky grey-green in frames 53-60. Darken and warm the iris only; lids and everything else stay.
import numpy as np
from scipy.interpolate import PchipInterpolator
from reg import *
c={52:(490,545),54:(490,545.6),55:(490,546),56:(488.6,546.8),57:(487.8,547.4),58:(487,548.6),59:(485.6,549.6),60:(483.8,550.2)}
K=sorted(c); P=PchipInterpolator(K,np.array([c[k] for k in K],float)); st=PchipInterpolator([52,53,54,59,60,61],[0,.45,.9,.85,.4,0]); v=load('s2a.mp4',0,192); V=v.copy(); WY,WX=slice(530,570),slice(465,515); yy,xx=np.mgrid[530:570,465:515].astype(float)
for f in range(53,61):
    p=P(f); s=float(st(f)); a=v[f][WY,WX].astype(np.float32); th=np.radians(12); X,Y=xx-p[0],yy-p[1]; u,z=X*np.cos(th)+Y*np.sin(th),-X*np.sin(th)+Y*np.cos(th)
    d=np.sqrt((u/3.9)**2+(z/2.6)**2); m=s/(1+np.exp(np.minimum((d-1)/.20,50)))
    k=np.array([.70,.50,.42],np.float32); V[f][WY,WX]=(a*(1-m[...,None])+a*k*m[...,None]+.5).clip(0,255).astype(np.uint8)
print('changed outside the eye window:',int((np.delete(V[50:64],np.s_[530:570],1)!=np.delete(v[50:64],np.s_[530:570],1)).sum()))
save(V,'s2a_f.mp4'); ab('AS.jpg',v,V,list(range(51,63)),lambda f:(488,547),30,18)
