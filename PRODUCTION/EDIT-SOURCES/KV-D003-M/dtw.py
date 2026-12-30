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
    J={'s1a_A':('v1.wav',.02,.76,'s1a.mp4',.85,1.82),'s1a_B':('v1.wav',1.10,2.24,'s1a.mp4',2.55,3.62),'s1a_C':('v1.wav',2.30,4.76,'s1a.mp4',3.68,6.85),
    's1b_A':('v1.wav',5.02,6.34,'s1b.mp4',.24,1.82),'s1b_B':('v1.wav',6.43,7.28,'s1b.mp4',2.05,3.0),
    's2a_A':('v2.wav',.01,1.30,'s2a.mp4',.14,1.92),'s2a_B':('v2.wav',1.56,2.72,'s2a.mp4',3.30,4.68),'s2a_C':('v2.wav',2.72,3.56,'s2a.mp4',5.0,6.1),
    's2b_A':('v3.wav',.04,1.18,'s2b.mp4',.15,1.55),'s2b_B':('v3.wav',1.27,2.76,'s2b.mp4',2.80,5.12),
    's3a_A':('v4.wav',.02,.83,'s3a.mp4',.10,1.26),'s3a_B':('v4.wav',1.18,2.32,'s3a.mp4',1.65,3.02),'s3a_C':('v4.wav',2.59,4.28,'s3a.mp4',3.70,5.52),'s3a_D':('v4.wav',4.33,5.94,'s3a.mp4',5.85,7.62),
    's3b_A':('v5a.wav',.01,.62,'s3b.mp4',.30,1.46),'s3b_B':('v5.wav',.49,.84,'s3b.mp4',2.05,2.65),'s3b_C':('v5.wav',.87,1.96,'s3b.mp4',3.40,4.58),'s3b_D':('v5.wav',2.15,2.97,'s3b.mp4',4.90,6.0),
    's4a_A':('v6.wav',.02,1.50,'s4a.mp4',.16,2.06),'s4a_B':('v6.wav',1.69,3.22,'s4a.mp4',2.45,4.48),'s4a_C':('v6.wav',3.45,4.20,'s4a.mp4',5.85,6.75)}
    R={}
    with ProcessPoolExecutor(6) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
