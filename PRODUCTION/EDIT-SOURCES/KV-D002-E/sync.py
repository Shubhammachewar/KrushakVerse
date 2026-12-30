# Lip timing: the clip's own voice, moved exactly like its picture, compared with the approved voice. Positive lag = lips late.
import numpy as np,subprocess
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from tl import S,VO,TOT
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
en=lambda x:np.clip(20*np.log10(np.sqrt(np.convolve(x**2,np.ones(400)/400,'same')[::160])+1e-6),-50,0)
V="C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/VOICEOVERS/KV-D002-E/"; v=np.zeros(int(TOT*16000)+16000)
for n,a,b,t in VO: x=rd(V+n+'.wav')[int(a*16000):int(b*16000)]; i=int(t*16000); v[i:i+len(x)]+=x
ev=en(v)
for k,(f,n0,n1,an,_) in S.items():
    if k=='d': continue
    a=np.array(sorted(an)); keep=[0]
    for i in range(1,len(a)):
        if a[i,0]-a[keep[-1],0]>.05 and a[i,1]>a[keep[-1],1]+.01: keep.append(i)
    a=a[keep]; t=np.arange(max(n0/24,a[0,0]),min(n1/24,42.875,a[-1,0]),.01); c=en(rd(f+'.mp4')); s=PchipInterpolator(a[:,0],a[:,1])(t); q=gaussian_filter1d(np.interp(s*100,np.arange(len(c)),c),2)
    w=gaussian_filter1d(ev,2); best=[]
    for L in range(-25,26): i=np.clip((t*100).astype(int)-L,0,len(w)-1); best.append(np.corrcoef(q,w[i])[0,1])
    L=int(np.argmax(best))-25; print(f'{k:3s} match {best[25]:.2f}, best {max(best):.2f} at lag {L*10:+d} ms')
