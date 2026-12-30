# s3b: Chacha Ji's hands stay on the cane (body held from frame REF, head stays live)
import numpy as np,os,shutil,subprocess
from PIL import Image,ImageDraw,ImageFilter
REF=98; A0,A1=13,96; s=420/330
P=lambda x,y:(30+x*s,460+y*s)
L=lambda n:np.asarray(Image.open(f'f3/{n:03d}.png').convert('RGB'),np.float32)
ref=L(REF); os.makedirs('g3',exist_ok=True)
for n in range(1,193):
    if not A0<n<REF: shutil.copy(f'f3/{n:03d}.png',f'g3/{n:03d}.png'); continue
    b=float(np.interp(n,[26,28,30],[230,246,253]))
    m=Image.new('L',(720,1280),0); d=ImageDraw.Draw(m)
    d.polygon([P(*q) for q in((-20,28),(108,28),(122,58),(150,68),(180,60),(196,28),(b,28),(b,128),(256,140),(256,235),(240,240),(240,670),(-20,670))],fill=255)
    k=np.asarray(m.filter(ImageFilter.GaussianBlur(2.5)),np.float32)[...,None]/255*min(1,(n-A0)/8)*min(1,(REF-n)/2)
    Image.fromarray((L(n)*(1-k)+ref*k+.5).clip(0,255).astype(np.uint8)).save(f'g3/{n:03d}.png')
subprocess.run('ffmpeg -v error -y -framerate 24 -i g3/%03d.png -i s3b.mp4 -map 0:v -map 1:a -c:v libx264 -crf 6 -preset veryfast -pix_fmt yuv420p -c:a copy s3bf.mp4',shell=True,check=True)
S=Image.new('RGB',(8*330,3*440))
for i,n in enumerate((19,21,22,23,24,25,26,27,28,29,30,31,33,36,42,50,58,66,74,80,84,90,95,98)):
    im=Image.open(f'g3/{n:03d}.png').crop((30,720,450,1280)).resize((330,440),3); ImageDraw.Draw(im).text((2,2),str(n),fill=(255,255,0)); S.paste(im,(i%8*330,i//8*440))
S.save('q4.jpg',quality=92)
