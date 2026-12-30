import subprocess
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
T=[0,1.5,3,4.5,5.9,6.1,8,10,12,13.3,13.5,15,17,19.1,19.4,22,24,26.5,26.8,29,32.3,32.5,35,37.4]; S=Image.new('RGB',(12*190,220))
f=lambda t:Image.frombytes('RGB',(190,110),subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','m1.mp4','-frames:v','1','-vf','crop=190:110:890:1810','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
for i,im in enumerate(ThreadPoolExecutor(4).map(f,T)): S.paste(im,(i%12*190,i//12*110))
S.save('vm.jpg',quality=92)
