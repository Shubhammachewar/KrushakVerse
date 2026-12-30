# Paint out the invented bucket in s3a: background from frame 0 (follows the slow pull-back), trousers from beside it.
import subprocess,numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter,gaussian_filter1d
from skimage.draw import polygon,line as skline
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','s3a.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,1280,720,3).copy()
X1,Y0,Y1=330,660,1120
# frame: rim x0,x1,y0,y1 ; bottom x0,x1,y ; hand x,y (where the handle leaves the fist)
K={3:(150,204,728,800,160,204,806,185,738),6:(122,206,712,802,150,206,812,178,728),9:(107,200,715,800,120,190,828,166,722),14:(88,190,735,805,115,172,855,144,735),19:(68,175,757,818,92,158,890,124,745),24:(52,168,783,820,78,135,914,118,745),29:(47,166,808,845,62,137,942,115,765),34:(43,175,818,845,70,148,960,117,765),39:(52,177,818,842,88,160,964,112,760),44:(40,175,838,872,82,158,1003,108,780),49:(18,170,865,920,45,132,1042,106,820),54:(5,158,866,935,30,122,1052,98,822),59:(5,158,866,935,25,122,1054,105,824),64:(15,170,875,922,45,137,1057,115,824),72:(35,188,873,922,78,170,1052,122,820),85:(25,175,868,930,55,150,1050,118,824),100:(38,188,868,930,62,158,1050,128,826),115:(50,197,872,925,78,170,1050,140,828),130:(52,200,868,925,80,172,1044,142,828),145:(58,203,866,925,85,174,1044,150,828),158:(75,216,870,925,108,197,1044,165,828),167:(82,224,870,925,108,202,1044,168,826)}
kf=np.array(sorted(K)); kv=np.array([K[i] for i in kf],float)
R=np.array([(0,0,0),(24,3,-4),(48,8,-9),(72,12,-14),(96,15,-19),(130,17,-23),(170,17,-21)],float)
P0=v[0].astype(np.float32); yy,xx=np.mgrid[Y0:Y1,0:X1].astype(np.float32)
edges=np.full((len(v),2,2),np.nan)
def hull(q,g):
    x0,x1,y0,y1,b0,b1,by=q[:7]; cx,cy,rx,ry=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2+g,(y1-y0)/2+g; a=np.linspace(np.pi,2*np.pi,24)
    px=np.r_[cx+rx*np.cos(a),b1+g,b0-g]; py=np.r_[cy+ry*np.sin(a),by+g,by+g]; m=np.zeros((Y1-Y0,X1),np.float32); r,c=polygon(py-Y0,px,m.shape); m[r,c]=1
    e=((xx-cx)/rx)**2+((yy-cy)/ry)**2<1; m[e]=1; return m
Q=[np.array([np.interp(n,kf,kv[:,j]) for j in range(9)]) for n in range(168)]
e_n=[0,14,20,28,36,44,54,62,70,85,100,120,140,156,167]; N=np.arange(168)
E0=gaussian_filter1d(np.interp(N,e_n,[199,199,182,176,186,170,150,147,156,153,159,161,164,173,176]),1.5)
E1=gaussian_filter1d(np.interp(N,e_n,[201,200,191,186,189,171,169,171,173,169,171,173,176,176,178]),1.5)
patch=None
for n in range(1,168):
    q=Q[n]; f=v[n,Y0:Y1,:X1].astype(np.float32)
    k=np.clip((n-1)/2,0,1); 
    m=hull(q,11); hx,hy=q[7],q[8]; cx=(q[0]+q[1])/2
    # handle: fist to both sides of the rim
    for tx,wd in ((cx,10),(q[0]+18,8),(q[1]-14,12)):
        for t in np.linspace(0,1,40):
            bow=18*np.sin(np.pi*t)*(1 if tx>hx else -1)*(abs(tx-hx)>25); x=hx+(tx-hx)*t+bow; y=hy+4+(q[2]+10-hy)*t; m[(xx-x)**2+(yy-y)**2<wd**2]=1
    fist=(yy<hy+1)&(f[...,0]>f[...,1]+14)&(np.abs(xx-hx)<34); m[fist]=0
    a=gaussian_filter(m,2.0); a=np.clip(a*1.6-.3,0,1)*k; a[fist]=0
    s=(yy-480)/350; r0,r1=np.interp(n,R[:,0],R[:,1]),np.interp(n,R[:,0],R[:,2]); sy,sx=yy+r0*s,xx+r1*s; lim=np.where(sy<752,158,193); sx=np.where(sx>lim,2*lim-sx,sx)
    bg=np.stack([map_coordinates(P0[...,c],[sy,sx],order=1,mode='nearest') for c in range(3)],-1)
    ring=(gaussian_filter(m,7)>.06)&(a<.01)&(xx<E0[n]-10)&(yy>hy+8); 
    if ring.sum()>400: bg*=np.clip(f[ring].mean(0)/np.maximum(bg[ring].mean(0),1),.85,1.18)
    ty0,ty1=q[2]-26,q[6]+16; ed=E0[n]+(E1[n]-E0[n])*np.clip((yy-ty0)/(ty1-ty0),0,1); me=q[1]+15; lr=ed+60; g=np.clip((lr-me)/np.maximum(me-ed,1),.25,1)
    if n<=92: sx2=np.where(xx<me,me+(me-xx)*g,xx); src=f; sy2=yy-Y0
    else: sx2=xx-(E0[n]-E0[92]+E1[n]-E1[92])/2; src=patch; sy2=yy-Y0
    tr=np.stack([map_coordinates(src[...,c],[sy2,np.clip(sx2,0,X1-1)],order=1,mode='nearest') for c in range(3)],-1); shade=(.82+.18*np.clip((xx-ed)/22,0,1))[...,None] if n<=92 else 1
    t=np.clip((xx-ed)/3+.5,0,1)[...,None]; fill=bg*(1-t)+tr*shade*t
    v[n,Y0:Y1,:X1]=np.clip(f*(1-a[...,None])+fill*a[...,None],0,255).astype(np.uint8)
    if n==92: patch=v[n,Y0:Y1,:X1].astype(np.float32)
np.save('s3a_clean.npy',v[:168])
from PIL import Image
F=[3,6,9,14,20,28,36,44,54,62,70,85,100,120,140,156]; W=Image.new('RGB',(8*250,2*445))
for i,n in enumerate(F): W.paste(Image.fromarray(v[n,213:1280,120:720]).resize((250,444)),((i%8)*250,(i//8)*445))
W.save('clean.jpg',quality=93)
W=Image.new('RGB',(8*250,2*380))
for i,n in enumerate(F): W.paste(Image.fromarray(v[n,720:1100,100:350]),((i%8)*250,(i//8)*380))
W.save('clean2.jpg',quality=93)
