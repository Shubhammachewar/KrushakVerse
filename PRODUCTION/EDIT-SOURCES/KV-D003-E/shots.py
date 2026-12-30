import subprocess,sys,glob,numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from tl import S,FPS
H=8; SLOW=set(); G="curves=r='0/0 .5/.525 1/1':b='0/0 .5/.462 1/.93',"; WARM={'a':G,'b':G,'f':G,'g':G,'h':"vibrance=intensity=-.28,curves=all='0/.02 .25/.265 .75/.735 1/.975',"}
SNAP={}
def curve(k,H=H):
    f,n0,n1,an,cam=S[k]; a=np.array(sorted(an),float); keep=[0]
    for i in range(1,len(a)):
        if a[i,0]-a[keep[-1],0]>.05 and a[i,1]>a[keep[-1],1]+.01: keep.append(i)
    a=a[keep]; fm=PchipInterpolator(a[:,0],a[:,1]); t=(np.arange(n0-H,n1+H)+.5)/FPS; lo,hi=a[0,0],a[-1,0]; s=fm(np.clip(t,lo,hi)); s=np.where(t<lo,s-(lo-t),np.where(t>hi,s+(t-hi),s))
    sm=gaussian_filter1d(np.gradient(s),1.6,mode='nearest'); s2=np.cumsum(sm); s=s2-s2.mean()+s.mean(); c=np.array(cam,float)
    return t,np.clip(s,0,7.95),PchipInterpolator(c[:,0],c[:,1])(np.clip(t,c[0,0],c[-1,0]))
def frames(f,rate,first):
    for fn in (sorted(glob.glob(f'w_{f}_*.mp4'))[first//96:] if rate==96 else [f+'.mp4']):
        p=subprocess.Popen(['ffmpeg','-v','error','-i',fn,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        while len(b:=p.stdout.read(1280*720*3))==1280*720*3: yield b
        p.wait()
def run(k,c,n):
    f,n0,n1=S[k][:3]; t,s,w=curve(k); rate=96 if f in SLOW else 24; idx=np.maximum(np.round(s*rate-(2 if rate==96 else .5)).astype(int),0)
    for fr in SNAP.get(k,()): j=fr-n0+H; idx[j]=min(max(int(round(idx[j]/4))*4,idx[j-1]),idx[j+1])   # blinks: use a real frame, not a blend
    assert (np.diff(idx)>=0).all(); q=np.diff(s[H:-H])*FPS
    N=len(idx); lo,hi=N*c//n,N*(c+1)//n; vf="format=gbrp,"+WARM.get(k,'')+"curves=r='0/0 .25/.245 .75/.765 1/1':g='0/0 .25/.242 .75/.757 1/.995':b='0/0 .25/.245 .75/.742 1/.975',cas=.55,unsharp=5:5:.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
    o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf',vf,'-c:v','libx264','-crf','11','-preset','veryfast','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'sh_{k}_{c}.mp4'],stdin=subprocess.PIPE)
    first=int(idx[lo]); g=frames(f,rate,first); cur=(first//96*96 if rate==96 else 0)-1; b=None; end=0
    for i,ww in zip(idx[lo:hi],w[lo:hi]):
        while cur<i:
            n=next(g,None)
            if n is None: end+=1; break
            b=n; cur+=1
        o.stdin.write(np.asarray(Image.frombytes('RGB',(720,1280),b).resize((1080,1920),Image.LANCZOS,box=(720-ww,1280-ww*16/9,720,1280))).tobytes())
    o.stdin.close(); assert o.wait()==0; print(f'{k}{c}: {hi-lo} of',f'{k} frames {n1-n0:3d} speed {q.min():.2f}-{q.max():.2f} avg {q.mean():.2f} repeated {int((np.diff(idx[H:-H])==0).sum())} past end {end} clip {s[H]:.2f}-{s[-H-1]:.2f}s',flush=True)
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
