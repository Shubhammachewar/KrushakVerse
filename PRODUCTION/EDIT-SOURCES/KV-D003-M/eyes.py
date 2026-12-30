# eyes enlarged from the picture without graphics; window follows the face
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw
o,n0,n1,step,x0,y0,x1,y1,w,h,cw,cols=sys.argv[1],*map(int,sys.argv[2:13]); src='base.mp4'
p=subprocess.Popen(['ffmpeg','-v','quiet','-ss',f'{max(n0/24-.004,0):.4f}','-i',src,'-frames:v',str(n1-n0),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); ch=cw*h//w; C=[]
for i in range(n1-n0):
    a=np.frombuffer(p.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3)
    if i%step: continue
    u=i/(n1-n0); x,y=int(x0+(x1-x0)*u),int(y0+(y1-y0)*u); im=Image.fromarray(a[max(y-h//2,0):y+h//2,max(x-w//2,0):x+w//2]).resize((cw,ch),Image.LANCZOS); ImageDraw.Draw(im).text((2,0),str(n0+i),fill=(255,255,0)); C.append(im)
S=Image.new('RGB',(cols*cw,-(-len(C)//cols)*ch))
for i,c in enumerate(C): S.paste(c,(i%cols*cw,i//cols*ch))
S.save(o,quality=90)
