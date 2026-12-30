import numpy as np
from PIL import Image,ImageDraw
v=np.load('s3a_left.npy'); F=[3,6,9,14,19,24,29,34,39,44,49,54,59,64,72,85,100,115,130,145,158,167]
W=Image.new('RGB',(11*200,2*430))
for i,n in enumerate(F):
    im=Image.fromarray(v[n][20:510,0:230]).resize((198,422)); d=ImageDraw.Draw(im); s=198/230
    for gx in range(0,230,40): d.line([(gx*s,0),(gx*s,422)],fill=(255,0,0) if gx==120 else (255,255,0),width=1); d.text((gx*s+1,0),str(gx),fill=(255,255,255))
    for gy in range(660,1130,40): d.line([(0,(gy-640)*s),(198,(gy-640)*s)],fill=(255,255,0),width=1); d.text((0,(gy-640)*s),str(gy),fill=(255,255,255))
    d.text((150,405),f'f{n}',fill=(255,0,255)); W.paste(im,((i%11)*200,(i//11)*430))
W.save('grid.jpg',quality=92)
