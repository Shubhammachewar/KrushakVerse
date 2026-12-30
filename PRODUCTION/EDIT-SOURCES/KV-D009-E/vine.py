import numpy as np,shutil
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
from concurrent.futures import ProcessPoolExecutor
J=50; L=lambda i:np.asarray(Image.open(f'k/{i:03d}.png').convert('RGB'),np.float32)
yy,xx=np.mgrid[0:480,0:720].astype(np.float32); X=(xx-360)/360; Y=(yy-240)/360
bot=np.interp(xx[0],[0,560,640,720],[318,318,372,372]); A=np.clip((bot[None]-yy)/34,0,1)[...,None]
M=np.zeros((480,720),bool); M[70:320,8:230]=1; M[250:420,332:378]=1; M[330:470,650:712]=1
B=[np.ones_like(X),X,Y]; g=lambda a:gaussian_filter(a[:480].mean(2),1.2)
def one(n):
    a=L(n); b=L(2*J-n); ga,gb=g(a),g(b); p=np.zeros(6); gy,gx=np.gradient(gb)
    for it in range(40):
        u=sum(p[i]*B[i] for i in range(3)); v=sum(p[i+3]*B[i] for i in range(3)); w=lambda q:map_coordinates(q,[yy+v,xx+u],order=1,mode='nearest')
        G=np.stack([w(gx)[M]*B[i][M] for i in range(3)]+[w(gy)[M]*B[i][M] for i in range(3)],1); r=(ga-w(gb))[M]; r-=r.mean(); k=1/(1+(r/12)**2); dp=np.linalg.lstsq((G*k[:,None]).T@G+np.eye(6)*1e-3,(G*k[:,None]).T@r,rcond=None)[0]; p+=dp
        if np.abs(dp).max()<.004: break
    u=sum(p[i]*B[i] for i in range(3)); v=sum(p[i+3]*B[i] for i in range(3))
    W=np.stack([map_coordinates(b[:480,:,c],[yy+v,xx+u],order=3,mode='nearest') for c in range(3)],2)
    o=a.copy(); o[:480]=a[:480]*(1-A)+W*A; Image.fromarray((o+.5).clip(0,255).astype(np.uint8)).save(f'k2/{n:03d}.png',compress_level=1)
    return n,round(float(np.abs(g(W)-ga)[M].mean()),2),round(float(np.abs(gb-ga)[M].mean()),2),np.round(p,1).tolist()
if __name__=='__main__':
    shutil.copytree('k','k2',dirs_exist_ok=True)
    with ProcessPoolExecutor(8) as e: R=list(e.map(one,range(1,J)))
    print('worst',max(R,key=lambda r:r[1])); [print(r) for r in R[::12]]
