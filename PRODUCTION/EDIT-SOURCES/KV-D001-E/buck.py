import subprocess,numpy as np,json
from scipy.ndimage import label,binary_opening,binary_closing
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','s3a.mp4','-vf','crop=230:660:0:620','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,660,230,3).astype(np.int16); np.save('s3a_left.npy',v.astype(np.uint8)); out=[]
for n,f in enumerate(v):
    r,g,b=f[...,0],f[...,1],f[...,2]; mx=f.max(2); mn=f.min(2); m=(mx-mn<46)&(mx>78)&(g-r<14)&(r-g<26); m=binary_opening(m,np.ones((5,5))); m=binary_closing(m,np.ones((7,7))); L,k=label(m)
    if not k: out.append(None); continue
    c=np.bincount(L.ravel())[1:]; best=None
    for i in np.argsort(-c)[:4]:
        y,x=np.nonzero(L==i+1); 
        if c[i]>900 and x.mean()<185: best=(int(x.min()),int(x.max()),int(y.min())+620,int(y.max())+620,int(c[i])); break
    out.append(best)
json.dump(out,open('buck.json','w'))
for n in list(range(0,40,3))+list(range(40,192,10)): print(n,out[n])
