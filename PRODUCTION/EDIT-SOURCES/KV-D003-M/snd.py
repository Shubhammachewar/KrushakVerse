# Day 3 morning sound: approved voices, an original playful tune and market sounds, all made here from scratch.
import numpy as np, wave, subprocess
from tl import VO,TOT,END
from shots import curve
_t,_s,_=curve('c'); CATCH=float(np.interp(.29,_s,_t)); TOSS=float(np.interp(1.18,_s,_t)); print('catch',CATCH,'toss',TOSS)
SR=48000; N=int(SR*TOT); rs=np.random.RandomState(53); V=""
def put(b,x,t,g=1.):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=g*x
def band(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def smooth(a,s): n=max(3,int(s*SR)); k=np.hanning(n); k/=k.sum(); m=len(a)+n; return np.fft.irfft(np.fft.rfft(np.pad(a,(n//2,n)),m+n)*np.fft.rfft(k,m+n),m+n)[n-1:n-1+len(a)]
T=lambda d: np.arange(int(d*SR))/SR; tt=np.arange(N)/SR; r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
raw={n:rd(V+n+'.wav') for n in dict.fromkeys(v[0] for v in VO)}; lv={n:r(x[np.abs(x)>.02]) for n,x in raw.items()}; ref=np.median(list(lv.values())); print('voice levels',{k:round(v,1) for k,v in lv.items()})
voice=np.zeros(N)
for n,a,b,t in VO:
    x=raw[n][int(a*SR):int(b*SR)].copy(); k=int(.006*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); put(voice,x,t,.80*10**(np.clip(ref-lv[n],-2.5,2.5)/20))
hz=lambda s:293.66*2**(s/12); B=60/116
# playful flute: short bouncing notes with cheeky rests; stops when the twine catches him
a1=[(.5,12),(.5,14),(.5,16),(.5,None),(.5,19),(.5,16),(1,14),(.5,12),(.5,14),(.5,12),(.5,None),(1,7),(1,None)]; a2=[(.5,12),(.5,14),(.5,16),(.5,None),(.5,21),(.5,19),(1,16),(.5,14),(.5,16),(.5,14),(.5,9),(1,12),(1,None)]; a3=[(.5,19),(.25,21),(.25,19),(.5,16),(.5,None),(.5,14),(.25,16),(.25,14),(1,12),(.5,9),(.5,12),(.5,14),(.5,None),(1,12),(1,None)]
STOP=7.76; GO=9.62
def melody(seq,t0,t1,f,e):
    t=t0; i=0
    while t<t1-.05:
        d,s=seq[i%len(seq)]; i+=1; q=min(d*B,t1-t); a,b=int(t*SR),min(int((t+q)*SR),N)
        if s is not None and b>a: n=b-a; f[a:b]=hz(s); u=np.arange(n)/SR; e[a:b]=np.minimum(1,u/.022)*np.clip((n/SR*.86-u)/.05,0,1)*(.72+.28*np.exp(-u*5))
        t+=d*B
f=np.zeros(N); e=np.zeros(N); melody(a1+a2+a3+a2,.0,STOP-.1,f,e); melody(a1+a3,GO,END-.1,f,e); melody([(.5,16),(.5,19),(1,21),(4,24)],END,TOT-.6,f,e)
i=np.maximum.accumulate(np.where(f>0,np.arange(N),0)); f=f[i]; f[f==0]=hz(12); f=smooth(f,.018)/np.maximum(smooth(np.ones(N),.018),1e-3); p=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5.2*tt)*smooth(e,.3)))/SR
fl=(np.sin(p)+.32*np.sin(2*p+.4)+.13*np.sin(3*p)+.04*np.sin(4*p))*e+band(rs.randn(N),1300,6500)*.12*e; fl*=.092
def pluck(b): q=T(.42); return sum(np.sin(2*np.pi*b*k*q*(1+.0004*k*k))*np.exp(-q*(7+2.6*k))/k for k in range(1,10))*np.minimum(1,q/.002)
pl=np.zeros(N); on=lambda t:(t<STOP-.12) or (t>=GO-.01 and t<TOT-1.6)
for i in range(int(TOT/(B/2))):
    t0=i*B/2
    if on(t0) and i%8 in(0,3,4,6): put(pl,pluck(hz([0,None,None,7,0,None,-5,None][i%8])),t0,.055)
def ge(): q=T(.30); return np.sin(2*np.pi*(72*q+30*(1-np.exp(-q*22))/22*1.3))*np.exp(-q*13)+.12*rs.randn(len(q))*np.exp(-q*160)
def na(h=1.): q=T(.13); return (np.sin(2*np.pi*410*h*q)+.6*np.sin(2*np.pi*655*h*q)+.35*np.sin(2*np.pi*905*h*q))*np.exp(-q*38)*.5+.22*rs.randn(len(q))*np.exp(-q*210)
dh=np.zeros(N); lev=lambda t:1.05 if t<7.8 else .7 if t<15.6 else .42 if t<22.4 else .85
for i in range(int(TOT/(B/2))):
    t0=i*B/2+rs.randn()*.004; k=i%8
    if t0<0 or not on(t0): continue
    if k in(0,3,6): put(dh,ge(),t0,.17*lev(t0)*(1.2 if k==0 else .85))
    if k in(0,2,3,4,5,7): put(dh,na(1.12 if k==3 else 1),t0,.10*lev(t0)*(1.2 if k==0 else .8))
put(dh,ge(),TOT-1.35,.2); put(dh,na(),TOT-1.35,.12); music=fl+pl+dh
# market: soft crowd murmur, birds, running steps, basket creaks, the brinjal
fx=np.zeros(N); w=band(rs.randn(N),220,1500)*(.55+.45*smooth(rs.randn(N),.16)/smooth(rs.randn(N),.16).std()*.6); fx+=w/w.std()*.0050
for _ in range(26):
    t0=rs.rand()*TOT; base=2700+rs.rand()*2000
    for j in range(rs.randint(2,5)): q=T(.05+rs.rand()*.06); put(fx,np.sin(2*np.pi*(base*q+(rs.rand()-.35)*9000*q*q))*np.hanning(len(q)),t0+j*(.10+rs.rand()*.05),.006+.010*rs.rand())
def air(d,pk,lo,hi): q=T(d); x=band(rs.randn(len(q)),lo,hi); x/=x.std(); u=q/d; return x*np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.6)
def step(t0,g): q=T(.14); put(fx,np.sin(2*np.pi*(95-120*q)*q)*np.exp(-q*32)+.5*band(rs.randn(len(q)),300,3200)*np.exp(-q*42),t0,g)
for t0 in np.arange(.08,5.0,.31): step(t0+rs.randn()*.012,.12)
def creak(t0,g): q=T(.16); put(fx,band(rs.randn(len(q)),900,3800)*np.sin(np.pi*q/.16)**2*(.4+.6*(np.sin(2*np.pi*47*q)>0)),t0,g)
for t0 in(.45,1.7,2.95,4.2,5.35,12.1,16.9): creak(t0,.05)
def tok(b,t0,g): q=T(.16); put(fx,(np.sin(2*np.pi*b*q)+.45*np.sin(2*np.pi*b*2.7*q))*np.exp(-q*46)*np.minimum(1,q/.001),t0,g)
def thup(t0,g): q=T(.18); put(fx,np.sin(2*np.pi*(150-260*q)*q)*np.exp(-q*28)+.55*band(rs.randn(len(q)),350,2600)*np.exp(-q*60),t0,g)
def whistle(f0,f1,d,t0,g): q=T(d); put(fx,np.sin(2*np.pi*(f0*q+(f1-f0)*q*q/(2*d)))*np.sin(np.pi*q/d)**.7,t0,g)
put(fx,air(.42,.7,600,5600),7.58,.045); thup(CATCH,.42); tok(880,CATCH+.10,.07)                         # flies in, caught
whistle(620,1500,.34,TOSS,.030); put(fx,air(.35,.4,700,5000),TOSS,.018); whistle(1500,760,.26,TOSS+.40,.024); thup(9.44,.34)   # tossed up, caught again
put(fx,air(.70,.48,500,5200),15.33,.030); put(fx,air(.24,.6,700,5000),5.0,.014); put(fx,air(.24,.6,700,5000),22.27,.012)
tok(740,13.42,.06); tok(560,13.56,.06)
def bell(b): q=T(2.2); return sum(a*np.sin(2*np.pi*b*z*q)*np.exp(-q*d) for a,z,d in((1,1,2.0),(.5,2.0,3.2),(.25,3.01,5.0)))
put(fx,bell(880.),22.40,.016); put(fx,bell(1174.66),22.54,.013); put(fx,bell(1318.5),25.62,.014)               # the idea lands
for k in range(4): put(fx,bell(1568.)*np.exp(-T(2.2)*4),30.52+k*.11,.012)                                       # market bell
put(fx,air(.6,.6,250,1800),END-.27,.014)
for t0,b in((END+.28,587.33),(END+.53,880.0),(END+.83,1174.66)): put(fx,bell(b),t0,.030)
env=smooth(np.abs(voice),.12); act=smooth(np.clip(env/(.12*env.max()),0,1),.30); duck=1-.64*np.clip(act*1.15,0,1); fade=np.clip(tt/.004,0,1)*np.clip((TOT-tt)/.8,0,1)
bed=(music*duck*1.05+fx*(1-.35*act))*fade; spk=np.abs(voice)>.02; print(f"voice {r(voice[spk]):.1f} dB, bed under voice {r(bed[spk]):.1f} dB, difference {r(voice[spk])-r(bed[spk]):.1f} dB")
d=int(.011*SR); wet=np.zeros(N)
for g,dl in((.28,.029),(.22,.043),(.15,.067),(.10,.101)): k=int(dl*SR); wet[k:]+=g*music[:-k]
Lc=voice+bed+wet*duck*fade*.5; Rc=voice+bed+np.roll(wet,d)*duck*fade*.5; mix=np.stack([Lc,Rc],1); mix=np.where(np.abs(mix)>.75,np.sign(mix)*(.75+.12*np.tanh((np.abs(mix)-.75)/.12)),mix); print("peak",round(float(np.abs(mix).max()),3))
with wave.open("mix.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype("<i2").tobytes())
