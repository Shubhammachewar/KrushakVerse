import subprocess,sys
from PIL import Image,ImageDraw
for n in sys.argv[1:]:
    S=Image.new('RGB',(8*300,2*533))
    b=subprocess.run(['ffmpeg','-v','error','-i',f'q_{n}.mp4','-vf','select=not(mod(n\\,12)),scale=300:533','-fps_mode','vfr','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; z=300*533*3
    for i in range(len(b)//z):
        S.paste(Image.frombytes('RGB',(300,533),b[i*z:(i+1)*z]),(i%8*300,i//8*533)); ImageDraw.Draw(S).text((i%8*300+4,i//8*533+4),f'{n} {i*.5:.1f}',fill='yellow')
    S.save(f'K_{n}.jpg',quality=88)
