# wipe stray chalk squiggles off the blackboard: only light, unsaturated specks whose surroundings are dark green change
import sys,subprocess,numpy as np
from scipy.ndimage import median_filter,gaussian_filter,binary_dilation
from concurrent.futures import ProcessPoolExecutor
from trk import load
X0,Y0,X1,Y1=200,540,365,700
BX={'s2a':(38,33,144,90),'s2b':(38,33,151,128)}[sys.argv[1]] if sys.argv[1] in('s2a','s2b') and len(sys.argv)>1 else None   # board inside the window: x0,y0,x1,y1
def one(q):
    from scipy.ndimage import uniform_filter
    a,BX=q; a=a.astype(np.float32); x0,y0,x1,y1=BX; R,G=a[...,0],a[...,1]; L=a.mean(-1); clean=(G>R+6)&(L<62)&(L>18); box=np.zeros(L.shape,bool); box[y0:y1,x0:x1]=1
    c=np.median(a[clean&box],0) if (clean&box).sum()>50 else np.array([25,48,36],np.float32); warm=uniform_filter(((R-G)>9).astype(np.float32),13); T=c.mean()
    m=box&(L>T+2)&(R-G<7)&(warm<.62); m=binary_dilation(m,iterations=2)&box&(R-G<9)&(L>T-6)&(warm<.68); w=np.clip(gaussian_filter(m.astype(np.float32),.7)*1.5,0,1)[...,None]*box[...,None]*((R-G)<12)[...,None]
    return (a*(1-w)+c*w+.5).clip(0,255).astype(np.uint8),int(m.sum())
if __name__=='__main__':
    c=sys.argv[1]; v=load(c+'_raw.mp4').copy(); R=[]
    if BX:
      with ProcessPoolExecutor(5) as ex: R=list(ex.map(one,[(v[i,Y0:Y1,X0:X1],BX) for i in range(len(v))],chunksize=16))
    for i,(b,_) in enumerate(R): v[i,Y0:Y1,X0:X1]=b
    from fixe import eyes; eyes(c,v)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-i',c+'_raw.mp4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv444p','-c:v','libx264','-crf','5','-preset','veryfast','-colorspace','smpte170m','-color_primaries','smpte170m','-color_trc','smpte170m','-c:a','copy',c+'.mp4'],stdin=subprocess.PIPE); [p.stdin.write(f.tobytes()) for f in v]; p.stdin.close(); print(c,p.wait(),[n for _,n in R][::16])
