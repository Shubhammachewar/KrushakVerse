# Day 5 evening sound: approved voices + original flute, tanpura, soft dholak, warm guitar and field sounds, all made here from scratch.
import numpy as np, wave, subprocess
from tl import VO,TOT,END
SR=48000; N=int(SR*TOT); rs=np.random.RandomState(105)
def put(b,x,t,g=1.):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=g*x
def band(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def smooth(a,s): n=max(3,int(s*SR)); k=np.hanning(n); k/=k.sum(); m=len(a)+n; return np.fft.irfft(np.fft.rfft(np.pad(a,(n//2,n)),m+n)*np.fft.rfft(k,m+n),m+n)[n-1:n-1+len(a)]
T=lambda d: np.arange(int(d*SR))/SR; tt=np.arange(N)/SR; r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
raw={n:rd(n+'.wav') for n in dict.fromkeys(v[0] for v in VO)}; lv={n:r(x[np.abs(x)>.02]) for n,x in raw.items()}; ref=np.median(list(lv.values())); print('voice levels',{k:round(v,1) for k,v in lv.items()})
voice=np.zeros(N)
for n,a,b,t in VO:
    x=raw[n][int(a*SR):int(b*SR)].copy(); k=int(.006*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); put(voice,x,t,.80*10**(np.clip(ref-lv[n],-2.5,2.5)/20))
hz=lambda s:293.66*2**(s/12); Bt=60/84; TIPS=14.5; KVK=25.5
P1=[(1,16),(.5,14),(.5,12),(1,14),(1,9),(2,12),(1,None),(1,14)]; P2=[(1,16),(1,19),(1.5,21),(.5,19),(1,16),(1,14),(2,16)]; P3=[(1,12),(1,14),(1,16),(.5,14),(.5,12),(2,9),(1,None),(1,7)]; P4=[(1.5,9),(.5,12),(1,14),(1,16),(1,14),(.5,12),(.5,9),(2,12)]; EN=[(.5,16),(.5,19),(1,21),(3,24)]
e0=END/Bt; s2=[]; tot=0
for dd,s in P4+P1+P3+P2+P4+P2+P1+P3+P4+P2:
    if tot+dd>e0-.6: break
    s2.append((dd,s)); tot+=dd
f=np.zeros(N); e=np.zeros(N); t=0; last=hz(12)
for dd,s in s2+[(e0-tot,None)]+EN:
    a,b=int(t*Bt*SR),min(int((t+dd)*Bt*SR),N)
    if b<=a: break
    if s is not None: last=hz(s); n=b-a; f[a:b]=last; q=np.arange(n)/SR; e[a:b]=np.minimum(1,q/.08)*np.minimum(1,(n/SR-q)/.10)*(.80+.20*np.exp(-q*1.8))
    else: f[a:b]=last
    t+=dd
f[f==0]=last; f=smooth(f,.06)/np.maximum(smooth(np.ones(N),.06),1e-3); vib=1+.0055*np.sin(2*np.pi*4.9*tt)*smooth(e,.4); p=2*np.pi*np.cumsum(f*vib)/SR
fl=(np.sin(p)+.30*np.sin(2*p+.4)+.12*np.sin(3*p)+.04*np.sin(4*p))*e; fl+=band(rs.randn(N),1200,6500)*.10*e; fl*=.105
dr=np.zeros(N)
for i,t0 in enumerate(np.arange(0,TOT,.84)):
    b=[220,293.66,293.66,146.83][i%4]; q=T(3.4); put(dr,sum(np.sin(2*np.pi*b*k*q*(1+.00015*k*k))*np.exp(-q*(.85+.28*k))/k**.9 for k in range(1,14))*np.minimum(1,q/.01),t0,.018)
def pluck(b,d=1.5): q=T(d); return sum(np.sin(2*np.pi*b*k*q*(1+.0003*k*k))*np.exp(-q*(2.6+1.5*k))/k for k in range(1,10))*np.minimum(1,q/.003)
gt=np.zeros(N)                                                    # guitar: enters softly with the three tips, swells for the advice and goodbye
for i in range(int(TOT/(Bt/2))):
    t0=i*Bt/2
    if TIPS<=t0<TOT-2.2: put(gt,pluck(hz([-12,-5,0,4,7,4,0,-5][i%8]+(5 if (i//8)%4==2 else 0))),t0,.020 if t0<KVK else .034)
def ge(): q=T(.30); return np.sin(2*np.pi*(72*q+30*(1-np.exp(-q*22))/22*1.3))*np.exp(-q*13)+.12*rs.randn(len(q))*np.exp(-q*160)
def na(h=1.): q=T(.13); return (np.sin(2*np.pi*410*h*q)+.6*np.sin(2*np.pi*655*h*q)+.35*np.sin(2*np.pi*905*h*q))*np.exp(-q*38)*.5+.22*rs.randn(len(q))*np.exp(-q*210)
dh=np.zeros(N); lev=lambda t:.70 if t<14.5 else .40 if t<25.5 else .35 if t<33.7 else .65 if t<END else .9
for i in range(int(TOT/(Bt/2))):
    t0=i*Bt/2+rs.randn()*.004; k=i%8
    if t0>TOT-1.5: break
    if t0<0: continue
    if k in(0,1,6): put(dh,ge(),t0,.17*lev(t0)*(1.2 if k==0 else .85))
    if k in(0,2,3,4,5,7): put(dh,na(1.12 if k==3 else 1),t0,.10*lev(t0)*(1.2 if k==0 else .8))
put(dh,ge(),TOT-1.3,.2); put(dh,na(),TOT-1.3,.12); music=fl+dr+gt+dh
# field: breeze through maize leaves, evening birds, a few crickets
fx=np.zeros(N); w=band(rs.randn(N),900,5200)*(.35+.65*np.clip(np.sin(2*np.pi*.11*tt+.6),0,1)**2); fx+=w/w.std()*.0062; w=band(rs.randn(N),140,900); fx+=w/w.std()*.0038
for _ in range(30):
    t0=rs.rand()*TOT; base=2400+rs.rand()*1800
    for j in range(rs.randint(2,5)): q=T(.06+rs.rand()*.07); put(fx,np.sin(2*np.pi*(base*q+(rs.rand()-.4)*7000*q*q))*np.hanning(len(q)),t0+j*(.11+rs.rand()*.06),.007+.012*rs.rand())
q=T(.028); ch=np.sin(2*np.pi*4350*q)*np.hanning(len(q))
for t0 in np.arange(1.2,TOT-1,1.35):
    for j in range(3): put(fx,ch,t0+j*.052+rs.rand()*.05,.0045)
w=band(rs.randn(N),2600,9000)*(.6+.4*np.sin(2*np.pi*.23*tt)**2); fx+=w/w.std()*.0028      # kettle
for t0 in np.sort(rs.rand(150))*TOT: q=T(.05); f0=330+rs.rand()*420; put(fx,np.sin(2*np.pi*(f0*q+f0*3*q*q))*np.hanning(len(q)),t0,.005+.005*rs.rand())
for t0 in np.arange(.4,TOT-1,1.05):
    for j in range(4): put(fx,ch,t0+j*.045+rs.rand()*.04,.0042)
def clink(t0,g):
    q=T(.7); put(fx,sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((2350,1,9),(3720,.7,12),(5410,.45,16),(7100,.25,22)))*np.minimum(1,q/.0008),t0,g)
def creak(t0,g): q=T(.16); put(fx,band(rs.randn(len(q)),900,3800)*np.sin(np.pi*q/.16)**2*(.4+.6*(np.sin(2*np.pi*47*q)>0)),t0,g)
def thump(t0,g): q=T(.22); put(fx,np.sin(2*np.pi*(118-150*q)*q)*np.exp(-q*24)+.25*band(rs.randn(len(q)),300,1800)*np.exp(-q*50),t0,g)
thump(7.62,.12); thump(14.42,.05); clink(14.62,.030); clink(14.86,.022); clink(37.60,.050)     # stick, glasses set down, toast
def air(d,pk,lo,hi): q=T(d); x=band(rs.randn(len(q)),lo,hi); x/=x.std(); u=q/d; return x*np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.6)
for c in(7.5,14.5,22.58,25.5,33.21,37.5): put(fx,air(.24,.6,700,5000),c-.13,.009)
def bell(b): q=T(2.4); return sum(a*np.sin(2*np.pi*b*z*q)*np.exp(-q*dd) for a,z,dd in((1,1,2.0),(.5,2.0,3.2),(.25,3.01,5.0)))
put(fx,bell(880.),33.15,.016); put(fx,bell(1174.66),33.30,.012)      # roots and wind
def gong(b): q=T(2.8); return sum(a*np.sin(2*np.pi*b*z*q)*np.exp(-q*k) for a,z,k in((1,1,1.2),(.7,2.76,2.2),(.45,5.4,4.5),(.6,.5,1.0)))*np.minimum(1,q/.002)
for t0 in(40.0,43.2): put(fx,band(gong(523.),200,3200),t0,.030)     # the panchayat bell, far away
put(fx,air(.6,.6,250,1800),END-.27,.014)
for t0,b in((END+.28,587.33),(END+.53,880.0),(END+.83,1174.66)): put(fx,bell(b),t0,.030)
env=smooth(np.abs(voice),.12); act=smooth(np.clip(env/(.12*env.max()),0,1),.35); duck=1-.66*np.clip(act*1.15,0,1); fade=np.clip(tt/.02,0,1)*np.clip((TOT-tt)/.8,0,1)
bed=(music*duck*1.05+fx*(1-.35*act))*fade; spk=np.abs(voice)>.02; print(f"voice {r(voice[spk]):.1f} dB, bed under voice {r(bed[spk]):.1f} dB, difference {r(voice[spk])-r(bed[spk]):.1f} dB; end music {r(bed[int((END+.3)*SR):int((END+2.3)*SR)]):.1f} dB")
dl0=int(.011*SR); wet=np.zeros(N)
for g,dl in((.30,.031),(.24,.047),(.18,.071),(.12,.109)): k=int(dl*SR); wet[k:]+=g*music[:-k]
Lc=voice+bed+wet*duck*fade*.5; Rc=voice+bed+np.roll(wet,dl0)*duck*fade*.5; mix=np.stack([Lc,Rc],1); mix=np.where(np.abs(mix)>.75,np.sign(mix)*(.75+.12*np.tanh((np.abs(mix)-.75)/.12)),mix); print("peak",round(float(np.abs(mix).max()),3))
with wave.open("mix.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype("<i2").tobytes())
