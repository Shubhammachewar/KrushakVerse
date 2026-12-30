import subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
T=[0,3,6.5,6.7,9,11.7,11.9,14,16,16.2,18.5,20.6,20.9,23,25.6,25.8,28,31,34.4,34.7,37,39,41,42.8]; S=Image.new('RGB',(12*190,220))
f=lambda t:Image.frombytes('RGB',(190,110),subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','m1.mp4','-frames:v','1','-vf','crop=190:110:890:1810','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
for i,im in enumerate(ThreadPoolExecutor(4).map(f,T)): S.paste(im,(i%12*190,i//12*110))
S.save('vm.jpg',quality=92)
