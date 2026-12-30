import numpy as np
from concurrent.futures import ProcessPoolExecutor
from dtw import feat,rd
V='s01-l01-laxman.wav'; CL=('s1a.mp4','s2a.mp4','s3a.mp4','s4a.mp4'); PH={'N1a':(4.58,5.10),'N1b':(5.36,6.02),'N1':(4.58,6.02),'N2':(6.02,7.02),'N3':(7.38,9.02)}
AU={}
def init():
    for f in (V,)+CL: AU[f]=rd(f)
def cost(a):
    p,c,s,k=a; va,vb=PH[p]; d=(vb-va)*k
    if s+d>7.5: return 9,p,c,s,k
    A,ea=feat(AU[V][int(va*16000):int(vb*16000)]); B,eb=feat(AU[c][int(s*16000):int((s+d)*16000)])
    z=lambda C,e:np.c_[(C-C[e>-35].mean(0))/(C[e>-35].std(0)+1e-6),np.clip(e,-45,0)/4]; A,B=z(A,ea)[::2],z(B,eb)[::2]; D=np.sqrt(((A[:,None]-B[None])**2).sum(2)); n,m=D.shape; Dl=D.tolist(); G=[[1e9]*(m+1) for _ in range(n+1)]; G[0][0]=0
    for i in range(1,n+1):
        g,h,q=G[i-1],G[i],Dl[i-1]
        for j in range(1,m+1): h[j]=min(g[j-1],g[j]+.6,h[j-1]+.6)+q[j-1]
    return G[n][m]/max(n,m),p,c,s,k
if __name__=='__main__':
    J=[(p,c,round(float(s),2),k) for p in PH for c in CL for s in np.arange(0,6.6,.15) for k in(1.,1.25)]
    with ProcessPoolExecutor(8,initializer=init) as ex: R=sorted(ex.map(cost,J,chunksize=16))
    for p in PH: print(p,[(round(a,2),c[:3],s,k) for a,q,c,s,k in R if q==p][:7])
