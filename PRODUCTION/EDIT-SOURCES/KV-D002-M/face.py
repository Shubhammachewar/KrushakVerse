# Enlarged faces from the reel without graphics, every 3rd frame. python face.py name n0 n1 step x y w  (centre and width in reel pixels)
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw
k,n0,n1,st,x,y,w=sys.argv[1],*map(int,sys.argv[2:8]); src=sys.argv[8] if len(sys.argv)>8 else 'base.mp4'
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(max(n0-.5,0)/24),'-i',src,'-frames:v',str(n1-n0),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,1920,1080,3)[::st]
C=12; s=212; h=int(w*.62); R=(len(v)+C-1)//C; S=Image.new('RGB',(C*s,R*int(s*.62)))
for i,a in enumerate(v): im=Image.fromarray(a).crop((x-w//2,y-h//2,x-w//2+w,y-h//2+h)).resize((s,int(s*.62)),Image.LANCZOS); ImageDraw.Draw(im).text((3,1),str(n0+i*st),fill=(255,255,0)); S.paste(im,(i%C*s,i//C*int(s*.62)))
S.save('f_'+k+'.jpg',quality=93)
