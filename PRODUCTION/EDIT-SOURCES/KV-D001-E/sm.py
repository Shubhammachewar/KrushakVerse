import numpy as np,subprocess
v=np.load('s3a_clean.npy'); P=[]
for n,(a,b) in {'A':(0,68),'B':(62,108),'C':(122,167)}.items():
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-vf','minterpolate=fps=96:mi_mode=mci:mc_mode=aobmc:vsbmc=1','-c:v','libx264','-crf','9','-preset','veryfast','-threads','2','c3a_'+n+'.mp4'],stdin=subprocess.PIPE); P.append((p,v[a:b+1].tobytes()))
import threading
T=[threading.Thread(target=lambda p=p,d=d:p.communicate(d)) for p,d in P]; [t.start() for t in T]; [t.join() for t in T]; print('slow motion',[p.returncode for p,_ in P])
