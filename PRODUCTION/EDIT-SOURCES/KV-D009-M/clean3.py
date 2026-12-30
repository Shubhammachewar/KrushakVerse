import numpy as np,sys,warnings; warnings.simplefilter('ignore')
from PIL import Image,ImageDraw
from scipy.ndimage import affine_transform,label,binary_dilation as dil,binary_closing,binary_fill_holes,gaussian_filter,distance_transform_edt as edt
from concurrent.futures import ProcessPoolExecutor
V=np.load('V.npy',mmap_mode='r'); T=np.load('T.npy'); H,Wd=V.shape[1:3]; X0,Y0=90,480
MAN=dict()   # frame -> (cx,cy,half length,half width,angle) in crop coordinates, for blurred frames
try: exec(open('man.py').read())
except FileNotFoundError: pass
yy,xx=np.mgrid[0:H,0:Wd]
def bad(a): r,g,b=a[...,0],a[...,1],a[...,2]; return (r>g+14)|(b>g+6)
def warp(n,ref):
    M=np.linalg.inv(T[n])@T[ref]; m=np.array([[M[1,1],M[1,0],M[1,2]],[M[0,1],M[0,0],M[0,2]]]); return np.stack([affine_transform(np.array(V[n,...,c]),m[:,:2],m[:,2],order=3,mode='nearest') for c in range(3)],-1)
def purple(i):
    a=np.array(V[i]); r,g,b=a[...,0],a[...,1],a[...,2]; m=(b>g+7)&(r>g+2)&(r<175)&(xx<300)&(yy>90)
    lb,k=label(dil(m,iterations=1)); best=None
    for q in range(1,k+1):
        z=(lb==q)&m; s=z.sum(); dark=a[z].mean() if s else 255
        if s>150 and dark<120 and (best is None or s>best[0]): best=(s,z)
    return best
def ell(i,D=None):
    cx,cy,l,w,an=(D or MAN)[i]; an=np.deg2rad(an); u=(xx-cx)*np.cos(an)+(yy-cy)*np.sin(an); v=-(xx-cx)*np.sin(an)+(yy-cy)*np.cos(an); return (u/l)**2+(v/w)**2<1
def harm(val,known,hole,it=1500):   # smooth fill of hole from known pixels only
    ys,xs=np.where(hole); s=np.s_[max(ys.min()-3,0):ys.max()+4,max(xs.min()-3,0):xs.max()+4]; f=val[s].astype(np.float32).copy(); k=known[s]; h=hole[s]; w=(k|h).astype(np.float32); w3=w[...,None]
    f[h]=val[s][k].mean(0) if k.any() else 0
    for _ in range(it):
        g=f*w3; n=np.roll(g,1,0)+np.roll(g,-1,0)+np.roll(g,1,1)+np.roll(g,-1,1); c=sum(np.roll(w,*q) for q in((1,0),(-1,0),(1,1),(-1,1)))[...,None]; f[h]=(n/np.maximum(c,1))[h]
    out=val.astype(np.float32).copy(); out[s]=f; return out
def plate(i):
    out=[];c=[]
    order=[j for j in sorted(range(18,176),key=lambda j:abs(j-i)) if abs(j-i)>2][::2][:46]
    for j in order: w=warp(j,i); g=~dil(bad(w)|(purple_mask(j,i)),iterations=3); out.append(w); c.append(g)
    W=np.stack(out);G=np.stack(c); rk=np.cumsum(G,0); G&=rk<=9     # nearest nine clear views
    P=np.nanmedian(np.where(G[...,None],W,np.nan),0); miss=np.isnan(P[...,0]); P[miss]=np.median(W,0)[miss]; return P,miss
def purple_mask(j,i): return np.zeros((H,Wd),bool)
def small(a,i):   # little dark brinjals on the plants -> dark leaf colour
    M=np.linalg.inv(T[i])@T[80]; m=np.zeros((H,Wd),np.float32)
    for x,y,l,w,an in SMALL:
        cx,cy,_=M@[x,y,1]; an=np.deg2rad(an); u=(xx-cx)*np.cos(an)+(yy-cy)*np.sin(an); v=-(xx-cx)*np.sin(an)+(yy-cy)*np.cos(an); m=np.maximum(m,((u/l)**2+(v/w)**2<1).astype(np.float32))
    r,g,b=a[...,0],a[...,1],a[...,2]; c=(g<=np.maximum(r,b)+14)&(a.mean(-1)<150)&~(r>g+22); m*=dil(c,iterations=3)&~dil(binary_closing(r>g+30,iterations=2)&(edt(r>g+30)>3),iterations=6); m=gaussian_filter(m,1.3)[...,None]
    M2=np.linalg.inv(T[79])@T[i]; k=np.array([[M2[1,1],M2[1,0],M2[1,2]+OFF[1]],[M2[0,1],M2[0,0],M2[0,2]+OFF[0]]]); t=np.stack([affine_transform(np.array(V[79,...,c]),k[:,:2],k[:,2],order=3,mode='nearest') for c in range(3)],-1)*.8
    return a*(1-m)+t*m
