# clip pixels 16x with a coordinate grid
import sys,numpy as np
from PIL import Image,ImageDraw
from trk import load
o,c,x,y,w,h=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); F=list(map(int,sys.argv[7:])); v=load(c,0,max(F)+1); k=14; n=4; S=Image.new('RGB',(n*w*k,-(-len(F)//n)*h*k))
for i,f in enumerate(F):
    im=Image.fromarray(v[f][y:y+h,x:x+w]).resize((w*k,h*k),Image.BICUBIC); d=ImageDraw.Draw(im)
    for q in range(x-x%5+5,x+w,5): d.line([((q-x)*k,0),((q-x)*k,h*k)],fill=(255,255,255) if q%10==0 else (120,120,120)); d.text(((q-x)*k+1,h*k-11),str(q),fill=(255,255,0))
    for q in range(y-y%5+5,y+h,5): d.line([(0,(q-y)*k),(w*k,(q-y)*k)],fill=(255,255,255) if q%10==0 else (120,120,120)); d.text((1,(q-y)*k+1),str(q),fill=(0,255,255))
    d.text((40,1),'f%d'%f,fill=(255,80,80)); S.paste(im,(i%n*w*k,i//n*h*k))
S.save(o,quality=92)
