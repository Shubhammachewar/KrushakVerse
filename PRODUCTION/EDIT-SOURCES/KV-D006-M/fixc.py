# clean board plate: per pixel median over time of board-like pixels, strokes removed by a small opening; light strokes in each frame take the plate
import sys,subprocess,numpy as np
from scipy.ndimage import grey_opening,gaussian_filter,binary_dilation,uniform_filter
from trk import load
from fixe import eyes
X0,Y0=200,540; BX={'s2a':(38,33,144,92),'s2b':(38,33,151,128)}
c=sys.argv[1]; v=load(c+'_raw.mp4').copy(); x0,y0,x1,y1=BX[c]; s=np.s_[Y0+y0:Y0+y1,X0+x0:X0+x1]
W=np.stack([f[s] for f in v]).astype(np.float32); D=W[...,0]-W[...,1]; L=W.mean(-1)
board=(D<7)&(L>16)&(L<75); warm=np.stack([uniform_filter((d>12).astype(np.float32),5) for d in D]); ok=board&(warm<.05)
Q=np.where(ok[...,None],W,np.nan); n=ok.sum(0)
import warnings; warnings.simplefilter('ignore')
P=np.nanpercentile(Q[::2],35,axis=0); good=(n>12)&~np.isnan(P[...,0]); g=np.where(good[...,None],P,0)
def fill(a,m,sg):
    w=gaussian_filter(m.astype(np.float32),sg)+1e-6; return np.stack([gaussian_filter(a[...,k]*m,sg)/w for k in range(3)],-1)
g=np.where(good[...,None],g,fill(g,good,6)); O=np.stack([grey_opening(g[...,k],(9,9)) for k in range(3)],-1); O=np.stack([gaussian_filter(O[...,k],2.5) for k in range(3)],-1)
OL=O.mean(-1); cnt=[]
for i in range(len(v)):
    b=(D[i]<9)&(L[i]<95)&(warm[i]<.35); m=b&(L[i]>OL+2); m=binary_dilation(m,iterations=2)&(D[i]<10)&(L[i]>OL-3)&(warm[i]<.45)
    w=(np.clip(gaussian_filter(m.astype(np.float32),.6)*1.6,0,1)*(D[i]<11))[...,None]; v[i][s]=(W[i]*(1-w)+O*w+.5).clip(0,255).astype(np.uint8); cnt.append(int(m.sum()))
eyes(c,v)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-i',c+'_raw.mp4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv444p','-c:v','libx264','-crf','5','-preset','veryfast','-colorspace','smpte170m','-color_primaries','smpte170m','-color_trc','smpte170m','-c:a','copy',c+'.mp4'],stdin=subprocess.PIPE)
for f in v: p.stdin.write(f.tobytes())
p.stdin.close(); print(c,p.wait(),cnt[::16])
from PIL import Image
S=Image.new('RGB',(2000,800))
for j,i in enumerate((5,20,60,92,104,125,140,150) if c=='s2a' else (5,25,50,75,95,120,150,175)):
    for r,G in ((0,1.0),):
        a=(v[i][550:710,240:370].astype(float)*1.7).clip(0,255).astype(np.uint8); S.paste(Image.fromarray(a).resize((325,400),Image.LANCZOS),(j%4*500,j//4*400))
S.save(f'B_{c}.jpg',quality=92)
