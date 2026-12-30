# Join the shots with the transitions: zoom, tea steam, (cloth swipe is drawn later), soft fade, short blend, dark end background. python join.py from to
import subprocess,sys,numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter,zoom as nz,map_coordinates
W,Hh=1080,1920; H=18
S=dict(s1w=(0,27),s1a=(27,100),s1b=(100,200),s2a=(200,290),s2b=(290,351),s2c=(351,419),s3a=(419,460),s3b=(460,605),s4a=(605,746),s4b=(746,893)); K=list(S)
ss=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
class Rd:
    def __init__(s,k,n): 
        s.i=n-S[k][0]+H; s.p=subprocess.Popen(['ffmpeg','-v','error','-i',k+'.mp4','-vf',f'trim=start_frame={s.i},scale=in_color_matrix=bt709,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE)
    def get(s): return np.frombuffer(s.p.stdout.read(W*Hh*3),np.uint8).reshape(Hh,W,3)
# transitions: cut frame -> first frame, last frame+1
TR={27:(20,35),200:(195,206),605:(598,617),746:(741,752)}
def zm(a,s,cx,cy):
    if s<1: 
        m=int(Hh*.24); q=int(W*.24); a=np.pad(a,((m,m),(q,q),(0,0)),'reflect'); im=Image.fromarray(a); w,h=W/s,Hh/s; x=q+cx*W-w*cx; y=m+cy*Hh-h*cy
    else: im=Image.fromarray(a); w,h=W/s,Hh/s; x=cx*W-w*cx; y=cy*Hh-h*cy
    return np.asarray(im.resize((W,Hh),Image.BILINEAR,box=(x,y,x+w,y+h)),np.float32)
def zb(a,s0,s1,cx,cy,n=15): return sum(zm(a,s0*(s1/s0)**(i/(n-1)),cx,cy) for i in range(n))/n
# steam
rs=np.random.RandomState(4)
def fb(h,w,o=5):
    r=np.zeros((h,w),np.float32); amp=1
    for q in range(o):
        n=3*2**q; g=rs.rand(int(n*h/w)+4,n+4); r+=amp*nz(g,(h/(g.shape[0]-3),w/(g.shape[1]-3)),order=3)[:h,:w]; amp*=.5
    return (r-r.min())/(r.max()-r.min())
N1=N2=None
def steam(n):
    global N1,N2
    if N1 is None: N1,N2=[(lambda z:(z-z.mean())/z.std()*.22+.5)(fb(900,340)) for _ in range(2)]
    t=(n-200)/24; Y,X=np.mgrid[0:480,0:270].astype(np.float32); wx=14*np.sin(Y/46+t*3)+8*np.sin(Y/21-t*4)
    a=map_coordinates(N1,[Y+210+t*330,X+34+wx],order=1,mode='reflect'); b=map_coordinates(N2,[Y+210+t*480,X+34-wx*.7],order=1,mode='reflect'); f=.6*a+.4*b
    d=np.hypot((X-68)/270*.5625,(Y-225)/480)
    if n<=200: thr=1.45-1.75*ss((n-187)/12)+.5*(1-Y/480)*(1-ss((n-189)/9))
    else: u=np.clip((n-200)/15,0,1); thr=-.3+1.9*(1-(1-u)**1.7)+.25*np.exp(-(d/.16)**2)*ss((n-201)/4)-.12*(1-Y/480)*u
    al=ss((f-thr)/.62+.5)*.97; al=gaussian_filter(al,1.4); sh=.945+.055*ss((b-.2)/.6)
    up=lambda z:np.asarray(Image.fromarray(z.astype(np.float32)).resize((W,Hh),Image.BICUBIC)).clip(0,1)[...,None]
    return up(al),up(sh)*np.array([251,245,235],np.float32)
yy,xx=np.mgrid[0:Hh,0:W]; keep=1-.9*np.exp(-(np.maximum(np.abs(xx-1030)-45,0)**2+np.maximum(np.abs(yy-1880)-25,0)**2)/(2*30**2)); keep=keep[...,None].astype(np.float32)
def pull(a,n): s=1+.25*(1-ss((n-745)/32)); return zm(a,s,.35,.65) if s>1.0001 else a
def endbg(a,n):
    e=ss((n-811)/15); 
    if e<=0: return a
    b=np.asarray(Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((180,320),Image.BOX).filter(ImageFilter.GaussianBlur(5)).resize((W,Hh),Image.BICUBIC),np.float32)
    k=e*keep; a=a*(1-k)+b*k; d=.72*e*(.45+.55*keep); return a*(1-d)+np.array([12,44,30],np.float32)*d
def main(n0,n1):
    out=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','veryfast','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg{n0}.mp4'],stdin=subprocess.PIPE); R={}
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
            if a<=n<b:
                if c==746: need['s4b']=pull(need['s4b'],n)
                i=[q for q in K if S[q][1]==c][0]; o=[q for q in K if S[q][0]==c][0]; p=(n-a+.5)/(b-a); A,B=need[i],need[o]
                if c==27:
                    g=lambda q:1+1.9*np.clip(q/.55,0,1)**2.4; h=lambda q:.72+.28*(1-(1-np.clip((q-.4)/.6,0,1))**2.6); dq=.5/(b-a); m=ss((p-.38)/.2)
                    f=0
                    if m<1: f=f+(1-m)*zb(A,g(p-dq),g(p+dq),.5,.56)
                    if m>0: f=f+m*zb(B,h(p-dq),h(p+dq),.5,.45)
                else: m=ss(p); f=A*(1-m)+B*m.astype(np.float32)
        if f is None:
            f=next(iter(need.values())).astype(np.float32)
            if 752<=n<780: f=pull(next(iter(need.values())),n)
        if 184<=n<224: al,st=steam(n); f=f*(1-al)+st*al
        if n>=811: f=endbg(f,n)
        out.stdin.write((np.asarray(f)+.5).clip(0,255).astype(np.uint8).tobytes())
    out.stdin.close(); assert out.wait()==0; print('joined',n0,n1)
main(int(sys.argv[1]),int(sys.argv[2]))
