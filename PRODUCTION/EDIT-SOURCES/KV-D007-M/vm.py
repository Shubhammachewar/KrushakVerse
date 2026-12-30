import subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
T=[0,2,4,6.8,7.1,9,10.4,10.6,13,16,16.3,18,19.7,19.9,21,23.4,23.7,26,30.8,31.1,33,34.7,35,41]; S=Image.new('RGB',(12*190,220))
f=lambda t:Image.frombytes('RGB',(190,110),subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','m1.mp4','-frames:v','1','-vf','crop=190:110:890:1810','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
for i,im in enumerate(ThreadPoolExecutor(4).map(f,T)): S.paste(im,(i%12*190,i//12*110))
S.save('vm.jpg',quality=92)
