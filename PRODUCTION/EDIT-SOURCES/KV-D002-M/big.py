# big.py out clip cx cy half_w half_h frames... : enlarged eye with pixel numbers
import sys,numpy as np
from PIL import Image,ImageDraw
from trk import load
o,c=sys.argv[1:3]; cx,cy,hw,hh=map(int,sys.argv[3:7]); F=list(map(int,sys.argv[7:])); k=1150//(2*hw); v=load(c,min(F),max(F)+1); R=(len(F)+1)//2
S=Image.new('RGB',(2*(2*hw*k+4),R*(2*hh*k+4)))
for j,f in enumerate(F):
    im=Image.fromarray(v[f-min(F)]).crop((cx-hw,cy-hh,cx+hw,cy+hh)).resize((2*hw*k,2*hh*k),Image.BICUBIC); d=ImageDraw.Draw(im)
    for x in range(cx-hw,cx+hw):
        if x%5==0: X=(x-cx+hw+.5)*k; d.line((X,0,X,2*hh*k),fill=(0,255,255) if x%10==0 else (0,110,110)); x%10==0 and d.text((X+2,1),str(x),fill=(255,255,0))
    for y in range(cy-hh,cy+hh):
        if y%5==0: Y=(y-cy+hh+.5)*k; d.line((0,Y,2*hw*k,Y),fill=(0,255,255) if y%10==0 else (0,110,110)); y%10==0 and d.text((1,Y+1),str(y),fill=(255,255,0))
    d.text((60,12),'frame %d'%f,fill=(255,255,255)); S.paste(im,(j%2*(2*hw*k+4),j//2*(2*hh*k+4)))
S.save(o,quality=93)
