# colour the stray red streak between Chacha Ji's brows back to skin; nothing outside the brow box changes
import sys,subprocess,numpy as np
from scipy.ndimage import gaussian_filter
from trk import load
c,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6]); v=load(c+'_raw.mp4').copy(); mx=[]
yy,xx=np.mgrid[y0:y1,x0:x1]; ed=np.clip(np.minimum.reduce([xx-x0,x1-xx,yy-y0,y1-yy])/8,0,1)
z=v[::8,y0:y1,x0:x1].reshape(-1,3).astype(np.float32); d=z[:,0]-z[:,1]; z=z[(d>40)&(d<57)&(z[:,0]>110)&(z[:,2]<z[:,1]*.85)]; SK=np.median(z,0); SK=SK/(SK@np.array([.299,.587,.114],np.float32)); SK=np.array([1.345,.89,.67] if c=='s3a' else [1.36,.88,.70]); print('skin',np.round(SK,2),len(z))
for i in range(len(v)):
    a=v[i][y0:y1,x0:x1].astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]; s=np.clip((R-G-58)/14,0,1)*np.clip((B/(G+1)-.66)/.08,0,1)*(R>85); m=np.clip(gaussian_filter(s,1.5)*1.7,0,1)*ed
    Y=.299*R+.587*G+.114*B; t=np.clip(Y,0,190)[...,None]*1.12*SK; v[i][y0:y1,x0:x1]=np.clip(a*(1-m[...,None])+t*m[...,None]+.5,0,255); mx.append(int((s>.5).sum()))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-i',c+'_raw.mp4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv444p','-c:v','libx264','-crf','5','-preset','veryfast','-colorspace','smpte170m','-color_primaries','smpte170m','-color_trc','smpte170m','-c:a','copy',c+'.mp4'],stdin=subprocess.PIPE); p.stdin.write(v.tobytes()); p.stdin.close(); print(c,p.wait(),'pixels per frame',mx[::12])
