import subprocess,sys,numpy as np
from PIL import Image,ImageFilter
from tl import S,END,NF,CARD; S[CARD[0]]=('',)+CARD[1:]
W,Hh=1080,1920; H=8
ss=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32); keep=1-.95*np.exp(-(np.maximum(np.abs(xx-1005)-75,0)**2+np.maximum(np.abs(yy-1875)-35,0)**2)/(2*30**2)); keep=keep[...,None].astype(np.float32)
def blur(a,r): im=Image.fromarray(a.clip(0,255).astype(np.uint8)); return np.asarray(im.resize((W//4,Hh//4),Image.BOX).filter(ImageFilter.GaussianBlur(r/4)).resize((W,Hh),Image.BICUBIC),np.float32)
def endbg(a,n):
    e=ss((n-END*24)/15)
    if e<=0: return a
    a=np.asarray(a,np.float32); b=blur(a,30); k=e*keep; a=a*(1-k)+b*k; d=.74*e*(.45+.55*keep); return a*(1-d)+np.array([12,44,30],np.float32)*d
k,n0,n1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
p=subprocess.Popen(['ffmpeg','-v','quiet','-i','sh_'+k+'.mp4','-vf',f'trim=start_frame={n0-S[k][1]+H}:end_frame={n1-S[k][1]+H},scale=in_color_matrix=bt709,format=rgb24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE)
o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','veryfast','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'seg{n0:04d}.mp4'],stdin=subprocess.PIPE)
for n in range(n0,n1): a=np.frombuffer(p.stdout.read(W*Hh*3),np.uint8).reshape(Hh,W,3); o.stdin.write((np.asarray(endbg(a,n),np.float32)+.5).clip(0,255).astype(np.uint8).tobytes())
o.stdin.close(); assert o.wait()==0
