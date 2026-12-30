import subprocess,numpy as np
from PIL import Image
def fr(p,n,ofs=0): return Image.fromarray(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(n/24),'-i',p,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(1920,1080,3))
O='C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/EDITED-VIDEOS/KV-D001-M-veo-draft-v1.mp4'
N=[12,60,150,240,320,385,440,530,680,790]; im=Image.new('RGB',(2000,712))
for i,n in enumerate(N): im.paste(fr(O,n).resize((200,356)),(i*200,0)); im.paste(fr('base.mp4',n).resize((200,356)),(i*200,356))
im.save('colour.jpg',quality=92)
c=Image.new('RGB',(1800,900))
for i,(n,b) in enumerate([(150,(380,250,680,700)),(240,(350,200,650,650)),(530,(380,200,680,650))]):
    c.paste(fr(O,n).crop(b),(i*600,0)); c.paste(fr('base.mp4',n).crop(b),(i*600+300,0))
m=fr('base.mp4',680).crop((900,1770,1080,1920)).resize((540,450)); e=fr('base.mp4',850).crop((900,1770,1080,1920)).resize((540,450)); c.paste(m,(0,455)); c.paste(e,(560,455)); c.save('sharp.jpg',quality=93)
