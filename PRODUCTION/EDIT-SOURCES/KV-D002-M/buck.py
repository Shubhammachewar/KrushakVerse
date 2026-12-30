# The bucket in s3a fades to pale metal: bring it back to its own deep blue. Writes s3a_fix.mp4 (first 90 frames) and a before/after sheet.
import numpy as np,subprocess
from PIL import Image,ImageDraw
from scipy.spatial import ConvexHull
from scipy.ndimage import gaussian_filter,binary_opening,binary_closing,binary_dilation,label
W,Hh=720,1280; v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','s3a.mp4','-frames:v','90','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,Hh,W,3)
def mask(a):
    r,g,b=[a[...,i].astype(np.float32) for i in range(3)]; m=(b>r-16)&(b>g-14)&(b>38); m[:905]=0; m[1190:]=0; m[:,:380]=0; m[:,600:]=0; m=binary_closing(binary_opening(m,iterations=3),iterations=6); L,n=label(m)
    if n:
        s=np.bincount(L.ravel()); s[0]=0; m=L==s.argmax(); y,x=np.nonzero(m)
        if len(x)>50:
            h=ConvexHull(np.c_[x,y]); p=Image.new('L',(W,Hh)); ImageDraw.Draw(p).polygon([(float(x[j]),float(y[j])) for j in h.vertices],fill=1); m=np.asarray(p)>0; m&=(b>r-45)|binary_dilation(L==s.argmax(),iterations=3)
    return m
m0=mask(v[4]); ref=v[4][m0].astype(np.float32); rm=ref.mean(0); lr=ref@[.299,.587,.114]; print('own blue',rm.round(),'size',m0.sum()); out=[]; info=[]
for i,a in enumerate(v):
    m=mask(a); px=a[m].astype(np.float32)
    if i<34 or m.sum()<1500: out.append(a); continue
    k=min(1,(i-34)/8); l=(a.astype(np.float32)@np.array([.299,.587,.114],np.float32)); lm=np.median(l[m]); g=np.clip(l/lm,.25,1.9)[...,None]; t=rm*g*1.05; t=np.where(g>1.25,t+(g-1.25)*60,t); al=(gaussian_filter(m.astype(np.float32),1.6)*.90*k)[...,None]; out.append((a*(1-al)+t.clip(0,255)*al).astype(np.uint8)); info.append((i,int(m.sum()),px.mean(0).round().astype(int).tolist()))
print(info[::6]); np.stack(out).tofile('s3a_fix.rgb')
p=subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','s3a_fix.rgb','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','8','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','s3a_fix.mp4']); 
I=[34,38,41,44,48,52,57,62,66,70,74]; c=lambda x:Image.fromarray(x[820:1280,330:680]).resize((262,345)); S=Image.new('RGB',(262*len(I),690))
for j,i in enumerate(I): S.paste(c(v[i]),(j*262,0)); S.paste(c(out[i]),(j*262,345))
S.save('buck.jpg',quality=92)
