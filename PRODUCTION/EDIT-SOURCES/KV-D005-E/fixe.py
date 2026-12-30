# Raju's fast head turn (source frames 24-31): Veo smeared the pupils away; put a soft dark iris back
import subprocess,numpy as np
from trk import load
v=load('s1a_raw.mp4').copy(); yy,xx=np.mgrid[0:1280,0:720].astype(np.float32); K=2.927
near={24:(161,170),25:(158,182),26:(152,199),27:(139,209),28:(127,215),29:(110,216),30:(95,209),31:(84,196)}; far={24:(58,187),25:(51,197),26:(40,207)}
for D,r,g in((near,2.5,.86),(far,1.9,.6)):
    for n,(x,y) in D.items():
        x,y=470+x/K,620+y/K; d=np.hypot(xx-x,(yy-y)/.95); m=(g*np.clip((r+.9-d)/1.8,0,1))[...,None]; m=m[int(y)-8:int(y)+9,int(x)-8:int(x)+9]; s=np.s_[int(y)-8:int(y)+9,int(x)-8:int(x)+9]
        v[n][s]=(v[n][s]*(1-m)+np.array([40,26,22])*m+.5).astype(np.uint8)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-i','s1a_raw.mp4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv444p','-c:v','libx264','-crf','5','-preset','veryfast','-colorspace','smpte170m','-color_primaries','smpte170m','-color_trc','smpte170m','-c:a','copy','s1a.mp4'],stdin=subprocess.PIPE); p.stdin.write(v.tobytes()); p.stdin.close(); print(p.wait())
