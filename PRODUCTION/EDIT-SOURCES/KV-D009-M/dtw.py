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
    from tl import A,B,C,D,E,F,G
    J={'a1':(A,.0,.84,'s1a.mp4',.08,1.45),'a2':(A,1.04,2.40,'s1a.mp4',2.25,4.12),'a3':(A,2.42,4.24,'s1a.mp4',4.45,7.32),
    'b1':(B,.04,1.38,'s2a.mp4',.03,1.18),'b2':(B,1.6,4.08,'s2a.mp4',1.44,3.42),'c1':(C,.0,2.76,'s2a.mp4',3.56,5.82),'c2':(C,2.94,3.75,'s2a.mp4',6.08,6.6),'c3':(C,3.9,5.44,'s2a.mp4',6.72,7.74),
    'd1':(D,.0,.95,'s3a.mp4',.0,.66),'d2':(D,.99,2.76,'s3a.mp4',.98,2.72),'e1':(E,.04,.72,'s3a.mp4',2.82,3.42),'e2':(E,.94,1.25,'s3a.mp4',3.7,4.02),'e3':(E,1.45,2.78,'s3a.mp4',4.5,5.42),'e4':(E,3.0,5.46,'s3a.mp4',5.68,7.64),
    'f1':(F,.05,1.18,'s4a.mp4',.12,1.02),'f2':(F,1.25,2.2,'s4a.mp4',1.22,2.52),'f3':(F,2.4,2.7,'s4a.mp4',3.2,3.7),'f4':(F,2.8,3.18,'s4a.mp4',4.03,4.55),'g1':(G,.0,1.2,'s4b.mp4',.0,1.78),'g2':(G,1.43,3.06,'s4b.mp4',2.4,4.55)}
    J={k:(a[0]+'.wav',)+a[1:] for k,a in J.items()}
    R={}
    with ProcessPoolExecutor(8) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
