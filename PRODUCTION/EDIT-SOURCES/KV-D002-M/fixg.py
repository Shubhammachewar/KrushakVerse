# shot g: one eye stays shut. Put in the same eye from later in this clip, where it is open.
import numpy as np
from scipy.ndimage import gaussian_filter1d
from reg import *
v=load('s4a.mp4'); V=v.copy(); F0,F1=36,90; yy,xx=np.mgrid[380:480,440:560].astype(float); D=lambda f:int(round(np.interp(f,[36,88],[104,89]))); X,Y=np.meshgrid(np.arange(440,482,1.),np.arange(405,470,1.)); W=np.exp(-((X-461)/19)**6-((Y-440)/28)**6); W*=1-.6*np.exp(-((X-474)/7)**2-((Y-430)/9)**2); T=[];C=[]; ref=lum(v[90]); A=np.array([[1,0,0],[0,1,0]],float); cx,cy=np.average(X,weights=W),np.average(Y,weights=W); A[:,2]=cx,cy; R={}
for f in range(105,89,-1): R[f],_,_=fit(ref,lum(v[f]),X,Y,W,A,it=40)
B=A.copy()
for f in range(F1-1,F0-1,-1):
    g=lum(v[f]); best=None
    for dx,dy in((0,0),(-3,2),(-6,5),(-2,-2),(0,4)):
        q=B.copy(); q[0,2]+=dx; q[1,2]+=dy; a,r,_=fit(ref,g,X,Y,W,q,it=40,A0=B)
        if best is None or r>best[1]: best=(a,r)
    B=best[0]; T.append(B.ravel()); C.append(best[1])
T=np.array(T[::-1]); C=np.array(C[::-1]); print('fit',dict(zip(range(F0,F1,4),C[::4].round(2)))); print('nose moves',dict(zip(range(F0,F1,6),T[::6,[2,5]].round(1).tolist()))); T=gaussian_filter1d(T,.6,axis=0,mode='nearest')
for i,f in enumerate(range(F0,F1)):
    s=float(np.interp(f,[37.5,40.5,84,89],[0,1,1,0])); 
    if s<=0: continue
    d=D(f); a=T[i].reshape(2,3); r=R[d] if d in R else A; Mi=np.linalg.inv(a[:,:2]); dx,dy=xx-a[0,2],yy-a[1,2]; u=Mi[0,0]*dx+Mi[0,1]*dy; z=Mi[1,0]*dx+Mi[1,1]*dy; U,Z=u+cx,z+cy; q=((U-507)/27)**2; k=np.where(Z<432,((Z-432)/20)**2,((Z-432)/14.5)**2); m=1/(1+np.exp(np.minimum((np.sqrt(q+k)-.86)/.055,50))); sl=(slice(380,480),slice(440,560)); sx=r[0,0]*u+r[0,1]*z+r[0,2]; sy=r[1,0]*u+r[1,1]*z+r[1,2]
    src=v[d].astype(np.float32); don=np.stack([samp(src[...,c],sx,sy,3) for c in range(3)],-1); tgt=v[f][sl].astype(np.float32); ring=(m>.06)&(m<.6); g=np.clip(np.median(tgt[ring],0)/np.median(don[ring],0),.9,1.1); mm=(m*s)[...,None]; V[f][sl]=(tgt*(1-mm)+don*g*mm+.5).clip(0,255).astype(np.uint8)
# the wink right at the start
B=A.copy(); t0=[]; c0=[]
for f in range(0,12):
    g=lum(v[f]); best=None
    for dx,dy in((0,0),(-6,2),(-12,4),(-16,0),(-10,8),(-4,8)) if f==0 else ((0,0),(-2,2),(-4,5),(2,2)):
        q=B.copy(); q[0,2]+=dx; q[1,2]+=dy; a,r,_=fit(ref,g,X,Y,W,q,it=40,A0=B)
        if best is None or r>best[1]: best=(a,r)
    B=best[0]; t0.append(B.ravel()); c0.append(best[1])
