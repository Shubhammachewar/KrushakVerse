import sys,json,numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from trk import load,lum,iris_map
import seeds
def track(clip,sd,f0,f1,r=4.3,rad=5,sm=.8):
    v=load(clip,f0,f1); K=sorted(sd); P=PchipInterpolator(K,np.array([sd[k] for k in K],float))(np.arange(f0,f0+len(v))); Q=P.copy(); C=np.zeros((len(v),2))
    for i,a in enumerate(v):
        x0,y0=int(P[i,::2].min())-26,int(P[i,1::2].min())-26; x1,y1=int(P[i,::2].max())+27,int(P[i,1::2].max())+27; M=iris_map(lum(a[y0:y1,x0:x1]),r); yy,xx=np.mgrid[y0:y1,x0:x1]
        for e in (0,1):
            px,py=P[i,2*e],P[i,2*e+1]; m=M-3.*np.hypot(xx-px,yy-py); m[np.hypot(xx-px,yy-py)>rad]=-1e9; j=np.unravel_index(int(m.argmax()),m.shape); C[i,e]=M[j]
            s=m[j[0]-2:j[0]+3,j[1]-2:j[1]+3]; w=np.clip(s-s.max()+15,0,None)**2; gy,gx=np.mgrid[-2:3,-2:3]
            if M[j]>12: Q[i,2*e]=x0+j[1]+(w*gx).sum()/w.sum(); Q[i,2*e+1]=y0+j[0]+(w*gy).sum()/w.sum()
    return v,P,gaussian_filter1d(Q,sm,axis=0,mode='nearest'),C
def sheet(v,Q,f0,st,out,cols=8,W=90,H=44):
    s=300; t=s*H//W; idx=range(0,len(v),st); R=(len(idx)+cols-1)//cols; S=Image.new('RGB',(cols*s,R*t)); k=s/W
    for j,i in enumerate(idx):
        q=Q[i]; x0,y0=(q[0]+q[2])/2+.5-W/2,(q[1]+q[3])/2+.5-H/2; im=Image.fromarray(v[i]).resize((s,t),Image.BICUBIC,box=(x0,y0,x0+W,y0+H)); d=ImageDraw.Draw(im); d.text((2,0),str(f0+i),fill=(255,255,0))
        for x,y in((q[0],q[1]),(q[2],q[3])): X,Y=(x+.5-x0)*k,(y+.5-y0)*k; d.line((X-4,Y,X+4,Y),fill=(0,255,0)); d.line((X,Y-4,X,Y+4),fill=(0,255,0))
        S.paste(im,(j%cols*s,j//cols*t))
    S.save(out,quality=93)
if __name__=='__main__':
    n=sys.argv[1]; clip,sd,a,b,st=dict(D=('s2b.mp4',seeds.D,4,142,4),F=('s3b.mp4',seeds.F,64,98,1))[n]
    v,P,Q,C=track(clip,sd,a,b); np.save('Q'+n+'.npy',Q); sheet(v,Q,a,st,'T'+n+'.jpg'); print(n,'moved from hand marks',np.abs(Q-P).max(0).round(1),'weak',[(a+i,C[i].round().astype(int).tolist()) for i in range(len(C)) if C[i].min()<=12])
