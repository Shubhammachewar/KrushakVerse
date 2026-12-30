import numpy as np
from shots import curve,H
from tl import S
for k in S:
    t,s,_=curve(k); q=np.diff(s)*24; b=[(round(float(a),2),round(float(x),2),round(float(v),2)) for a,x,v in zip(t[H:-H],s[H:-H],q[H:-H]) if v<.35]; print(k,b[::2])
