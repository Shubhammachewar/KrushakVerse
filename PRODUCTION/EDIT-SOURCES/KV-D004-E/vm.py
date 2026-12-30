import subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
T=[0,2.5,5,5.3,6.9,7.1,8.8,10.2,10.4,14,18.4,18.7,20,22,22.8,23,26,30,30.2,33,35.9,36.5,37.5,39.4]; S=Image.new('RGB',(12*190,220))
f=lambda t:Image.frombytes('RGB',(190,110),subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','m1.mp4','-frames:v','1','-vf','crop=190:110:890:1810','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
for i,im in enumerate(ThreadPoolExecutor(4).map(f,T)): S.paste(im,(i%12*190,i//12*110))
S.save('vm.jpg',quality=92)
