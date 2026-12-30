import sys,numpy as np
from reg import load,ab
import seeds
from scipy.interpolate import PchipInterpolator
if sys.argv[1]=='D':
    K=sorted(seeds.D); P=PchipInterpolator(K,np.array([seeds.D[k] for k in K],float)); v,V=load('s2b.mp4',0,140),load('s2b_f.mp4',0,140); F=list(range(2,8))+list(range(82,98))+[120,122,124,125,126,127,128,130]; ab('ZD.jpg',v,V,F,lambda f:((P(f)[0]+P(f)[2])/2,(P(f)[1]+P(f)[3])/2),40,20)
else:
    K=sorted(seeds.F); P=PchipInterpolator(K,np.array([seeds.F[k] for k in K],float)); v,V=load('s3b.mp4',0,100),load('s3b_f.mp4',0,100); ab('ZF.jpg',v,V,[68,70,72,74,76,78,80,82],lambda f:((P(f)[0]+P(f)[2])/2,(P(f)[1]+P(f)[3])/2),28,16,2,570)
