# shot f: irises turned pale during the head shake. Give them back their dark brown.
import numpy as np
from scipy.interpolate import PchipInterpolator
from reg import *
c={67:(455.5,609.3,483,607.5),68:(452,612.5,477.8,608.6),70:(447,618,471,610),72:(444,622.6,469.6,611.6),74:(441.5,623.9,467.5,612.6),76:(440.6,622.4,467.6,613),78:(444.3,618.5,472,613.2),80:(449.6,612.3,476.6,613),82:(455.6,608.8,482.8,612.4),84:(459.2,607.4,486.8,612.4),86:(459.8,606.6,487.6,612.4),90:(459.8,606.6,488,612.6),96:(460.6,606.6,488.6,612.6)}
K=sorted(c); P=PchipInterpolator(K,np.array([c[k] for k in K],float)); st=PchipInterpolator([66,67,69,80,84,92],[0,.45,.95,.95,.7,0]); v=load('s3b.mp4'); V=v.copy(); WY,WX=slice(560,660),slice(400,530); yy,xx=np.mgrid[560:660,400:530].astype(float)
for f in range(67,92):
    p=P(f); th=np.arctan2(p[3]-p[1],p[2]-p[0]); a=v[f][WY,WX].astype(np.float32); s=float(st(f))
    for e in(0,1):
        X,Y=xx-p[2*e],yy-p[2*e+1]; u,z=X*np.cos(th)+Y*np.sin(th),-X*np.sin(th)+Y*np.cos(th); d=np.sqrt((u/2.9)**2+(z/2.6)**2); m=s/(1+np.exp(np.minimum((d-1)/.13,50))); w=np.exp(-((u/9)**4+(z/4)**4)); L=lum(a); tone=np.array([58,31,19],np.float32)+np.clip(L-70,0,120)[...,None]*np.array([.08,.045,.03],np.float32); hi=.6*np.exp(-((u+.9)**2+(z+.9)**2)/(2*.55**2)); tone=tone*(1-hi[...,None])+np.array([200,182,165],np.float32)*hi[...,None]
        pale=np.clip((L-120)/80,0,1)*w*s*.22*(1-m); a=a*(1-pale[...,None]); tone=np.minimum(tone,np.maximum(a,tone*0+38)+60*hi[...,None]); a=a*(1-m[...,None])+tone*m[...,None]
    V[f][WY,WX]=(a+.5).clip(0,255).astype(np.uint8)
save(V,'s3b_f.mp4'); ab('AF.jpg',v,V,list(range(66,90)),lambda f:((P(max(f,67))[0]+P(max(f,67))[2])/2,(P(max(f,67))[1]+P(max(f,67))[3])/2),36,20)
