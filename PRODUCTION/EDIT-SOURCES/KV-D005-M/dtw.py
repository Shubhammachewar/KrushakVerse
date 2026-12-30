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
    A,G,R1,C1,C2,C3='s01-l01-chacha-ji.wav','s02-l02-ganesh.wav','s02-l03-raju.wav','s02-l04-chacha-ji.wav','s03-l06-chacha-ji.wav','s04-l07-chacha-ji.wav'
    J={'a1':(A,.04,4.66,'s1a.mp4',.11,4.23),'a2':(A,5.11,6.62,'s1a.mp4',4.33,5.34),'a3':(A,6.62,7.62,'s1a.mp4',5.56,6.57),'a4':(A,7.62,8.43,'s1a.mp4',6.95,7.57),
    'c1':(G,.02,.70,'s2a.mp4',4.42,5.10),'c2':(G,1.09,1.58,'s2a.mp4',5.38,6.04),'d1':(R1,.06,.59,'s2b.mp4',.06,.96),'d2':(R1,.85,2.04,'s2b.mp4',1.83,3.26),'d3':(R1,2.24,2.9,'s2b.mp4',4.59,5.46),
    'e1':(C1,.01,.77,'s2c.mp4',.34,1.51),'e2':(C1,1.19,2.44,'s2c.mp4',2.82,4.21),'g1':(C2,.03,2.15,'s3a.mp4',2.83,5.82),'h1':(C3,.01,1.06,'s4a.mp4',.02,1.04),'h2':(C3,1.18,2.2,'s4a.mp4',2.25,3.36),'h3':(C3,2.22,3.35,'s4a.mp4',3.84,5.03),'h4':(C3,3.65,5.36,'s4a.mp4',5.55,7.31)}
    R={}
    with ProcessPoolExecutor(8) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
