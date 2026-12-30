import sys,numpy as np
from PIL import Image,ImageDraw
from trk import load
o,c=sys.argv[1:3]; F=list(map(int,sys.argv[3:])); v=load(c,0,max(F)+1); S=Image.new('RGB',(len(F)*330,587))
for i,f in enumerate(F): im=Image.fromarray(v[f]).resize((328,583),Image.LANCZOS); ImageDraw.Draw(im).text((4,2),str(f),fill=(255,0,0)); S.paste(im,(i*330,0))
S.save(o,quality=90)
