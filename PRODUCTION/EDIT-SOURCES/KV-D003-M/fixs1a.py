# shot s1a: irises smear to grey while the face moves fast. Darken and warm the irises only; lids and everything else stay.
import subprocess,numpy as np
from PIL import Image
from trk import load
E={21:((365.3,436),(415.6,435.3),4.0,3.9,.75),22:((361.2,448.3),(411,446),4.0,3.9,.75),23:((354.7,454.8),(405,453),3.8,3.8,.5),
151:((354,411),(405.4,408.6),4.0,3.0,.8),152:((348,419),(399.3,414),4.0,2.7,.8),153:((341.8,424.4),(395,422),3.8,2.5,.75),154:((336.2,431),(389.4,429.3),3.8,2.3,.6)}
r=load('s1a_raw.mp4'); v=r.copy(); yy,xx=np.mgrid[0:1280,0:720][0][380:480].astype(np.float32),np.mgrid[0:1280,0:720][1][380:480].astype(np.float32); k=np.array([.42,.31,.27],np.float32)
for f,(a,b,rx,ry,s) in E.items():
    p=v[f][380:480].astype(np.float32)
    for x,y in (a,b): m=(s/(1+np.exp(np.minimum((np.hypot((xx-x)/rx,(yy-y)/ry)-1)/.17,50))))[...,None]; p=p*(1-m)+p*k*m
    v[f][380:480]=(p+.5).clip(0,255)
o=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 24 -i - -i s1a_raw.mp4 -map 0:v -map 1:a -c:a copy -vf scale=out_color_matrix=bt709,format=yuv420p -colorspace bt709 -c:v libx264 -crf 8 -preset veryfast s1a.mp4'.split(),stdin=subprocess.PIPE); o.stdin.write(v.tobytes()); o.stdin.close(); assert o.wait()==0
S=Image.new('RGB',(7*320,2*180))
for i,f in enumerate(E):
    x,y=int((E[f][0][0]+E[f][1][0])/2),int(E[f][0][1])
    for j,q in ((0,r),(1,v)): S.paste(Image.fromarray(q[f][y-35:y+37,x-64:x+64]).resize((320,180),3),(i*320,j*180))
S.save('N6.jpg',quality=93)
