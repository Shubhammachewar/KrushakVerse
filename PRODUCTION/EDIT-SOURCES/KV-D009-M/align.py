import numpy as np
from PIL import Image
from skimage.registration import phase_cross_correlation as pc
from concurrent.futures import ProcessPoolExecutor
V=np.load('V.npy',mmap_mode='r'); G=None
C=[(x,y) for x in range(35,340,38) for y in range(150,350,33)]; R=28
def bad(a): r,g,b=a[...,0],a[...,1],a[...,2]; return (r>g+14)|(b>g+6)
def pair(i):   # affine taking frame i+1 coordinates to frame i coordinates
    a,b=np.array(V[i]),np.array(V[i+1]); ga,gb=a@[.3,.59,.11],b@[.3,.59,.11]; ba,bb=bad(a),bad(b); w=np.outer(np.hanning(2*R),np.hanning(2*R)); X=[];Y=[]
    for x,y in C:
        s=np.s_[y-R:y+R,x-R:x+R]
        if ba[s].mean()>.12 or bb[s].mean()>.12: continue
        p,q=ga[s],gb[s]; d=pc((p-p.mean())*w,(q-q.mean())*w,upsample_factor=20)[0]
        if np.abs(d).max()<6: X.append((x,y,1)); Y.append((x+d[1],y+d[0]))
    X=np.array(X,float);Y=np.array(Y); k=np.ones(len(X),bool)
    for _ in range(4):
        A=np.linalg.lstsq(X[k],Y[k],rcond=None)[0]; e=np.hypot(*(X@A-Y).T); k=e<max(.25,np.median(e)*2)
    return np.vstack([A.T,[0,0,1]]),len(X),int(k.sum()),float(np.median(e))
if __name__=='__main__':
    with ProcessPoolExecutor(8) as ex: L=list(ex.map(pair,range(191)))
    print('min patches',min(l[2] for l in L),'median err max',max(l[3] for l in L))
    T=[np.eye(3)]
    for l in L: T.append(T[-1]@l[0])      # frame n -> frame 0
    T=np.stack(T); np.save('T.npy',T)
    for n in (0,40,80,120,160): print(n,(T[n]@[130,250,1]-[130,250,1]).round(1))
    from scipy.ndimage import affine_transform
    def warp(n,ref):  # show frame n in frame ref coordinates
        M=np.linalg.inv(T[n])@T[ref]; m=np.array([[M[1,1],M[1,0],M[1,2]],[M[0,1],M[0,0],M[0,2]]]); return np.stack([affine_transform(np.array(V[n,...,c]),m[:,:2],m[:,2],order=1,mode='nearest') for c in range(3)],-1)
    ref=80; S=list(range(20,38))+list(range(40,170,2)); W=np.stack([warp(n,ref) for n in S]); B=np.stack([bad(w) for w in W])
    import warnings; warnings.simplefilter('ignore'); P=np.nanmedian(np.where(B[...,None],np.nan,W),0); P=np.where(((~B).sum(0)<5)[...,None],np.median(W,0),P)
    Image.fromarray(np.hstack([P[:,:330],np.array(V[ref])[:,:330]]).clip(0,255).astype(np.uint8)).resize((1980,1140),3).save('p.jpg',quality=93)
