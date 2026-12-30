# Raju's upper lip and mouth corner get their natural colour back in frames 33-59 of the retake.
import numpy as np,os,shutil,subprocess
from PIL import Image
from scipy.ndimage import gaussian_filter
K={34:[(236,552),(242,550),(248,549.3),(254,549.5),(259,551)],36:[(231,552),(237,550.5),(244,550.3),(250,551),(255,553)],38:[(230,554),(237,552),(243,551),(249,551),(254,554)],40:[(232,555),(238,552.5),(244,551.5),(250,552),(255,554)],42:[(235,555),(241,552.5),(247,551),(252,551.5),(256,554)],44:[(237,555),(243,552.5),(249,551.5),(254,552),(258,554)],46:[(240,555),(246,552.5),(252,551.5),(258,552),(262,554)],48:[(244,554.5),(250,553),(256,552),(261,552),(265,554)],50:[(248,555),(253,553.5),(259,552.5),(264,552),(269,553)],52:[(249.5,554),(256,553),(261,552),(266,552),(271,553)],54:[(250,553.5),(256,552.5),(262,551.5),(267,551),(271,552.5)],56:[(251.5,552),(257,550.5),(262,550),(267,549.5),(271,550.5)],58:[(252,550),(257,549),(263,547.5),(267,547),(271,548)]}
ks=sorted(K); Z=np.array([K[k] for k in ks],float); os.makedirs('g',exist_ok=True)
Y0,Y1,X0,X1=520,580,215,290; yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(float); Lw=np.array([.3,.59,.11])
for n in range(1,193):
    s=f'{n:03d}.png'
    if not 33<=n<=59: shutil.copy('f/'+s,'g/'+s); continue
    p=np.array([[np.interp(n,ks,Z[:,i,j]) for j in(0,1)] for i in range(5)])
    im=np.asarray(Image.open('f/'+s).convert('RGB'),float).copy(); a=im[Y0:Y1,X0:X1]
    d=np.full(yy.shape,99.)
    for q,r in zip(p,p[1:]):
        v=r-q; t=np.clip(((xx-q[0])*v[0]+(yy-q[1])*v[1])/(v@v),0,1); d=np.minimum(d,np.hypot(xx-q[0]-t*v[0],yy-q[1]-t*v[1]))
    m=np.exp(-(np.maximum(d-1.2,0)/1.5)**2)
    # skin colour just above the lip, varying along the mouth
    c=[]
    for x,y in p: b=a[int(y-6-Y0):int(y-3-Y0),int(x-2-X0):int(x+3-X0)].reshape(-1,3); c.append(np.median(b,0))
    c=np.array(c); skin=np.stack([np.interp(xx,p[:,0],c[:,i]) for i in range(3)],-1)
    side=np.clip((xx-p[0,0]-3)/8,0,1)[...,None]         # 0 at the corner (skin), 1 along the lip (lip colour)
    T=skin*((1-side)*.88+side*np.array([.86,.74,.76]))
    dark=np.clip((T@Lw-a@Lw)/(T@Lw)*2.2,0,1); ease=min(1,(n-32)/3,(60-n)/3)
    w=(gaussian_filter(m*dark,.5)*.82*ease)[...,None]; im[Y0:Y1,X0:X1]=a*(1-w)+T*w
    Image.fromarray((im+.5).clip(0,255).astype(np.uint8)).save('g/'+s)
subprocess.run('ffmpeg -v error -y -framerate 24 -i g/%03d.png -i s1a_src.mp4 -map 0:v -map 1:a -c:v libx264 -crf 6 -preset veryfast -pix_fmt yuv420p -c:a copy s1a.mp4',shell=True,check=True)
