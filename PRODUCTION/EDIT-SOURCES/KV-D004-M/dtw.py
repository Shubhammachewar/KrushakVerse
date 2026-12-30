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
    from concurrent.futures import ProcessPoolExecutor
    J={'s1a_A':('v0.wav',.01,.40,'s1a.mp4',.17,.55),'s1a_B':('v1.wav',.01,1.19,'s1a.mp4',1.44,2.88),'s1a_C':('v1.wav',1.35,3.55,'s1a.mp4',3.60,6.40),
    's1b_A':('v1b.wav',3.87,5.52,'s1b.mp4',.38,2.22),'s1b_B':('v1b.wav',5.76,7.30,'s1b.mp4',2.86,4.80),
    's2a_A':('v2.wav',.02,1.21,'s2a.mp4',.15,1.27),'s2a_B':('v2.wav',1.33,4.10,'s2a.mp4',1.98,4.50),'s2a_C':('v2.wav',4.33,6.29,'s2a.mp4',4.68,6.50),
    's2b_A':('v3.wav',.01,.33,'s2b.mp4',.20,.70),'s2b_B':('v3.wav',.53,1.57,'s2b.mp4',2.20,3.62),'s2b_C':('v3.wav',1.62,2.13,'s2b.mp4',4.24,4.92),'s2b_D':('v3.wav',2.17,3.15,'s2b.mp4',5.45,6.92),
    's3a_A':('v4.wav',.01,1.18,'s3a.mp4',.06,1.42),'s3a_B':('v4.wav',1.32,2.81,'s3a.mp4',1.74,3.62),'s3a_C':('v4.wav',2.84,5.90,'s3a.mp4',4.12,7.08),
    's3b_A':('v5.wav',.01,1.95,'s3b.mp4',.05,2.38),'s4a_A':('v6.wav',.01,1.27,'s4a.mp4',3.70,5.10),'s4a_B':('v6.wav',1.63,4.90,'s4a.mp4',2.24,6.42)}
    R={}
    with ProcessPoolExecutor(8) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
