import subprocess,sys,numpy as np
def small(p,n=12):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=180:320','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,320,180,3); return a[np.linspace(0,len(a)-1,n).astype(int)].astype(float)
for k in 's1w s1a s1b s2a s2b s2c s3a s3b s4a s4b'.split():
    a=small(k+'_fit.mp4'); L=a@[.2126,.7152,.0722]; m=a.mean((0,1,2)); hi=a[L>np.percentile(L,85)].mean(0); lo=a[L<np.percentile(L,15)].mean(0); mid=a[(L>60)&(L<180)].mean(0); sat=(a.max(3)-a.min(3)).mean()
    print(k,'mean',m.round(),'mid R/B',round(mid[0]/mid[2],2),'high',hi.round(),'dark',lo.round(),'contrast',round(L.std()),'sat',round(sat))
