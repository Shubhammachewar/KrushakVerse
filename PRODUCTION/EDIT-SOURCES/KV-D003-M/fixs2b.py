# remove the pink forehead mark that is not in Ganesh's design: refill it from the skin around it
import subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,label,binary_dilation
from trk import load
v=load('s2b_raw.mp4').copy(); X0,X1,Y0,Y1=170,310,440,530; T=[]
K=np.array([(20,250,474),(30,253,476),(34,255,478),(38,247,483),(42,235,489),(46,229,491),(50,230,490),(54,234,491),(58,242,492),(62,252,495),(66,267,500),(70,279,497),(74,277,480),(78,284,476),(86,284,474)],float)
yy,xx=np.mgrid[Y0:Y1,X0:X1]
for n in range(26,87):
    p=v[n,Y0:Y1,X0:X1].astype(np.float32); R,G,B=p[...,0],p[...,1],p[...,2]; cx,cy=np.interp(n,K[:,0],K[:,1]),np.interp(n,K[:,0],K[:,2])
    D=np.hypot(xx-cx,yy-cy); L=np.maximum(p@np.array([.3,.59,.11],np.float32),1); body=(R>118)&(R-G>22)&(R-B>18)
    ring=body&(D>17)&(D<34)&(R>110)&(B-G<-14); c=np.median(p[ring]/L[ring][:,None],0) if ring.sum()>30 else c; assert np.isfinite(c).all(); pk=np.clip(((R-G)/L-(c[0]-c[1]))/.12,0,1)*body   # how much pinker than the skin around it
    a=np.clip((19-D)/5,0,1)*np.clip(gaussian_filter(np.maximum(pk,(B-G>-13)&(R-G>38)&(R>100)),1.0)*2.2,0,1)
    w=(body&(a<.15)&(R>110)).astype(np.float32); Ls=gaussian_filter(L*w,5)/(gaussian_filter(w,5)+1e-4); q=np.minimum(1,gaussian_filter(w,5)*8)*.5; L2=L*(1-q)+Ls*q
    v[n,Y0:Y1,X0:X1]=(p*(1-a[...,None])+(L2[...,None]*c)*a[...,None]).clip(0,255); T.append((n,round(float(a.sum()))))
print(T)
o=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 24 -i - -i s2b_raw.mp4 -map 0:v -map 1:a -c:a copy -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -c:v libx264 -crf 8 -preset veryfast s2b.mp4'.split(),stdin=subprocess.PIPE); o.stdin.write(v.tobytes()); o.stdin.close(); assert o.wait()==0
r=load('s2b_raw.mp4'); F=[22,28,31,34,37,41,46,52,57,62,66,69,72,76]; S=Image.new('RGB',(7*300,4*200))
for j,n in enumerate(F):
    for q,s in ((0,r),(1,v)): S.paste(Image.fromarray(s[n,430:530,160:310]).resize((300,200),3),(j%7*300,(j//7*2+q)*200))
S.save('tk2.jpg',quality=92)
