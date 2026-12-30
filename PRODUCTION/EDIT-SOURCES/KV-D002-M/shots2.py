import subprocess,sys,numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from tl import S,FPS
H=8; SRC={'s1a':('s1a.mp4',24),'s1b':('s1b.mp4',24),'s2a':('s2a.mp4',24),'s2b':('s2b_f.mp4',24),'s3a':('s3a_fix.mp4',24),'s3b':('s3b_s.mp4',96),'s4a':('s4a_s.mp4',96)}
PATCH={'s3b':(60,78),'s4a':(0,24,48,72,96,120,144)}
def patch(f,v,b):
    # repaired eyes: put the new slowed pieces over the old ones
    if f not in PATCH: return v
    v=v.copy()
    for a in PATCH[f]:
        p=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'p_{f}_{a}.mp4','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,1280,720,3); lo,hi=max(a*4-b,0),min(a*4+len(p)-b,len(v))
        if hi>lo:
            q=p[lo+b-a*4:hi+b-a*4]; print(f,a,'far-from-eyes difference',round(float(np.abs(q[::12,900:1200,100:600].astype(int)-v[lo:hi:12,900:1200,100:600]).mean()),2)); v[lo:hi]=q
    return v
def run(k):
    f,n0,n1,an,cam=S[k]; fn,rate=SRC[f]; a=np.array(sorted(an),float); keep=[0]
    for i in range(1,len(a)):
        if a[i,0]-a[keep[-1],0]>.05 and a[i,1]>a[keep[-1],1]+.01: keep.append(i)
    a=a[keep]; fm=PchipInterpolator(a[:,0],a[:,1]); t=(np.arange(n0-H,n1+H)+.5)/FPS; lo,hi=a[0,0],a[-1,0]; s=fm(np.clip(t,lo,hi)); s=np.where(t<lo,s-(lo-t),np.where(t>hi,s+(t-hi),s))
    sp=np.gradient(s); sm=gaussian_filter1d(sp,1.6,mode='nearest'); s2=np.cumsum(sm); s=s2-s2.mean()+s.mean() if k!='a1' else s
    c=np.array(cam,float); w=PchipInterpolator(c[:,0],c[:,1])(np.clip(t,c[0,0],c[-1,0])); s=np.clip(s,0,7.95)
    if k=='a1': s=np.maximum(s,.905)
    idx=np.maximum(np.round(s*rate-(.5 if rate==24 else 0)).astype(int),0); b=int(idx.min())
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',fn,'-vf',f'trim=start_frame={b}:end_frame={int(idx.max())+1}','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,1280,720,3); v=patch(f,v,b); idx=np.minimum(idx-b,len(v)-1); q=np.diff(s[H:-H])*FPS; rep=int((np.diff(idx[H:-H])==0).sum())
    vf="format=gbrp,curves=r='0/0 .25/.245 .75/.765 1/1':g='0/0 .25/.242 .75/.757 1/.995':b='0/0 .25/.245 .75/.742 1/.975',cas=.55,unsharp=5:5:.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
    o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf',vf,'-c:v','libx264','-crf','11','-preset','veryfast','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','sh_'+k+'.mp4'],stdin=subprocess.PIPE)
    for i,ww in zip(idx,w): o.stdin.write(np.asarray(Image.fromarray(v[i]).resize((1080,1920),Image.LANCZOS,box=(720-ww,1280-ww*16/9,720,1280))).tobytes())
    o.stdin.close(); assert o.wait()==0; print(f'{k:3s} frames {n1-n0:3d} speed {q.min():.2f}-{q.max():.2f} avg {q.mean():.2f} repeated {rep} clip {s[H]:.2f}-{s[-H-1]:.2f}s',flush=True)
run(sys.argv[1])
