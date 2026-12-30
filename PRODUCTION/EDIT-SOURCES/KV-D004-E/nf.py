# faces from the raw clip, enlarged: out clip x y w h step end
import sys,numpy as np
from PIL import Image,ImageDraw
from trk import load
o,c=sys.argv[1:3]; x,y,w,h,st,end=map(int,sys.argv[3:9]); v=load(c,0,end); F=list(range(0,end,st)); n=10; k=230/w
S=Image.new('RGB',(n*230,-(-len(F)//n)*int(h*k)))
for i,f in enumerate(F): im=Image.fromarray(v[f][y:y+h,x:x+w]).resize((230,int(h*k)),Image.LANCZOS); ImageDraw.Draw(im).text((3,1),str(f),fill=(255,255,0)); S.paste(im,(i%n*230,i//n*int(h*k)))
S.save(o,quality=90)
