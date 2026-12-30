# Evening sound: approved voices + original flute, tanpura, soft dholak and field sounds, all made here from scratch.
import numpy as np, wave, subprocess
SR=48000; TOT=44.0; N=int(SR*TOT); rs=np.random.RandomState(23); V="C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/VOICEOVERS/KV-D001-E/"
L0={"s01-l01-sagar":.25,"s01-l02-raju":5.65,"s02-l03-sagar":10.45,"s03-l04-raju":22.9,"s03-l05-sagar":28.4,"s04-l06-sagar":33.45}; ENDC=40.75
def put(b,x,t,g=1.):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=g*x
def band(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def smooth(a,s): n=max(3,int(s*SR)); k=np.hanning(n); k/=k.sum(); m=len(a)+n; return np.fft.irfft(np.fft.rfft(np.pad(a,(n//2,n)),m+n)*np.fft.rfft(k,m+n),m+n)[n-1:n-1+len(a)]
T=lambda d: np.arange(int(d*SR))/SR; tt=np.arange(N)/SR; r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
voice=np.zeros(N); raw={}
for n,t in L0.items(): raw[n]=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",V+n+".wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
lv={n:r(x[np.abs(x)>.02]) for n,x in raw.items()}; ref=np.median(list(lv.values())); print('voice levels',{k:round(v,1) for k,v in lv.items()})
for n,t in L0.items(): put(voice,raw[n],t,.80*10**(np.clip(ref-lv[n],-2.5,2.5)/20))
hz=lambda s:293.66*2**(s/12); B=60/84
A=[(1.5,12),(.5,14),(1,16),(1,19),(1.5,21),(.5,19),(2,16)]; C=[(1,19),(.5,16),(.5,14),(1,12),(1,14),(1,16),(1,14),(2,12)]; D=[(1,12),(1,9),(1,12),(1,14),(1.5,16),(.5,14),(2,12)]; G=[(1.5,16),(.5,14),(1,12),(1,9),(2,7),(1,9),(1,12)]; E=[(.5,16),(.5,19),(1,21),(3,24)]
seq=D+C+G+A+D+C+G; e0=ENDC/B; s2=[];tot=0
for d,s in seq:
    if tot+d>e0-.6: break
    s2.append((d,s)); tot+=d
seq=s2+[(e0-tot,None)]+E
f=np.zeros(N); e=np.zeros(N); t=0; last=hz(12)
for d,s in seq:
    a,b=int(t*B*SR),min(int((t+d)*B*SR),N)
    if b<=a: break
    if s is not None: last=hz(s); n=b-a; f[a:b]=last; q=np.arange(n)/SR; e[a:b]=np.minimum(1,q/.08)*np.minimum(1,(n/SR-q)/.10)*(.80+.20*np.exp(-q*1.8))
    else: f[a:b]=last
    t+=d
f[f==0]=last; f=smooth(f,.06)/np.maximum(smooth(np.ones(N),.06),1e-3); vib=1+.0055*np.sin(2*np.pi*4.9*tt)*smooth(e,.4); p=2*np.pi*np.cumsum(f*vib)/SR
fl=(np.sin(p)+.30*np.sin(2*p+.4)+.12*np.sin(3*p)+.04*np.sin(4*p))*e; fl+=band(rs.randn(N),1200,6500)*.10*e; fl*=.105
dr=np.zeros(N)
for i,t0 in enumerate(np.arange(0,TOT,.84)):
    b=[220,293.66,293.66,146.83][i%4]; q=T(3.4); put(dr,sum(np.sin(2*np.pi*b*k*q*(1+.00015*k*k))*np.exp(-q*(.85+.28*k))/k**.9 for k in range(1,14))*np.minimum(1,q/.01),t0,.018)
def ge(): q=T(.30); return np.sin(2*np.pi*(72*q+30*(1-np.exp(-q*22))/22*1.3))*np.exp(-q*13)+.12*rs.randn(len(q))*np.exp(-q*160)
def na(h=1.): q=T(.13); return (np.sin(2*np.pi*410*h*q)+.6*np.sin(2*np.pi*655*h*q)+.35*np.sin(2*np.pi*905*h*q))*np.exp(-q*38)*.5+.22*rs.randn(len(q))*np.exp(-q*210)
dh=np.zeros(N); lev=lambda t:.18 if t<5.5 else .75 if t<10.2 else .40 if t<22.4 else .95 if t<26.1 else 0 if t<28.3 else .28 if t<36.2 else .5 if t<ENDC else .9
for i in range(int(TOT/(B/2))):
    t0=i*B/2+rs.randn()*.004; k=i%8
    if t0>42.6: break
    if t0<0 or lev(t0)==0: continue
    if k in(0,1,6): put(dh,ge(),t0,.17*lev(t0)*(1.2 if k==0 else .85))
    if k in(0,2,3,4,5,7): put(dh,na(1.12 if k==3 else 1),t0,.10*lev(t0)*(1.2 if k==0 else .8))
put(dh,ge(),42.75,.2); put(dh,na(),42.75,.12)
mg=1-.75*np.clip((tt-26.1)/.12,0,1)*np.clip((28.5-tt)/.35,0,1); music=(fl+dr)*mg+dh
# field: breeze, trickling water, evening birds
fx=np.zeros(N); w=band(rs.randn(N),140,1100)*(.6+.4*np.sin(2*np.pi*.13*tt)); fx+=w/w.std()*.0055
fx2=np.zeros(N)
for _ in range(620): q=T(.03+rs.rand()*.05); fr=500+rs.rand()*1100; put(fx2,np.sin(2*np.pi*(fr*q+fr*3.0*q*q))*np.hanning(len(q)),rs.rand()*TOT,.004+.007*rs.rand())
fx+=fx2*(.7+.9*((tt>14.2)&(tt<22.5)))
for _ in range(34):
    t0=rs.rand()*TOT; base=2500+rs.rand()*1900
    for j in range(rs.randint(2,5)): q=T(.06+rs.rand()*.07); put(fx,np.sin(2*np.pi*(base*q+(rs.rand()-.4)*7000*q*q))*np.hanning(len(q)),t0+j*(.11+rs.rand()*.06),.008+.013*rs.rand())
def step(t0,g): q=T(.14); put(fx,np.sin(2*np.pi*(95-120*q)*q)*np.exp(-q*32)+.5*band(rs.randn(len(q)),300,3200)*np.exp(-q*42),t0,g)
for i,t0 in enumerate((5.35,5.62,5.9,6.18,6.46,6.72)): step(t0,(.07,.10,.13,.15,.15,.12)[i])
def rattle(t0,g): q=T(.10); put(fx,(np.sin(2*np.pi*640*q)+.6*np.sin(2*np.pi*1130*q))*np.exp(-q*60),t0,g)
for t0,g in((5.75,.018),(6.3,.020),(6.85,.024),(7.0,.012)): rattle(t0,g)
def air(d,pk,lo,hi): q=T(d); x=band(rs.randn(len(q)),lo,hi); x/=x.std(); u=q/d; return x*np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.6)
put(fx,air(.70,.48,500,5200),22.13,.030)                         # cloth swipe
def tick(t0): q=T(.16); put(fx,(np.sin(2*np.pi*1320*q)+.5*np.sin(2*np.pi*1980*q))*np.exp(-q*34),t0,.050)
CH=[14.59,16.59,18.31,19.91]
for c in CH: tick(c+.12)
put(fx,air(.5,.7,300,2400),24.35,.016); q=T(.5); put(fx,np.sin(2*np.pi*(500*q+900*q*q))*np.hanning(len(q)),24.86,.022) # eyes squeeze, picture gets sharp
# slip (real one): foot slides, lands, second kick throws up soil, a few bits drop in the water
q=T(.40); put(fx,band(rs.randn(len(q)),700,4800)*np.sin(np.pi*q/.40)**1.5,25.88,.38); q=T(.55); put(fx,np.sin(2*np.pi*(760*q-520*q*q))*np.sin(np.pi*q/.55),25.95,.050)
for t0,g in((26.33,.17),(26.86,.10),(27.18,.12),(28.0,.13)): step(t0,g)
q=T(.42); put(fx,band(rs.randn(len(q)),450,4200)*np.sin(np.pi*q/.42)**1.3,27.40,.36)
for _ in range(70): q=T(.012+rs.rand()*.02); put(fx,band(rs.randn(len(q)),900,6000)*np.hanning(len(q)),27.58+rs.rand()**1.5*.65,.05+.07*rs.rand())
q=T(.45); put(fx,band(rs.randn(len(q)),500,6500)*np.minimum(1,q/.012)*np.exp(-q*10),27.74,.17)
for _ in range(14): q=T(.05+rs.rand()*.05); fr=600+rs.rand()*900; put(fx,np.sin(2*np.pi*(fr*q+fr*4*q*q))*np.hanning(len(q)),27.76+rs.rand()*.55,.018+.028*rs.rand())
put(fx,air(.6,.6,250,1800),40.45,.014)
def bell(b): q=T(2.4); return sum(a*np.sin(2*np.pi*b*z*q)*np.exp(-q*d) for a,z,d in((1,1,2.0),(.5,2.0,3.2),(.25,3.01,5.0)))
for t0,b in((41.0,587.33),(41.25,880.0),(41.55,1174.66)): put(fx,bell(b),t0,.030)
env=smooth(np.abs(voice),.12); act=np.clip(env/(.12*env.max()),0,1); act=smooth(act,.35); duck=1-.66*np.clip(act*1.15,0,1); fade=np.clip(tt/.25,0,1)*np.clip((TOT-tt)/.8,0,1)
bed=(music*duck*1.05+fx*(1-.35*act))*fade; spk=np.abs(voice)>.02
print(f"voice {r(voice[spk]):.1f} dB, bed under voice {r(bed[spk]):.1f} dB, difference {r(voice[spk])-r(bed[spk]):.1f} dB; end music {r(bed[int(41*SR):int(43*SR)]):.1f} dB")
d=int(.011*SR); wet=np.zeros(N)
for g,dl in((.30,.031),(.24,.047),(.18,.071),(.12,.109)): k=int(dl*SR); wet[k:]+=g*music[:-k]
Lc=voice+bed+wet*duck*fade*.5; Rc=voice+bed+np.roll(wet,d)*duck*fade*.5; mix=np.stack([Lc,Rc],1); mix=np.where(np.abs(mix)>.75,np.sign(mix)*(.75+.12*np.tanh((np.abs(mix)-.75)/.12)),mix); print("peak",round(float(np.abs(mix).max()),3))
with wave.open("mix.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype("<i2").tobytes())
