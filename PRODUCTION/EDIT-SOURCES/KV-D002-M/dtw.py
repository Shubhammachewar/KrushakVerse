import numpy as np,subprocess,json
from scipy.fft import dct
SR=16000;H=160
def rd(f,a=0,b=99): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def feat(x):
    n=len(x)//H; x=np.pad(x,(200,400)); fr=np.stack([x[i*H:i*H+400]*np.hanning(400) for i in range(n)]); P=np.abs(np.fft.rfft(fr,512))**2; f=np.fft.rfftfreq(512,1/SR); mel=lambda h:2595*np.log10(1+h/700); e=np.linspace(mel(120),mel(7000),32); F=np.stack([np.clip(np.minimum((mel(f)-e[i])/(e[i+1]-e[i]),(e[i+2]-mel(f))/(e[i+2]-e[i+1])),0,1) for i in range(30)])
    L=np.log(P@F.T+1e-6); en=10*np.log10(P.sum(1)+1e-9); C=dct(L,norm='ortho')[:,1:13]; return C,en-en.max()
def segs(en,th=-33,mg=6):
    v=en>th; out=[]; i=0
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j]: j+=1
            if out and i-out[-1][1]<mg: out[-1][1]=j
            else: out.append([i,j])
            i=j
        else: i+=1
    return [(a/100,b/100) for a,b in out if b-a>=4]
def dtw(v,va,vb,c,ca,cb):
    A,ea=feat(rd(v,va,vb)); B,eb=feat(rd(c,ca,cb)); z=lambda C,e:np.c_[(C-C[e>-35].mean(0))/(C[e>-35].std(0)+1e-6),np.clip(e,-45,0)/6]; A,B=z(A,ea),z(B,eb); D=np.sqrt(((A[:,None]-B[None])**2).sum(2)); n,m=D.shape; G=np.full((n+1,m+1),1e9); G[0,0]=0; bt=np.zeros((n+1,m+1),int)
    for i in range(1,n+1):
        for j in range(1,m+1):
            o=(G[i-1,j-1],G[i-1,j]+.6,G[i,j-1]+.6); k=int(np.argmin(o)); G[i,j]=o[k]+D[i-1,j-1]; bt[i,j]=k
    i,j=n,m; P=[]
    while i>0 and j>0: P.append((va+i/100,ca+j/100)); k=bt[i,j]; i-=k!=2; j-=k!=1
    return np.array(P[::-1])
if __name__=='__main__':
    for f in ['s1a.mp4','s01-l01-raju.wav','s1b.mp4','s2a.mp4','s02-l02-sagar.wav','s2b.mp4','s02-l03-raju.wav','s3b.mp4','s03-l04-raju.wav','s4a.mp4','s04-l05-sagar.wav']: print(f,' '.join(f'{a:.2f}-{b:.2f}' for a,b in segs(feat(rd(f))[1])))
    R={}
    for k,a in {'s1a_A':('s01-l01-raju.wav',.03,1.02,'s1a.mp4',.55,2.08),'s1a_B':('s01-l01-raju.wav',1.02,4.05,'s1a.mp4',3.22,6.9),'s1b':('s01-l01-raju.wav',4.18,8.65,'s1b.mp4',.10,5.75),'s2a_A':('s02-l02-sagar.wav',.03,1.17,'s2a.mp4',.08,.85),'s2a_B':('s02-l02-sagar.wav',1.23,4.2,'s2a.mp4',2.53,6.22),'s2b':('s02-l03-raju.wav',.0,4.36,'s2b.mp4',.04,6.18),'s3b':('s03-l04-raju.wav',.03,1.78,'s3b.mp4',2.12,4.35),'s4a_A':('s04-l05-sagar.wav',.03,.86,'s4a.mp4',.62,1.58),'s4a_B':('s04-l05-sagar.wav',1.03,4.58,'s4a.mp4',2.58,5.47)}.items():
        P=dtw(*a); t=np.arange(a[1],a[2],.15); q=[float(np.median(P[np.abs(P[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
