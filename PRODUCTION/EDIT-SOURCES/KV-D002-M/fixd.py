# shot d: bulging eyes. Upper lid comes down a little; eye itself, colour and face stay as they are.
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from reg import *; import seeds
v=load('s2b.mp4'); V=v.copy(); K=sorted(seeds.D); P=PchipInterpolator(K,np.array([seeds.D[k] for k in K],float))
REF=72; ref=lum(v[REF]); E=[dict(c=(511.5,480.),lid=[(502.5,480.6),(505,478.6),(508,477.2),(511.5,476.7),(515,477.2),(518,478.6),(521,480.8)],A=2.1),dict(c=(555.,479.5),lid=[(545.5,480.6),(548,478),(551,476),(555,475.2),(559,476.2),(562,478.2),(564.5,480.6)],A=2.5)]
F0,F1=2,134; old=np.load('Td.npz'); rA=np.arctan2(P(REF)[3]-P(REF)[1],P(REF)[2]-P(REF)[0]); T=np.zeros((2,F1-F0,6)); C=np.zeros((2,F1-F0))
for e,q in enumerate(E):
    X,Y=np.meshgrid(np.arange(q['c'][0]-13,q['c'][0]+13.1,.5),np.arange(q['c'][1]-8,q['c'][1]+8.1,.5)); W=np.exp(-((X-q['c'][0])/11)**4-((Y-q['c'][1])/7.5)**4)
    for i,f in enumerate(range(F0,F1)):
        if i<old['T'].shape[1] and f<128: T[e,i]=old['T'][e,i]; C[e,i]=old['C'][e,i]; continue
        p=P(f); th=np.arctan2(p[3]-p[1],p[2]-p[0])-rA; c,s=np.cos(th),np.sin(th); img=lum(v[f]); best=None
        for dx in(-2.5,0,2.5):
            for dy in(-2,0,2):
                A,r,cc=fit(ref,img,X,Y,W,np.array([[c,-s,p[2*e]+dx+(q['c'][0]-P(REF)[2*e])],[s,c,p[2*e+1]+dy+(q['c'][1]-P(REF)[2*e+1])]]),it=14)
                if best is None or r>best[1]: best=(A,r)
        T[e,i]=best[0].ravel(); C[e,i]=best[1]
    q['cc']=cc
good=C>.80; w=np.clip((C-.72)/.14,0,1); print('fit under .8 (left)',[F0+i for i in np.where(~good[0])[0]],'(right)',[F0+i for i in np.where(~good[1])[0]])
idx=np.arange(F1-F0)
for e in(0,1):
    ww=np.clip(C[e]-.5,.0,1)**4+1e-4; k=lambda x:gaussian_filter1d(x*ww,.7,mode='nearest')/gaussian_filter1d(ww,.7,mode='nearest')
    for j in range(6): T[e,:,j]=k(T[e,:,j])
np.savez('Td2.npz',T=T,C=C)
fr=np.arange(F0,F1); S=np.interp(fr,[2,3,4,5,84,85,86,87,93,94,95,96,122,126,130,133],[0,.5,.9,1,1,.8,.5,0,0,.5,.85,1,1,.7,.4,0])
print('strength',dict(zip(fr[::6].tolist(),S[::6].round(2).tolist())))
yy,xx=np.mgrid[0:1280,0:720].astype(float)
for i,f in enumerate(fr):
    if S[i]<.02: continue
    src=v[f].astype(np.float32); out=src.copy()
    for e,q in enumerate(E):
        A=T[e,i].reshape(2,3); Mi=np.linalg.inv(A[:,:2]); x0,x1,y0,y1=int(A[0,2]-26),int(A[0,2]+27),int(A[1,2]-24),int(A[1,2]+20); gx,gy=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]; dx,dy=gx-A[0,2],gy-A[1,2]; u=Mi[0,0]*dx+Mi[0,1]*dy+q['cc'][0]; z=Mi[1,0]*dx+Mi[1,1]*dy+q['cc'][1]
        L=np.array(q['lid']); lid=PchipInterpolator(L[:,0],L[:,1],extrapolate=False)(np.clip(u,L[0,0],L[-1,0])); m=np.clip(1-((u-q['c'][0])/(L[-1,0]-L[0,0])*2)**2,0,1); m=m*m*(3-2*m)*.35+m*.65; a=q['A']*S[i]*m; nl=lid+a; h=np.clip((z-(nl-9.5))/9.5,0,1); h=h*h*(3-2*h); sh=a*h
        sx,sy=gx-A[0,1]*sh,gy-A[1,1]*sh; moved=np.stack([samp(src[...,k],sx,sy,3) for k in range(3)],-1); al=1/(1+np.exp((z-nl-.15)/.22)); al=np.where(a<.05,0,al)[...,None]
        shade=1-.22*np.clip(a/1.5,0,1)*np.exp(-np.clip(z-nl,0,None)/.9); o=moved*al+src[y0:y1,x0:x1]*shade[...,None]*(1-al); out[y0:y1,x0:x1]=np.where((a>.03)[...,None],o,out[y0:y1,x0:x1])
    V[f]=(out+.5).clip(0,255).astype(np.uint8)
save(V,'s2b_f.mp4'); ab('AD.jpg',v,V,[3,4,5,6,7,20,62,80,82,83,84,85,86,94,95,96,120,122,124,126,127,128,130,132],lambda f:((P(f)[0]+P(f)[2])/2,(P(f)[1]+P(f)[3])/2),44,22)
