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
    A,B,C,D,E,F='s01-l01-raju.wav','s01-l02-chacha-ji.wav','s02-l03-sagar.wav','s03-l04-chacha-ji.wav','s03-l05-raju.wav','s04-l06-sagar.wav'
    J={'a1':(A,.05,.56,'s1a.mp4',.04,.66),'a2':(A,.61,1.66,'s1a.mp4',1.17,2.32),'a3':(A,1.94,3.71,'s1a.mp4',2.73,4.19),'a4':(A,3.81,4.71,'s1a.mp4',4.37,5.28),'a5':(A,4.99,6.58,'s1a.mp4',5.68,7.49),
    'b1':(B,.0,.79,'s1b.mp4',.42,1.63),'b2':(B,1.06,1.62,'s1b.mp4',1.77,2.51),'b3':(B,1.75,5.70,'s1b.mp4',3.10,7.40),
    'c1':(C,.01,.97,'s2a.mp4',.04,.94),'c2':(C,1.18,4.70,'s2a.mp4',1.34,3.94),'c3':(C,4.82,5.63,'s2a.mp4',4.25,5.03),'c4':(C,5.90,7.10,'s2a.mp4',5.32,6.30),'c5':(C,7.25,8.62,'s2a.mp4',6.54,7.58),
    'd1':(D,.0,1.96,'s3a.mp4',.0,1.76),'d2':(D,2.27,4.69,'s3a.mp4',2.28,4.85),'d3':(D,5.0,7.23,'s3a.mp4',5.36,7.70),
    'e1':(E,.06,1.24,'s3b.mp4',.05,2.10),'e2':(E,1.32,2.70,'s3b.mp4',2.33,4.58),'f1':(F,.07,2.34,'s4a.mp4',.0,2.59),'f2':(F,2.46,4.93,'s4a.mp4',3.34,5.96)}
    R={}
    with ProcessPoolExecutor(8) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
