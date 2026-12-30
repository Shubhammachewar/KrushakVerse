import subprocess,numpy as np,sys,json
from PIL import Image,ImageDraw
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter,map_coordinates
def load(c,n0=0,n1=192): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',c,'-vf',f'trim=start_frame={n0}:end_frame={n1}','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,1280,720,3)
lum=lambda a:a.astype(np.float32)@np.array([.299,.587,.114],np.float32)
def iris_map(L,r=4.3):
    # dark disc with bright whites to its left and right
    R=11; y,x=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(x,y); disc=(d<=r).astype(np.float32); side=((np.abs(np.abs(x)-7)<=1.6)&(np.abs(y)<=2.2)).astype(np.float32); k=side/side.sum()-disc/disc.sum(); return fftconvolve(L,k[::-1,::-1],'same')
def eyes(L,box,gap=(34,62),tilt=26,near=None):
    x0,y0,x1,y1=box; W=L[y0:y1,x0:x1]; M=iris_map(W); M[:12]=M[-12:]=-99; M[:,:12]=M[:,-12:]=-99; P=[]; Q=M.copy()
    for _ in range(9):
        i=np.unravel_index(int(Q.argmax()),Q.shape); P.append((float(Q[i]),i[1],i[0])); Q[max(i[0]-5,0):i[0]+6,max(i[1]-5,0):i[1]+6]=-99
    best=None
    for i in range(9):
        for j in range(9):
            a,b=P[i],P[j]; dx,dy=b[1]-a[1],b[2]-a[2]
            if gap[0]<=dx<=gap[1] and abs(dy)<=tilt:
                s=min(a[0],b[0])+.5*max(a[0],b[0])-.25*abs(dy)
                if near is not None: s-=1.2*(np.hypot(a[1]+x0-near[0],a[2]+y0-near[1])+np.hypot(b[1]+x0-near[2],b[2]+y0-near[3]))/2
                if best is None or s>best[0]: best=(s,a,b)
    if best is None: return None
    out=[]
    for v,x,y in best[1:]:
        m=M[y-2:y+3,x-2:x+3]; w=np.clip(m-m.max()+12,0,None)**2; yy,xx=np.mgrid[-2:3,-2:3]; out+= [x+x0+float((w*xx).sum()/w.sum()),y+y0+float((w*yy).sum()/w.sum())]
    return out,min(best[1][0],best[2][0])
if __name__=='__main__':
    v=load('s2b.mp4',0,156); near=None; T=[]
    for i,a in enumerate(v):
        r=eyes(lum(a),(440,410,640,560),near=near)
        if r and r[1]>25: T.append([i]+r[0]+[r[1]]); near=r[0]
        else: T.append([i,None]); 
    json.dump(T,open('trk_d.json','w')); print('found',sum(t[1] is not None for t in T),'of',len(T),'weak',[t[0] for t in T if t[1] is None])
    F=[0,8,14,20,26,38,44,50,56,62,74,80,84,88,92,96,104,110,122,128,134,138,142,146]; S=Image.new('RGB',(12*200,2*110))
    for j,i in enumerate(F):
        t=T[i]; cx,cy=((t[1]+t[3])/2,(t[2]+t[4])/2) if t[1] else (540,480); x0,y0=int(cx-50),int(cy-27); im=Image.fromarray(v[i]).crop((x0,y0,x0+100,y0+55)).resize((200,110),Image.BICUBIC); d=ImageDraw.Draw(im); d.text((2,0),str(i),fill=(255,255,0))
        if t[1]:
            for x,y in((t[1],t[2]),(t[3],t[4])): X,Y=(x+.5-x0)*2,(y+.5-y0)*2; d.line((X-3,Y,X+3,Y),fill=(0,255,0)); d.line((X,Y-3,X,Y+3),fill=(0,255,0))
        S.paste(im,(j%12*200,j//12*110))
    S.save('T4.png')
