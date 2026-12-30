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
    A,B,C,D,E='s01-l01-raju.wav','s01-l02-sagar.wav','s02-l03-sagar.wav','s03-l04-raju.wav','s04-l05-sagar.wav'
    J={'s1a_A':(A,.05,.67,'s1a.mp4',.0,.85),'s1a_B':(A,.85,3.12,'s1a.mp4',1.30,3.68),'s1a_C':(A,3.12,3.72,'s1a.mp4',3.68,4.28),'s1a_D':(A,3.9,6.42,'s1a.mp4',4.3,7.4),
    's1b_A':(B,0,1.1,'s1b.mp4',.05,1.55),'s1b_B':(B,1.5,4.9,'s1b.mp4',2.2,5.42),'s2a_A':(C,0,2.6,'s2a.mp4',0,2.02),'s2a_B':(C,2.9,5.65,'s2a.mp4',2.4,4.15),
    's3a_A':(D,0,2.0,'s3a.mp4',.22,2.12),'s3a_B':(D,2.1,3.86,'s3a.mp4',2.58,3.95),'s3a_C':(D,4.05,6.55,'s3a.mp4',4.93,7.42),
    's4a_A':(E,0,.55,'s4a.mp4',.22,.85),'s4a_B':(E,.8,1.95,'s4a.mp4',1.6,2.56),'s4a_C':(E,2.1,3.2,'s4a.mp4',2.6,3.32),'s4a_D':(E,3.3,4.48,'s4a.mp4',3.55,4.55),'s4a_E':(E,4.7,5.5,'s4a.mp4',4.6,5.25),
    's4b_A':(E,5.8,7.35,'s4b.mp4',.1,1.95),'s4b_B':(E,7.52,9.2,'s4b.mp4',2.88,4.55)}
    R={}
    with ProcessPoolExecutor(6) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
