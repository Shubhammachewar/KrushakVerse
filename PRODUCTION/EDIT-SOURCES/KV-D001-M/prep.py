# Refit each clip from its original download with spare frames at both ends, matched colour and cleaner sharpening. Run from the veo folder.
import subprocess,sys,json,numpy as np
from scipy.interpolate import PchipInterpolator
SH=json.load(open('shots.json',encoding='utf-8')); H=18
G={'s1w':(.99,1.0,1.04),'s1a':(1.025,1.0,.95),'s1b':(1.03,1.0,.94),'s2a':(1,1,1),'s2b':(1.01,1,.98),'s2c':(1.015,1.0,.965),'s3a':(1,1,1),'s3b':(1.035,1.0,.94),'s4a':(.995,.99,1.045),'s4b':(.995,.99,1.045)}
def run(k):
    s=SH[k]; a=np.array(s['anchors'],float); f=PchipInterpolator(a[:,0],a[:,1]); n0,n1=[round(x*24) for x in s['t']]
    t=np.arange(n0,n1)/24+1/48-s['voice0']; src=np.clip(np.round(f(np.clip(t,a[0,0],a[-1,0]))*24-.5).astype(int),0,191)
    assert src.tolist()==json.load(open(k+'_src.json')),k
    lo=6 if s.get('clean') else 0; pre=np.clip(src[0]-np.arange(H,0,-1),min(lo,src[0]),191); post=np.clip(src[-1]+np.arange(1,H+1),0,191); src=np.r_[pre,src,post]
    x,y,w=s['crop']; h=round(w*16/9); g=G[k]
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',s.get('file',k)+'.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,1280,720,3)
    if s.get('clean'):
        import mic; v=mic.clean(v)
    lut=':'.join(f"{c}='clip(val*{q}\\,0\\,255)'" for c,q in zip('rgb',g))
    vf=f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,format=gbrp,lutrgb={lut},curves=r='0/0 .25/.245 .75/.765 1/1':g='0/0 .25/.242 .75/.757 1/.995':b='0/0 .25/.245 .75/.742 1/.975',cas=.55,unsharp=5:5:.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-vf',vf,'-c:v','libx264','-crf','11','-preset','veryfast','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','../d2/'+k+'.mp4'],stdin=subprocess.PIPE)
    for i in src: p.stdin.write(v[i].tobytes())
    p.stdin.close(); assert p.wait()==0; print(k,len(src)-2*H,'frames + spare')
for k in sys.argv[1:]: run(k)
