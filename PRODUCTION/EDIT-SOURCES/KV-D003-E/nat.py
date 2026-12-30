# native clip pixels enlarged 5x: out clip x y w h frames...
import sys,numpy as np
from PIL import Image,ImageDraw
from trk import load
o,c,x,y,w,h=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7]); F=list(map(int,sys.argv[7:])); v=load(c,0,max(F)+1); k=6; n=6; S=Image.new('RGB',(n*w*k//1,-(-len(F)//n)*h*k))
for i,f in enumerate(F): im=Image.fromarray(v[f][y:y+h,x:x+w]).resize((w*k,h*k),Image.LANCZOS); ImageDraw.Draw(im).text((3,1),str(f),fill=(255,255,0)); S.paste(im,(i%n*w*k,i//n*h*k))
S.thumbnail((2300,2300)); S.save(o,quality=92)
