# consecutive frames of the finished reel, eyes enlarged
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw
o,n0,n1,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:8]); W,H=(w//2)*2,(h//2)*2
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{max(n0/24-.004,0):.4f}','-i','m3.mp4','-frames:v',str(n1-n0),'-vf',f'crop={W}:{H}:{x-W//2}:{y-H//2}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,H,W,3)
s=300;t=s*H//W;S=Image.new('RGB',(8*s,(len(v)+7)//8*t))
for i,a in enumerate(v): im=Image.fromarray(a).resize((s,t),Image.LANCZOS); ImageDraw.Draw(im).text((2,0),str(n0+i),fill=(255,255,0)); S.paste(im,(i%8*s,i//8*t))
S.save(o,quality=92)
