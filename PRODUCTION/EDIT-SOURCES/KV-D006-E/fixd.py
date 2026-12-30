# s4a: chalk letters on the small board behind Sarpanch Ji -> plain green. s2b: pen-like dark marks on the pale jar -> plain sand
import sys,subprocess,numpy as np
from scipy.ndimage import grey_opening,grey_closing,gaussian_filter,binary_dilation
from trk import load
c=sys.argv[1]; v=load(c+'_raw.mp4').copy(); n=[]
for i in range(len(v)):
    if c=='s4a':
        s=np.s_[694:764,388:420]; a=v[i][s].astype(np.float32); L=a.mean(-1); R,G,Bl=a[...,0],a[...,1],a[...,2]; gr=(G>R+2)&(G>Bl+12)&(L<112)&(L>68)
        if gr.sum()<90: n.append(0); continue
        O=np.broadcast_to(np.median(a[gr],0),a.shape); T=O.mean(); big=grey_opening(L,(8,8))>T+22; big=binary_dilation(big,iterations=2)   # sleeve and hand are wide, letters are thin
        m=(L>T+8)&~big&(R-G<9); m[:,-5:]&=(L[:,-5:]>T+30); m=binary_dilation(m,iterations=2)&~big&(L>T-26)&(Bl<G+3)&(R-G<10)|m
    else:
        f=lambda *q:int(round(np.interp(i,(0,60,120,185),q))); s=np.s_[f(680,695,712,735):f(742,757,782,817),f(476,441,369,305):f(616,588,532,470)]; a=v[i][s].astype(np.float32); O=np.stack([gaussian_filter(grey_closing(gaussian_filter(a[...,k],.6),(9,9)),2) for k in range(3)],-1); O-=4; L,OL=a.mean(-1),O.mean(-1)
        m=binary_dilation(L<OL-9,iterations=1); e=np.zeros(m.shape,np.float32); e[5:-5,4:-4]=1; m=m*gaussian_filter(e,2)
    w=np.clip(gaussian_filter(m.astype(np.float32),.7)*1.5,0,1)[...,None]; v[i][s]=(a*(1-w)+O*w+.5).clip(0,255).astype(np.uint8); n.append(int((m>0).sum()))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-i',c+'_raw.mp4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv444p','-c:v','libx264','-crf','5','-preset','veryfast','-colorspace','smpte170m','-color_primaries','smpte170m','-color_trc','smpte170m','-c:a','copy',c+'.mp4'],stdin=subprocess.PIPE)
for f in v: p.stdin.write(f.tobytes())
p.stdin.close(); print(c,p.wait(),n[::12])
from PIL import Image
T=(30,36,38,42,46,52,58,64,68,72,76,84) if c=='s4a' else (0,60,120,185); b=(330,680,430,820) if c=='s4a' else (300,620,640,900); z=2; w,h=(b[2]-b[0])*z,(b[3]-b[1])*z; S=Image.new('RGB',(w*len(T),h))
for j,i in enumerate(T): S.paste(Image.fromarray((v[i][b[1]:b[3],b[0]:b[2]].astype(float)*1.3).clip(0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS),(j*w,0))
S.resize((2400,round(h*2400/S.width))).save(f'F_{c}.jpg',quality=92)
