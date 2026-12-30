# s4a: paint out the garbled letters on the well (still camera, so clean stones come from earlier frames) and turn the white dhoti into Ganesh's olive trousers
import subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from trk import load
r=load('s4a_raw.mp4'); v=r.copy(); ref=r[74:83].astype(np.float32).mean(0)
m=np.zeros((1280,720),np.float32); m[1032:1126,540:662]=1; m=gaussian_filter(m,4)[...,None]
yy,xx=np.mgrid[0:1280,0:720].astype(np.float32); box=np.clip((xx-133)/2,0,1)*np.clip((402-xx)/2,0,1)*(yy>1192)
for f in range(44,192):
    a=v[f].astype(np.float32)
    if 83<=f<=143: a=a*(1-m)+ref*m
    R,G,B=a[1190:].transpose(2,0,1); L=.299*R+.587*G+.114*B
    k=box[1190:]*np.clip((72-(R-B))/16,0,1)*np.clip((L-78)/22,0,1); k=gaussian_filter(k,.7)*min(1,(f-43)/4); q=np.clip(L/205,0,1.15)**1.25; n=np.stack([112*q,98*q,70*q],-1)
    a[1190:]=a[1190:]*(1-k[...,None])+n*k[...,None]; v[f]=(a+.5).clip(0,255)
o=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 24 -i - -i s4a_raw.mp4 -map 0:v -map 1:a -c:a copy -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -c:v libx264 -crf 8 -preset veryfast s4a.mp4'.split(),stdin=subprocess.PIPE); o.stdin.write(v.tobytes()); o.stdin.close(); assert o.wait()==0
S=Image.new('RGB',(6*330,587))
for i,f in enumerate((52,88,96,115,136,150)): S.paste(Image.fromarray(v[f]).resize((330,587)),(i*330,0))
S.save('FX.jpg',quality=93)
