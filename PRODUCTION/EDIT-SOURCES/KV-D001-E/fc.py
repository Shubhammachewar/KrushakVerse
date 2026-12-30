import subprocess,numpy as np,sys
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,1280,720,3)
def sheet(v,box,frs,cols,out,w=220):
    x,y,s,h=box; hh=round(w*h/s); im=Image.new('RGB',(cols*w,-(-len(frs)//cols)*hh)); d=ImageDraw.Draw(im)
    for i,n in enumerate(frs):
        p=(i%cols*w,i//cols*hh); im.paste(Image.fromarray(v[n]).resize((w,hh),Image.LANCZOS,box=(x,y,x+s,y+h)),p); d.rectangle((p[0],p[1],p[0]+44,p[1]+12),fill=(0,0,0)); d.text((p[0]+2,p[1]),f'{n/24:.2f}',fill=(255,255,255))
    im.save(out,quality=92)
a,b=load('n2a.mp4'),load('n3a.mp4'); print(a.shape,b.shape)
sheet(a,(130,470,180,170),list(range(0,152,4)),10,'f1.jpg',200)
sheet(b,(330,430,250,250),list(range(0,60,2)),10,'f2.jpg',200)
sheet(b,(150,380,430,270),list(range(58,190,4)),7,'f3.jpg',285)
