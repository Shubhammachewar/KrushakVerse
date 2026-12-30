# s4a: Laxman's eyes are scrambled for a few frames around a blink; put his own clean eyes from the nearest good frames there
import subprocess,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,map_coordinates
from trk import load,lum
r=load('s4a_raw.mp4'); v=r.copy(); L=[gaussian_filter(lum(a[440:560,190:330]),.8) for a in r[130:150]]
E={135:((238,522),(287,532)),145:((213,501),(261,506))}   # eye centres in the good frames
def shift(ref,f,c):  # follow the eyebrow above the eye, sub-pixel, at a slight rotation-free match
    x,y=c[0]-190,c[1]-440; A=L[ref-130][y-21:y-4,x-17:x+18]; best=[]
    for dy in range(-16,17):
        for dx in range(-16,17):
            yy,xx=y-21+dy,x-17+dx
            if yy<0 or xx<0 or yy+17>120 or xx+35>140: continue
            B=L[f-130][yy:yy+17,xx:xx+35]; best.append((np.corrcoef(A.ravel(),B.ravel())[0,1],dx,dy))
    return max(best)
yy,xx=np.mgrid[0:1280,0:720].astype(np.float32)
for f,ref,bl in((136,135,.3),(137,135,.4),(138,135,.8),(142,145,.7),(143,145,.4),(144,145,.0)):
    a=v[f].astype(np.float32); src=r[ref].astype(np.float32)
    if bl: src=np.stack([gaussian_filter(src[...,i],bl) for i in range(3)],-1)
    for c in E[ref]:
        q,dx,dy=shift(ref,f,c); print(f,ref,c,'match %.2f'%q,dx,dy); s=np.roll(src,(dy,dx),(0,1)); cx,cy=c[0]+dx,c[1]+dy
        m=np.clip((1-np.hypot((xx-cx)/18,(yy-cy)/10))/.35,0,1)[...,None]
        w=m[...,0]>0; ring=(np.hypot((xx-cx)/18,(yy-cy)/10)<1.1)&(np.hypot((xx-cx)/18,(yy-cy)/10)>.85); s=s+(a[ring].mean(0)-s[ring].mean(0)); a=a*(1-m)+s*m
    v[f]=(a+.5).clip(0,255)
o=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 24 -i - -i s4a_raw.mp4 -map 0:v -map 1:a -c:a copy -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -c:v libx264 -crf 8 -preset veryfast s4a.mp4'.split(),stdin=subprocess.PIPE); o.stdin.write(v.tobytes()); o.stdin.close(); assert o.wait()==0
S=Image.new('RGB',(4*560,3*400))
for i,f in enumerate(range(134,146)): im=Image.fromarray(v[f][470:560,190:316]).resize((560,400),Image.LANCZOS); ImageDraw.Draw(im).text((3,1),str(f),fill=(255,255,0)); S.paste(im,(i%4*560,i//4*400))
S.save('b1.jpg',quality=92)
