import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
o=sys.argv[1]; T=[float(x) for x in sys.argv[2:]]
f=lambda t:Image.frombytes('RGB',(360,640),subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','m1.mp4','-frames:v','1','-vf','scale=360:640','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
n=8; S=Image.new('RGB',(n*362,-(-len(T)//n)*642))
for i,(t,im) in enumerate(zip(T,ThreadPoolExecutor(8).map(f,T))): ImageDraw.Draw(im).text((4,626),f'{t:.2f}',fill=(255,255,0)); S.paste(im,(i%n*362,i//n*642))
S.save(o,quality=90)
