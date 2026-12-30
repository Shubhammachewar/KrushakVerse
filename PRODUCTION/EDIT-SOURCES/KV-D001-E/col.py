import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
def f(k): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','1','-i',k+'.mp4','-frames:v','1','-vf','scale=720:1280','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(1280,720,3).astype(float)
ks=['s1a','s1b','s2b','s3a','s3b','s4a','s4b']
for k,x in zip(ks,ThreadPoolExecutor(7).map(f,ks)): print(k,'sky',x[40:330,250:700].mean((0,1)).round(),'far field',x[480:520,130:210].mean((0,1)).round(),'paddy',x[700:760,20:110].mean((0,1)).round())
