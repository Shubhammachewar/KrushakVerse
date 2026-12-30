import numpy as np,subprocess
from scipy.ndimage import map_coordinates,gaussian_filter
from trk import load,lum
def samp(I,X,Y,o=1): return map_coordinates(I,[Y,X],order=o,mode='nearest')
def fit(ref,img,X,Y,W,A,it=40,lam=(4,4,4,4,.0,.0),A0=None):
    """affine A (2x3) taking points (X-cx,Y-cy) of ref into img; W weights. returns A, correlation"""
    cx,cy=np.average(X,weights=W),np.average(Y,weights=W); u,v=X-cx,Y-cy; A=A.copy(); A0=A.copy() if A0 is None else A0; w=W/W.sum(); T=samp(ref,X,Y); T=T-(w*T).sum(); ts=np.sqrt((w*T*T).sum()); T/=ts; ox,oy=max(int(A[0,2])-70,0),max(int(A[1,2])-70,0); img=img[oy:oy+141,ox:ox+141]; A[0,2]-=ox; A[1,2]-=oy; A0=A0.copy(); A0[0,2]-=ox; A0[1,2]-=oy; gy,gx=np.gradient(img); L=np.array(lam)*1e-2
    for _ in range(it):
        x=A[0,0]*u+A[0,1]*v+A[0,2]; y=A[1,0]*u+A[1,1]*v+A[1,2]; I=samp(img,x,y); m=(w*I).sum(); s=np.sqrt((w*(I-m)**2).sum())+1e-6; r=T-(I-m)/s; a=samp(gx,x,y)/s; b=samp(gy,x,y)/s
        J=np.stack([a*u,a*v,b*u,b*v,a,b],-1); J=J.reshape(-1,6); H=(J*w.ravel()[:,None]).T@J; g=J.T@(r*w).ravel(); p=np.array([A[0,0],A[0,1],A[1,0],A[1,1],A[0,2],A[1,2]]); p0=np.array([A0[0,0],A0[0,1],A0[1,0],A0[1,1],A0[0,2],A0[1,2]]); sc=np.array([100,100,100,100,1,1.]); d=np.linalg.solve(H+np.diag(L*sc*.02+1e-6),g+L*sc*.02*(p0-p)); d[4:]=np.clip(d[4:],-1.5,1.5); p=p+d; A=np.array([[p[0],p[1],p[4]],[p[2],p[3],p[5]]])
        if np.abs(d[4:]).max()<.004 and np.abs(d[:4]).max()<.0005: break
    x=A[0,0]*u+A[0,1]*v+A[0,2]; y=A[1,0]*u+A[1,1]*v+A[1,2]; I=samp(img,x,y); I=I-(w*I).sum(); A=A.copy(); A[0,2]+=ox; A[1,2]+=oy; return A,float((w*I*T).sum()/np.sqrt((w*I*I).sum())),(cx,cy)
def save(v,out): 
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-c:v','libx264rgb','-crf','0','-preset','ultrafast','-threads','3',out],stdin=subprocess.PIPE); p.stdin.write(v.tobytes()); p.stdin.close(); assert p.wait()==0
def ab(o,v,V,F,cxy,hw,hh,cols=4,s=290):
    from PIL import Image,ImageDraw
    t=s*hh//hw; R=(len(F)+cols-1)//cols; S=Image.new('RGB',(cols*(2*s+8),R*(t+4)))
    for j,f in enumerate(F):
        cx,cy=cxy(f)
        for q,a in enumerate((v,V)): S.paste(Image.fromarray(a[f]).resize((s,t),Image.LANCZOS,box=(cx-hw,cy-hh,cx+hw,cy+hh)),(j%cols*(2*s+8)+q*s,j//cols*(t+4)))
        ImageDraw.Draw(S).text((j%cols*(2*s+8)+3,j//cols*(t+4)+1),str(f),fill=(255,255,0))
    S.save(o,quality=93)