print('start fit',np.round(c0,2))
def put(f,a,d,s):
    r=R[d]; Mi=np.linalg.inv(a[:,:2]); dx,dy=xx-a[0,2],yy-a[1,2]; u=Mi[0,0]*dx+Mi[0,1]*dy; z=Mi[1,0]*dx+Mi[1,1]*dy; U,Z=u+cx,z+cy; q=((U-507)/27)**2; k=np.where(Z<432,((Z-432)/20)**2,((Z-432)/14.5)**2); m=1/(1+np.exp(np.minimum((np.sqrt(q+k)-.86)/.055,50))); sl=(slice(380,480),slice(440,560)); sx=r[0,0]*u+r[0,1]*z+r[0,2]; sy=r[1,0]*u+r[1,1]*z+r[1,2]
    don=np.stack([samp(v[d].astype(np.float32)[...,c],sx,sy,3) for c in range(3)],-1); tgt=v[f][sl].astype(np.float32); ring=(m>.06)&(m<.6); g=np.clip(np.median(tgt[ring],0)/np.median(don[ring],0),.85,1.15); mm=(m*s)[...,None]; V[f][sl]=(tgt*(1-mm)+don*g*mm+.5).clip(0,255).astype(np.uint8)
for f in range(0,10): put(f,t0[f].reshape(2,3),104-f,float(np.interp(f,[0,6,9.5],[1,1,0])))
# this eye's iris is washed-out pink through the shot: give it the same dark brown as the other eye
TT={f:t0[f].reshape(2,3) for f in range(0,9)}; TT.update({f:T[f-F0].reshape(2,3) for f in range(39,F1)}); B=A.copy()
for f in range(F1,150): B,rr,_=fit(ref,lum(v[f]),X,Y,W,B,it=40,A0=B); TT[f]=B
print('late fit',round(rr,2))
for f,a in TT.items():
    s=float(np.interp(f,[0,5,8,39,41,130,144],[.75,.75,0,0,.75,.75,0])); Mi=np.linalg.inv(a[:,:2]); dx,dy=xx-a[0,2],yy-a[1,2]; U=Mi[0,0]*dx+Mi[0,1]*dy+cx-511.2; Z=Mi[1,0]*dx+Mi[1,1]*dy+cy-435.7; m=s/(1+np.exp(np.minimum((np.sqrt((U/4.6)**2+(Z/2.1)**2)-1)/.16,50))); hi=.5*np.exp(-((U+1.3)**2+(Z+.5)**2)/(2*.6**2)); sl=(slice(380,480),slice(440,560)); o=V[f][sl].astype(np.float32); t=np.minimum(o,np.array([52,29,20],np.float32)+o*.12)*(1-hi[...,None])+np.array([170,150,135],np.float32)*hi[...,None]; V[f][sl]=(o*(1-m[...,None])+t*m[...,None]+.5).clip(0,255).astype(np.uint8)
# open this eye a little more, to match the other one
for f,a in TT.items():
    s=float(np.interp(f,[0,5,8.5,39,41,132,147],[1,1,0,0,1,1,0])); Mi=np.linalg.inv(a[:,:2]); dx,dy=xx-a[0,2],yy-a[1,2]; U=Mi[0,0]*dx+Mi[0,1]*dy+cx; Z=Mi[1,0]*dx+Mi[1,1]*dy+cy
    zc=436.1+.012*(U-510)**2-.0*U; e=np.clip(1-((U-510)/17.5)**2,0,1)**.8; dl=Z-zc; sh=-.40*s*e*dl*np.exp(-(dl/4.2)**2); sl=(slice(380,480),slice(440,560)); o=V[f].astype(np.float32); V[f][sl]=(np.stack([samp(o[...,c],xx+a[0,1]*sh,yy+a[1,1]*sh,3) for c in range(3)],-1)+.5).clip(0,255).astype(np.uint8)
save(V,'s4a_f.mp4'); ab('AG.jpg',v,V,[0,2,4,5,6,7,8,9,10,38,39,40,41,44,56,68,80,90,100,115,125,135,140,145],lambda f:(488,432),50,36)
