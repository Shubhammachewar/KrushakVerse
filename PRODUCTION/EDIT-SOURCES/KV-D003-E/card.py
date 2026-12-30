import subprocess,numpy as np
from PIL import Image
from tl import CARD
k,n0,n1=CARD; N=n1-n0+16; im=Image.open('C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/STORYBOARDS/KV-D003-E/s2b-keyframe.jpg').convert('RGB'); W,H=im.size; im=im.resize((W*2,H*2),Image.LANCZOS); W*=2; H*=2
o=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-vf','unsharp=5:5:.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','11','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'sh_{k}.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    u=i/(N-1); w=W*(1-.09*u); h=w*16/9; x=(W-w)*(.35+.25*u); y=(H-h)*.75; o.stdin.write(im.resize((1080,1920),Image.BICUBIC,box=(x,max(y,0),x+w,min(max(y,0)+h,H))).tobytes())
o.stdin.close(); assert o.wait()==0
