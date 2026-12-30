import subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
T=[0,1.5,3,5,7,8.6,8.8,11,13,15.6,15.9,18,20.9,21.2,23.6,23.9,27,30.8,31,34,38.6,38.9,41,43.5]; S=Image.new('RGB',(12*190,220))
f=lambda t:Image.frombytes('RGB',(190,110),subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','m1.mp4','-frames:v','1','-vf','crop=190:110:890:1810','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
for i,im in enumerate(ThreadPoolExecutor(4).map(f,T)): S.paste(im,(i%12*190,i//12*110))
S.save('vm.jpg',quality=92)
