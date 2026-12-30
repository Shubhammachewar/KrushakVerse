import subprocess
from PIL import Image,ImageDraw
def g(f,n0,n1,step,crop,size):
    vf=f"trim=start_frame={n0}:end_frame={n1},select=not(mod(n\\,{step})),"+(f'crop={crop},' if crop else '')+f'scale={size[0]}:{size[1]}:flags=lanczos'
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',vf,'-fps_mode','vfr','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; z=size[0]*size[1]*3; return [Image.frombytes('RGB',size,b[i*z:(i+1)*z]) for i in range(len(b)//z)]
R=[g('s1a.mp4',3,11,1,'120:80:190:430',(280,187)),g('s1a.mp4',27,35,1,'120:80:190:440',(280,187)),g('s1a.mp4',100,108,1,'120:80:220:420',(280,187)),g('s2b.mp4',0,88,11,'',(280,498)),g('s2b.mp4',88,190,13,'',(280,498))]
S=Image.new('RGB',(2240,sum(r[0].height for r in R))); y=0
for r in R:
    for i,im in enumerate(r[:8]): S.paste(im,(i*280,y))
    y+=r[0].height
S.save('st.jpg',quality=90)
