import subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
W,H=270,480
def part(a):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t','5.5','-i','f1.mp4','-vf','format=gray','-f','rawvideo','-'],capture_output=True).stdout
    f=np.frombuffer(p,np.uint8).reshape(-1,1920,1080); out=[]
    for i,x in enumerate(f):
        e=[x[0].mean(),x[-1].mean(),x[:,0].mean(),x[:,-1].mean()]; q=[x[12].mean(),x[-13].mean(),x[:,12].mean(),x[:,-13].mean()]
        out.append((round(a*24)+i,[round(float(b-c),1) for b,c in zip(e,q)],x[::4,::4].astype(np.int16)))
    return out
with ThreadPoolExecutor(8) as ex: r=[y for z in ex.map(part,[i*5.5 for i in range(8)]) for y in z]
print('frames',len(r))
bad=[(n,d) for n,d,_ in r if min(d)<-25]; print('dark edge frames',len(bad),bad[:12])
rep=[r[i][0] for i in range(1,len(r)) if np.abs(r[i][2]-r[i-1][2]).mean()<.05]; print('repeated frames',len(rep),rep[:40])
