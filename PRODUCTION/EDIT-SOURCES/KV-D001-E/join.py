# Join the shots: soft blends, squint view, slip shake, dark end background. python join.py from to
import subprocess,sys,numpy as np
from PIL import Image,ImageFilter
W,Hh=1080,1920; H=12
S=dict(a1=(0,68),a2=(68,133),b1=(133,162),b2=(162,247),c1=(247,290),c2=(290,341),d=(341,540),e1=(540,573),f1=(573,587),p=(587,616),g=(616,676),h1=(676,714),h2a=(714,767),h2b=(767,799),i=(799,868),j=(868,1056)); K=list(S)
TR={341:(336,347),799:(795,803)}; END=40.72*24
ss=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
class Rd:
    def __init__(s,k,n): s.p=subprocess.Popen(['ffmpeg','-v','error','-i','sh_'+k+'.mp4','-vf',f'trim=start_frame={n-S[k][0]+H},scale=in_color_matrix=bt709,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    def get(s): return np.frombuffer(s.p.stdout.read(W*Hh*3),np.uint8).reshape(Hh,W,3)
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32); keep=1-.95*np.exp(-(np.maximum(np.abs(xx-1005)-75,0)**2+np.maximum(np.abs(yy-1875)-35,0)**2)/(2*30**2)); keep=keep[...,None].astype(np.float32)
def blur(a,r): im=Image.fromarray(a.clip(0,255).astype(np.uint8)); return np.asarray(im.resize((W//4,Hh//4),Image.BOX).filter(ImageFilter.GaussianBlur(r/4)).resize((W,Hh),Image.BICUBIC),np.float32)
def squint(a,n): # Raju narrows his eyes and the leaf comes into focus
    u=(n-587)/29; a=a.astype(np.float32); r=float(26*(1-ss((u-.12)/.36))); b=a*(1-keep)+blur(a,r)*keep if r>.6 else a
    if r<=.6: b=a
    elif r<8: m=float(ss(r/8)); b=a*(1-m)+b*m
    lid=ss(u/.20)*(1-.12*ss((u-.45)/.2)); half=(1.15-.60*lid)*Hh*.5; cy=Hh*.50; prof=1-.34*((xx-W/2)/(W/2))**2; d=np.abs(yy-cy)-half*prof; al=ss((d+46)/92)[...,None]*.86*keep
    return b*(1-al)+np.array([24,15,10],np.float32)*al
def shake(a,n): # he loses balance: a short tilt around the bottom-right corner
    t=(n-628)/24; ang=2.1*np.sin(2*np.pi*1.9*t)*np.exp(-2.4*t)*ss(t/.08); z=1+.05*np.exp(-2.0*t)*ss(t/.08)
    if abs(ang)<.02 and z<1.002: return a
    P=140; im=Image.fromarray(np.pad(a,((P,P),(P,P),(0,0)),'reflect')); c,s=np.cos(np.radians(ang))/z,np.sin(np.radians(ang))/z; X,Y=W+P-4,Hh+P-4
    # output (x,y) -> padded input, turning about the corner
    ox,oy=W-4,Hh-4; return np.asarray(im.transform((W,Hh),Image.AFFINE,(c,s,X-c*ox-s*oy,-s,c,Y+s*ox-c*oy),Image.BICUBIC))
def endbg(a,n):
    e=ss((n-END)/15)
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
                x=R[k].get(); need[k]=squint(x,n) if k=='p' else x
            elif k in R and n>=hi: R.pop(k).p.kill()
        f=None
        for c,(a,b) in TR.items():
            if a<=n<b and len(need)==2:
                i=[q for q in K if S[q][1]==c][0]; o=[q for q in K if S[q][0]==c][0]; m=float(ss((n-a+.5)/(b-a))); f=need[i]*(1-m)+need[o]*m
        if f is None: f=next(iter(need.values()))
        f=endbg(f,n); out.stdin.write((np.asarray(f,np.float32)+.5).clip(0,255).astype(np.uint8).tobytes())
    out.stdin.close(); assert out.wait()==0; print('joined',n0,n1)
main(int(sys.argv[1]),int(sys.argv[2]))