OFF=(82,92)
from edge import pts,TW
SMALL=[(110,248,17,11,75),(96,268,14,11,60)]
def one(i):
    a=np.array(V[i]); n=i+1; p=purple(i) if 38<=n<=137 else None
    if n not in RNG: return small(a,i),None
    core=ell(n) if n in MAN else (p[1] if p else None)
    if core is None: return small(a,i),None
    P,miss=plate(i); hole=binary_fill_holes(binary_closing(core,iterations=3)); d=np.abs(a-P).max(-1); r,g,b=a[...,0],a[...,1],a[...,2]
    if n not in MAN:
        green=(g>r+3)&(g>b)&(d>16)&(edt(~hole)<23); lb,k=label(green|hole); ids=np.unique(lb[hole]); hole|=np.isin(lb,ids[ids>0])
        hole=dil(hole,iterations=7)
    if n in ADD: hole=hole|ell(n,ADD)
    if 46<=n<=133: hole=dil(hole,iterations=2)
    hole=binary_fill_holes(hole)
    known=~hole; near=dil(hole,iterations=3); purp=(b>g+3)&(a.mean(-1)<125)
    ep=pts(n); near=dil(hole,iterations=3); sk=(r>g+16)&(d>14)&known&~purp&(b<=g+(1 if not 107<=n<=118 else -7))
    if 109<=n<=116: sk&=(r>1.62*g)
    if ep is not None:
        ex=np.interp(yy[:,0],ep[:,1],ep[:,0])[:,None]; up=n>=119; low=yy>=ep[0,1]-(np.clip(.6*(xx-ep[0,0]),0,9)+3 if up else 0)-({119:8,120:6}.get(n,0)); sk2=sk&(xx>ex+1.5)&(yy>ep[0,1]-(14 if up else 4))
    tw=(a.mean(-1)>125)&(np.abs(r-g)<16)&(xx>262)&known; C=[P]; I=[]
    for z in (sk if ep is None else sk2,tw): I.append(harm(z[...,None].astype(np.float32),known,hole)[...,0]); C.append(harm(a,z,hole) if (z&near).any() else P)
    I=np.stack([1-I[0]-I[1]]+I); w=np.clip(I,0,1)**5; w/=w.sum(0)
    if ep is not None:
        I0=np.clip(harm(sk[...,None].astype(np.float32),known,hole)[...,0],0,1); a0=I0**5/(I0**5+(1-I0)**5); q=np.where(low,1/(1+np.exp(-(xx-ex)/.7)),a0); w=np.stack([1-q,q,0*q]); C[1]=np.where(low[...,None]|(xx>ex)[...,None],C[1],harm(a,sk,hole))
    if n in TW: t=1/(1+np.exp(-(xx-np.interp(yy,(140,170),TW[n]))/.8)); w=np.stack([w[0]*(1-t),(w[1]+w[2])*(1-t),t])
    w=gaussian_filter(w,(0,.6,.6)); F=sum(q[...,None]*c for q,c in zip(w,C))
    s=gaussian_filter(hole.astype(np.float32),1.1)[...,None]; s=np.maximum(s,0); out=a*(1-s)+F*s
    return small(out,i),hole
RNG=range(35,138)
def job(n):
    o,h=one(n-1); im=Image.open(f'f/{n:03d}.png').convert('RGB'); A=np.asarray(im).copy(); A[Y0:Y0+H,X0:X0+Wd]=(o+.5).clip(0,255).astype(np.uint8); Image.fromarray(A).save(f'g/{n:03d}.png',compress_level=1); return n,None if h is None else int(h.sum())
if __name__=='__main__':
    import os; os.makedirs('g',exist_ok=True)
    with ProcessPoolExecutor(10) as ex: R=dict(ex.map(job,range(35,138),chunksize=2))
    print('no mask',[n for n in RNG if R[n] is None]); print('area',[R[n] for n in RNG])
    L=list(range(38,98,5))+list(range(98,139)); S=Image.new('RGB',(14*180,-(-len(L)*2//28)*2*210))
    for q,n in enumerate(L):
        for z,dd in enumerate('fg'): im=Image.open(f'{dd}/{n:03d}.png').crop((190,580,370,790)).resize((180,210),3); ImageDraw.Draw(im).text((3,3),str(n),fill=(255,255,0)); S.paste(im,(q%14*180,(q//14*2+z)*210))
    S.save('c.jpg',quality=93)
