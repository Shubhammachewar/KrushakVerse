# Eyes from an original clip, enlarged. python eye.py out clip f0 f1 step x y w h cols
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw
o,c=sys.argv[1:3]; f0,f1,st,x,y,w,h,C=map(int,sys.argv[3:11]); v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',c,'-vf',f'trim=start_frame={f0}:end_frame={f1}','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,1280,720,3)[::st]
s=2400//C; t=s*h//w; R=(len(v)+C-1)//C; S=Image.new('RGB',(C*s,R*t))
for i,a in enumerate(v): im=Image.fromarray(a).crop((x,y,x+w,y+h)).resize((s,t),Image.BICUBIC); ImageDraw.Draw(im).text((3,1),str(f0+i*st),fill=(255,255,0)); S.paste(im,(i%C*s,i//C*t))
S.save(o,quality=93)
