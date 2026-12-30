import sys
from PIL import Image,ImageDraw
d=sys.argv[1]; o=sys.argv[2]; F=list(map(int,sys.argv[3:])); x0,y0,w,h=226,536,52,30; k=12
S=Image.new('RGB',(4*w*k,-(-len(F)//4)*h*k))
for i,n in enumerate(F):
    im=Image.open(f'{d}/{n:03d}.png').convert('RGB').crop((x0,y0,x0+w,y0+h)).resize((w*k,h*k),3); g=ImageDraw.Draw(im)
    for x in range(0,w,8): g.line((x*k,0,x*k,h*k),fill=(255,255,255) if x%16==0 else (120,120,120)); g.text((x*k+1,0),str(x0+x),fill=(255,255,0))
    for y in range(0,h,8): g.line((0,y*k,w*k,y*k),fill=(120,120,120)); g.text((0,y*k),str(y0+y),fill=(0,255,255))
    g.text((w*k-40,h*k-14),f'#{n}',fill=(255,0,0)); S.paste(im,(i%4*w*k,i//4*h*k))
S.save(o,quality=90)
