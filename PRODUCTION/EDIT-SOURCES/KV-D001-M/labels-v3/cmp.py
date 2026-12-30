import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
def rd(a):
    f,s,n=a; return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',f,'-frames:v',str(n),'-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,480,270).astype(np.int16)
J=[(f,i*5,120) for f in('old.mp4','m3.mp4') for i in range(8)]
with ThreadPoolExecutor(8) as ex: R=list(ex.map(rd,J))
a,b=np.concatenate(R[:8]),np.concatenate(R[8:]); print('frames',len(a),len(b)); d=np.abs(a-b).reshape(len(a),-1); m=(d>12).mean(1); bad=[i for i in range(len(a)) if m[i]>.0008]
run=[]; 
for i in bad:
    if run and i-run[-1][1]<=2: run[-1][1]=i
    else: run.append([i,i])
print('changed parts (s):',[(round(x/24,2),round(y/24,2)) for x,y in run]); print('largest average change elsewhere',round(float(np.delete(d.mean(1),bad).max()),3))
