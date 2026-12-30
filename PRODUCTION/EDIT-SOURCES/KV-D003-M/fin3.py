import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
def rd(i): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(i*4.6),'-i','ov.mp4','-t','4.6','-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,480,270).astype(np.int16)
with ThreadPoolExecutor(8) as ex: a=np.concatenate(list(ex.map(rd,range(11))))
d=np.abs(np.diff(a,axis=0)).mean((1,2)); st=np.where(d<.12)[0]; print('frames read',len(a),'| still frames',len(st),'before end card',[round(float(i)/24,2) for i in st if i<1029])
e=[a[:,:3].mean((1,2)),a[:,-3:].mean((1,2)),a[:,:,:3].mean((1,2)),a[:,:,-3:].mean((1,2))]; print('darkest edges (top, bottom, left, right)',[int(x[:1029].min()) for x in e]); print('hard cuts at',[round((i+1)/24,2) for i in np.where(d>18)[0]])
