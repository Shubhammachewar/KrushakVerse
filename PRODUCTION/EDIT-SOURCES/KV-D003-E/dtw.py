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
    Q=[('s1a_A','v1a',.97,.01,2.33,'s1a',.06,2.39),('s1a_B','v1b',.90,2.345,4.12,'s1a',3.86,5.92),('s1b_A','v1c',.85,4.58,5.20,'s1b',.05,.86),('s1b_B','v1c',.85,5.22,5.81,'s1b',1.2,2.15),('s1b_C','v1c',.85,5.88,6.46,'s1b',2.74,3.62),
    ('s2a_A','v2',1,1.72,2.95,'s2a',1.70,2.99),('s2a_B','v2',1,3.24,4.79,'s2a',3.3,4.71),('s2a_C','v2',1,5.02,7.59,'s2a',5.05,7.75),
    ('s3a_A','v3a',.92,.74,1.10,'s3a',.52,1.0),('s3a_B','v3b',.80,1.17,1.84,'s3a',1.55,2.76),('s3a_C','v3c',1,2.04,3.01,'s3a',3.06,4.07),('s3a_D','v3c',1,3.26,5.76,'s3a',4.57,7.04),
    ('s4a_A','v4',.85,.03,1.19,'s4a',.27,1.81),('s4a_B','v4',.85,1.40,3.81,'s4a',2.25,5.40)]
    J={k:(v+'.wav',a/t,b/t,c+'.mp4',x,y) for k,v,t,a,b,c,x,y in Q}
    R={}
    with ProcessPoolExecutor(6) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
