# what changed between first and second draft, outside the eyes?
import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
def rd(f,i): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(i*4.6),'-i',f,'-t','4.6','-vf','scale=270:480,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,480,270).astype(np.int16)
with ThreadPoolExecutor(8) as ex: J=[(ex.submit(rd,'m2.mp4',i),ex.submit(rd,'m3.mp4',i)) for i in range(8)]; a,b=(np.concatenate([j[k].result() for j in J]) for k in(0,1))
d=np.abs(a-b); print('frames',len(a),len(b)); m=d.mean((1,2)); print('mean change per part of reel',{k:round(float(m[p:q].mean()),2) for k,(p,q) in dict(before=(0,340),d=(348,467),e=(467,533),f=(533,638),g=(638,790),card=(800,876)).items()})
big=d>30; ys=[(n,int(big[n].sum())) for n in range(len(a)) if big[n].sum()>60]; print('frames with larger changes',[y[0] for y in ys][:60],len(ys))
for p,q in((348,467),(533,638),(638,790)): yy,xx=np.where(big[p:q].any(0)); print((p,q),'changed box in reel pixels x',xx.min()*4,xx.max()*4,'y',yy.min()*4,yy.max()*4) if len(xx) else print((p,q),'none')
