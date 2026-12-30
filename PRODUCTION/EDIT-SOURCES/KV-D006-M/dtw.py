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
    A,B,C,D,E,F,G='s01-l01-sarpanch.wav','s02-l02-raju.wav','s02-l03-laxman.wav','s02-l04-ganesh.wav','s03-l05-sarpanch.wav','s03-l06-raju.wav','s04-l07-sagar.wav'
    J={'a1':(A,.04,1.05,'s1a.mp4',.21,1.69),'a2':(A,1.30,4.59,'s1a.mp4',2.05,4.95),'a3':(A,4.64,7.71,'s1a.mp4',5.40,7.45),'b1':(B,.02,.77,'s2a.mp4',.17,.91),'b2':(B,1.14,3.16,'s2a.mp4',3.83,6.05),
    'c1':(C,.02,.36,'s2b.mp4',1.13,1.92),'c2':(C,.70,2.14,'s2b.mp4',2.49,4.56),'d1':(D,.0,3.20,'s2c.mp4',.32,4.05),'e1':(E,.02,.78,'s3a.mp4',.06,.76),'e2':(E,1.04,1.77,'s3a.mp4',1.01,1.68),'e3':(E,2.06,5.07,'s3a.mp4',2.18,4.23),'e4':(E,5.35,5.84,'s3a.mp4',4.81,5.22),'e5':(E,6.07,8.21,'s3a.mp4',5.70,7.60),
    'f1':(F,.06,.47,'s3b.mp4',.02,.80),'f2':(F,.57,1.56,'s3b.mp4',1.60,2.96),'f3':(F,1.77,3.18,'s3b.mp4',3.55,4.98),'g1':(G,.04,1.15,'s4a.mp4',.24,1.20),'g2':(G,1.22,4.63,'s4a.mp4',1.68,5.91)}
    R={}
    with ProcessPoolExecutor(8) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
