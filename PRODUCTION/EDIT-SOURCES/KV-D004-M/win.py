# where in s4a does Laxman's own speech best match the first phrase?
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from dtw import *
def cost(a):
    s,d=a; A,ea=feat(rd('v6.wav',.01,1.27)); B,eb=feat(rd('s4a.mp4',s,s+d)); z=lambda C,e:np.c_[(C-C[e>-35].mean(0))/(C[e>-35].std(0)+1e-6),np.clip(e,-45,0)/3]; P=dtw('v6.wav',.01,1.27,'s4a.mp4',s,s+d); A,B=z(A,ea),z(B,eb)
    i=np.clip(((P[:,0]-.01)*100).astype(int)-1,0,len(A)-1); j=np.clip(((P[:,1]-s)*100).astype(int)-1,0,len(B)-1); return float(np.linalg.norm(A[i]-B[j],axis=1).mean()),s,d
if __name__=='__main__':
    with ProcessPoolExecutor(8) as ex: R=sorted(ex.map(cost,[(round(s,2),d) for s in np.arange(2.2,5.2,.1) for d in(1.2,1.4)]))
    print(R[:8])
