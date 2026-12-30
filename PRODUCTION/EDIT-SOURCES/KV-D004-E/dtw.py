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
    J={'a1': ('s01-l01-laxman.wav', 0.01, 2.15, 's1a.mp4', 0.14, 2.13), 'a2': ('s01-l01-laxman.wav', 2.1815, 4.31, 's1a.mp4', 2.75, 5.2), 'b1': ('s01-l01-laxman.wav', 4.6, 5.11, 's4a.mp4', 4.46, 5.11), 'b2': ('s01-l01-laxman.wav', 5.41, 5.98, 's4a.mp4', 5.56, 6.45), 'd1': ('s02-l02-laxman.wav', 0.01, 2.17, 's2a.mp4', 0.2, 2.43), 'd2': ('s02-l02-laxman.wav', 2.47, 3.44, 's2a.mp4', 2.79, 3.84), 'd3': ('s02-l02-laxman.wav', 3.73, 4.02, 's2a.mp4', 4.05, 4.29), 'd4': ('s02-l02-laxman.wav', 4.29, 5.51, 's2a.mp4', 4.57, 5.64), 'd5': ('s02-l02-laxman.wav', 5.69, 6.91, 's2a.mp4', 5.73, 6.7), 'd6': ('s02-l02-laxman.wav', 7.16, 8.16, 's2a.mp4', 6.76, 7.86), 'f1': ('s03-l03-laxman.wav', 0.77, 3.38, 's3a.mp4', 0.93, 3.0), 'f2': ('s03-l03-laxman.wav', 3.67, 4.86, 's3a.mp4', 3.36, 4.5), 'f3': ('s03-l03-laxman.wav', 5.17, 8.21, 's3a.mp4', 4.82, 7.33), 'g1': ('s04-l04-laxman.wav', 0.02, 3.50, 's4a.mp4', 0.25, 5.1), 'g2': ('s04-l04b-laxman.wav',.01,.72,'s4a.mp4',5.57,6.52)}
    R={}
    with ProcessPoolExecutor(8) as ex: P=dict(zip(J,ex.map(dtw,*zip(*J.values()))))
    for k,a in J.items():
        p=P[k]; t=np.arange(a[1],a[2],.15); q=[float(np.median(p[np.abs(p[:,0]-x)<.03,1])) for x in t]; R[k]=[[round(float(x),2),round(y,2)] for x,y in zip(t,q)]; print(k,'speed %.2f'%((a[5]-a[4])/(a[2]-a[1])),' '.join(f'{x:.2f}>{y:.2f}' for x,y in R[k]))
    json.dump(R,open('dtw.json','w'))
