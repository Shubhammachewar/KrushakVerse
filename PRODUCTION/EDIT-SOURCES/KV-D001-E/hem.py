# n3a: turn the over-yellow sunlit hem of Sagar's shirt back to sunlit green. Only the colour balance changes, folds stay.
exec(open('fc.py').read())
from scipy import ndimage as nd
o=load('n3a.mp4'); v=o.copy(); q=190/215
# frame: x0,x1,y0,y1 of the patch, in the k2 sheet's cell coordinates
K={33:(100,160,72,176),38:(100,160,72,176),42:(103,162,80,176),46:(100,163,66,180),50:(95,168,72,184),54:(86,158,72,190),58:(74,154,70,194),62:(68,154,80,204),66:(68,160,88,208),69:(82,174,90,216),71:(98,180,95,222),73:(105,186,78,226),75:(60,190,90,226),77:(60,186,105,228),79:(60,174,130,228),82:(60,150,138,230),85:(50,134,132,230),88:(40,122,115,228),91:(40,126,100,226),94:(45,150,96,224),97:(50,165,92,222),100:(50,170,92,222),104:(50,185,90,222),112:(50,185,90,222)}
ks=np.array(sorted(K)); kv=np.array([K[k] for k in ks],float)
s=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
masks=[]
for n in range(33,113):
    x0,x1,y0,y1=[np.interp(n,ks,kv[:,i])*q for i in range(4)]; x0+=180;x1+=180;y0+=560;y1+=560
    c=v[n].astype(np.float32); g=nd.gaussian_filter(c,(1.2,1.2,0)); r_,g_,b_=g[...,0],g[...,1],g[...,2]; l=(r_+g_+b_)/3+1
    rg,gb=(r_-g_)/l,(g_-b_)/l                       # sunlit cloth: rg about .05-.2, gb about .3-.6
    m=s(gb,.10,.20)*s(rg,-.07,-.02)*(1-s(rg,.24,.31))*s(l,55,75)
    yy,xx=np.mgrid[0:1280,0:720]; box=s(xx,x0-3,x0+3)*(1-s(xx,x1-3,x1+3))*s(yy,y0-3,y0+3)*(1-s(yy,y1-3,y1+3)); m=m*box
    core=nd.binary_opening(m>.4,iterations=2); L,k=nd.label(core); 
    if k: sz=nd.sum(core,L,range(1,k+1)); keep=np.isin(L,[i+1 for i,z in enumerate(sz) if z>90]); m=m*nd.gaussian_filter(nd.binary_dilation(keep,iterations=4).astype(np.float32),1.5)
    else: m=m*0
    masks.append(nd.gaussian_filter(nd.grey_closing(m,(7,7)),1.2))
A=nd.gaussian_filter1d(np.array(masks),.6,axis=0)[...,None]*.92
for i,n in enumerate(range(33,113)): c=v[n].astype(np.float32); Y=(c@np.array([.30,.59,.11],np.float32))[...,None]; T=np.minimum(Y*.86,175)*np.array([1.02,1.03,.79],np.float32); v[n]=(c*(1-A[i])+T*A[i]).clip(0,255).astype(np.uint8)
np.save('n3a_fix.npy',v[:140]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-c:v','libx264','-crf','8','-preset','veryfast','n3a_fix.mp4'],stdin=subprocess.PIPE); p.communicate(v.tobytes()); print('saved',p.returncode)
fr=[34,42,46,54,62,69,73,77,82,88,94,98]; sheet(v,(170,560,190,200),fr,12,'m1.jpg',165); sheet(o,(170,560,190,200),fr,12,'m0.jpg',165)
a,b=Image.open('m0.jpg'),Image.open('m1.jpg'); im=Image.new('RGB',(a.width,a.height*2)); im.paste(a,(0,0)); im.paste(b,(0,a.height)); im.save('m.jpg',quality=93)
