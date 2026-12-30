import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
X0,Y0,X1,Y1=90,480,470,860
V=np.stack(list(ThreadPoolExecutor(8).map(lambda n:np.asarray(Image.open(f'f/{n:03d}.png').convert('RGB').crop((X0,Y0,X1,Y1))),range(1,193)))).astype(np.float32)
np.save('V.npy',V)
r,g,b=V[...,0],V[...,1],V[...,2]
# skin, sleeve, purple, towel, leaf in hand are "not plants"; plants: g is the largest or dark/yellowish
bad=(r>g+14)|(b>g+6)
S=[n-1 for n in list(range(30,38))+list(range(40,176,2))]
U=np.where(bad[S][...,None],np.nan,V[S])
with np.errstate(all='ignore'):
    import warnings; warnings.simplefilter('ignore'); P=np.nanmedian(U,0)
raw=np.median(V[S],0); cnt=(~bad[S]).sum(0); P=np.where((cnt<6)[...,None],raw,P); np.save('plate.npy',P)
Image.fromarray(np.hstack([P,raw]).clip(0,255).astype(np.uint8)).resize((1900,950),3).save('p.jpg',quality=93)
