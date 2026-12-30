import subprocess,sys,numpy as np
from PIL import Image,ImageFilter
from tl import S as S0,END,NF
W,Hh=1080,1920; H=8; S={k:(v[1],v[2]) for k,v in S0.items()}; K=list(S); TR={638:(634,642)}
ss=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
class Rd:
    def __init__(s,k,n): s.p=subprocess.Popen(['ffmpeg','-v','error','-i','sh_'+k+'.mp4','-vf',f'trim=start_frame={n-S[k][0]+H},scale=in_color_matrix=bt709,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    def get(s): return np.frombuffer(s.p.stdout.read(W*Hh*3),np.uint8).reshape(Hh,W,3)
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32); keep=1-.95*np.exp(-(np.maximum(np.abs(xx-1005)-75,0)**2+np.maximum(np.abs(yy-1875)-35,0)**2)/(2*30**2)); keep=keep[...,None].astype(np.float32)
def blur(a,r): im=Image.fromarray(a.clip(0,255).astype(np.uint8)); return np.asarray(im.resize((W//4,Hh//4),Image.BOX).filter(ImageFilter.GaussianBlur(r/4)).resize((W,Hh),Image.BICUBIC),np.float32)
# bumps: can clang, twine catches, bucket yanked, lands on the crate
SH=[(0,.9,.030,3.6),(494,1.0,.022,3.4),(505,1.3,.026,3.0),(533,2.2,.060,3.4)]
def shake(a,n):
    ang=z=0.
    for f0,A,Z,dc in SH:
        t=(n-f0+.5)/24
        if 0<t<1.3: q=ss(t/.05) if f0 else 1.; ang+=A*np.sin(2*np.pi*3.1*t)*np.exp(-dc*t)*q; z+=Z*np.exp(-dc*t)*q
    if abs(ang)<.02 and z<.002: return a
    z+=1; P=140; im=Image.fromarray(np.pad(a,((P,P),(P,P),(0,0)),'reflect')); c,s=np.cos(np.radians(ang))/z,np.sin(np.radians(ang))/z; X,Y=W+P-4,Hh+P-4; ox,oy=W-4,Hh-4
    return np.asarray(im.transform((W,Hh),Image.AFFINE,(c,s,X-c*ox-s*oy,-s,c,Y+s*ox-c*oy),Image.BICUBIC))
def endbg(a,n):
    e=ss((n-END*24)/15)
    if e<=0: return a
    a=np.asarray(a,np.float32); b=blur(a,30); k=e*keep; a=a*(1-k)+b*k; d=.74*e*(.45+.55*keep); return a*(1-d)+np.array([12,44,30],np.float32)*d
def main(n0,n1):
    out=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','veryfast','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg{n0:04d}.mp4'],stdin=subprocess.PIPE); R={}
    for n in range(n0,n1):
        need={}
        for k,(a,b) in S.items():
            lo=TR[a][0] if a in TR else a; hi=TR[b][1] if b in TR else b
            if lo<=n<hi:
                if k not in R: R[k]=Rd(k,n)
                need[k]=R[k].get()
            elif k in R and n>=hi: R.pop(k).p.kill()
        f=None
        for c,(a,b) in TR.items():
            if a<=n<b and len(need)==2: i=[q for q in K if S[q][1]==c][0]; o=[q for q in K if S[q][0]==c][0]; m=float(ss((n-a+.5)/(b-a))); f=(need[i]*(1-m)+need[o]*m).astype(np.uint8)
        if f is None: f=next(iter(need.values()))
        f=endbg(shake(f,n),n); out.stdin.write((np.asarray(f,np.float32)+.5).clip(0,255).astype(np.uint8).tobytes())
    out.stdin.close(); assert out.wait()==0; print('joined',n0,n1)
if __name__=='__main__': main(int(sys.argv[1]),int(sys.argv[2]))
