# Is the camera still? Phase-correlate background patches against frame 0.
import subprocess,numpy as np,sys
def load(k,w=720,h=1280): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'.mp4','-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,h,w,3)
v=load('s3a'); g=v.mean(3); 
def pc(a,b):
    a=a-a.mean(); b=b-b.mean(); H=np.hanning(a.shape[0])[:,None]*np.hanning(a.shape[1]); A=np.fft.rfft2(a*H); B=np.fft.rfft2(b*H); r=np.fft.irfft2(A*np.conj(B)/(np.abs(A*B)+1e-3),a.shape); i=np.unravel_index(r.argmax(),r.shape); return [((x+s//2)%s)-s//2 for x,s in zip(i,a.shape)]
P={'sky':(100,300,100,600),'bamboo':(260,640,0,110),'shed':(480,640,600,720),'padL':(700,960,0,90),'padR':(820,1150,620,720)}
for n in (0,3,6,12,24,36,48,72,96,130,170,191): print(n,{k:(pc(g[0][a:b,c:d],g[n][a:b,c:d]),round(float(np.abs(g[0][a:b,c:d]-g[n][a:b,c:d]).mean()),1)) for k,(a,b,c,d) in P.items()})
