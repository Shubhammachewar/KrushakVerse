# Original flute, dholak, tanpura and village sounds, made from scratch, placed under the voices.
import numpy as np, wave, subprocess, json
SR=48000; TOT=37.2; N=int(SR*TOT); rs=np.random.RandomState(11); V="C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/VOICEOVERS/KV-D001-M/"
L0={"s01-l01-chacha-ji":.25,"s02-l02-raju":8.5,"s02-l03-ganya":12.2,"s02-l04-pandu":14.65,"s03-l05-sarpanch":18.05,"s04-l06-sagar":25.2}
def put(b,x,t,g=1.):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=g*x
def band(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**6)*1/(1+(f/hi)**6); return np.fft.irfft(X,len(x))
def smooth(a,s): n=max(3,int(s*SR)); k=np.hanning(n); k/=k.sum(); m=len(a)+n; return np.fft.irfft(np.fft.rfft(np.pad(a,(n//2,n)),m+n)*np.fft.rfft(k,m+n),m+n)[n-1:n-1+len(a)]
T=lambda d: np.arange(int(d*SR))/SR
voice=np.zeros(N)
for n,t in L0.items():
    raw=subprocess.run(["ffmpeg","-v","error","-i",V+n+".wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout; put(voice,np.frombuffer(raw,np.float32).astype(float),t,.80)
# flute
hz=lambda s:293.66*2**(s/12); B=60/96
A=[(1.5,12),(.5,14),(1,16),(1,19),(1.5,21),(.5,19),(2,16)]; C=[(1,19),(.5,16),(.5,14),(1,12),(1,14),(1,16),(1,14),(2,12)]; D=[(1,12),(1,9),(1,12),(1,14),(1.5,16),(.5,14),(2,12)]; E=[(.5,16),(.5,19),(1,21),(4,24)]
seq=A+C+D+A+C+D+[(6,None)]; tot=sum(d for d,_ in seq); seq=seq[:-1]+[(max(.5,34.0/B-(tot-6)),None)]+E
f=np.zeros(N); e=np.zeros(N); t=0; last=hz(12)
for d,s in seq:
    a,b=int(t*B*SR),min(int((t+d)*B*SR),N)
    if s is not None: last=hz(s); n=b-a; f[a:b]=last; q=np.arange(n)/SR; e[a:b]=np.minimum(1,q/.07)*np.minimum(1,(n/SR-q)/.09)*(.82+.18*np.exp(-q*2))
    else: f[a:b]=last
    t+=d
f[f==0]=last; f=smooth(f,.05)/np.maximum(smooth(np.ones(N),.05),1e-3); tt=np.arange(N)/SR; vib=1+.0055*np.sin(2*np.pi*5.1*tt)*smooth(e,.4); p=2*np.pi*np.cumsum(f*vib)/SR
fl=(np.sin(p)+.32*np.sin(2*p+.4)+.13*np.sin(3*p)+.05*np.sin(4*p))*e; fl+=band(rs.randn(N),1200,6500)*.10*e; fl*=.11
# tanpura drone
dr=np.zeros(N)
for i,t0 in enumerate(np.arange(0,TOT,.72)):
    b=[220,293.66,293.66,146.83][i%4]; q=T(3.2); x=sum(np.sin(2*np.pi*b*k*q*(1+.00015*k*k))*np.exp(-q*(.9+.28*k))/k**.9 for k in range(1,14)); put(dr,x*np.minimum(1,q/.01),t0,.016)
# dholak, keherwa pattern
def ge(): q=T(.30); return np.sin(2*np.pi*(72*q+30*(1-np.exp(-q*22))/22*1.3))*np.exp(-q*13)+.12*rs.randn(len(q))*np.exp(-q*160)
def na(h=1.): q=T(.13); return (np.sin(2*np.pi*410*h*q)+.6*np.sin(2*np.pi*655*h*q)+.35*np.sin(2*np.pi*905*h*q))*np.exp(-q*38)*.5+.22*rs.randn(len(q))*np.exp(-q*210)
dh=np.zeros(N); lev=lambda t:.35 if t<8.3 else .95 if t<17.4 else .22 if t<25 else .42 if t<33.9 else .95
for i in range(int(TOT/(B/2))):
    t0=i*B/2+rs.randn()*.004; k=i%8
    if t0>36.2: break
    if t0<0: continue
    if k in(0,1,6): put(dh,ge(),t0,.17*lev(t0)*(1.2 if k==0 else .85))
    if k in(0,2,3,4,5,7): put(dh,na(1.12 if k==3 else 1),t0,.10*lev(t0)*(1.2 if k==0 else .8))
put(dh,ge(),36.25,.2); put(dh,na(),36.25,.12)
music=fl+dr+dh
# village sounds
fx=np.zeros(N); wind=band(rs.randn(N),120,900)*(.6+.4*np.sin(2*np.pi*.11*tt)); wind/=wind.std(); fx+=wind*.0045*np.where(tt<24.9,.6,1.5)
for _ in range(44):
    t0=rs.rand()*TOT; 
    if 8<t0<25 and rs.rand()<.55: continue
    base=2900+rs.rand()*2100
    for j in range(rs.randint(2,5)): q=T(.05+rs.rand()*.06); put(fx,np.sin(2*np.pi*(base*q+(rs.rand()-.35)*9000*q*q))*np.hanning(len(q)),t0+j*(.10+rs.rand()*.05),.010+.016*rs.rand())
def knock(): q=T(.12); return (np.sin(2*np.pi*310*q)+.5*np.sin(2*np.pi*720*q))*np.exp(-q*55)+.3*band(rs.randn(len(q)),200,2500)*np.exp(-q*90)
put(fx,knock(),.12,.16); put(fx,knock(),4.0,.09)
h=band(rs.randn(N),2600,8500); h/=h.std(); w=np.clip((tt-7.7)/.7,0,1)*np.clip((17.6-tt)/.4,0,1); fx+=h*w*.0055*(1+.35*np.sin(2*np.pi*3.1*tt)*np.sin(2*np.pi*.7*tt))
def clink(b=2350): q=T(.5); return sum(a*np.sin(2*np.pi*b*r*q)*np.exp(-q*d) for a,r,d in((1,1,14),(.6,2.32,20),(.35,3.9,30)))
for t0,g in((8.42,.035),(11.45,.03),(14.5,.022)): put(fx,clink(2200+rs.rand()*500),t0,g)
for i,t0 in enumerate((11.75,12.1,12.5,12.9)): q=T(.14); put(fx,np.sin(2*np.pi*(95-120*q)*q)*np.exp(-q*32)+.5*band(rs.randn(len(q)),300,3200)*np.exp(-q*42),t0,.15*(1-.14*i)); q=T(.11); put(fx,band(rs.randn(len(q)),1800,7000)*np.hanning(len(q)),t0+.07,.045)
for t0 in(16.75,17.01,17.25): q=T(.05); put(fx,np.sin(2*np.pi*1900*q)*np.exp(-q*110),t0,.05)
def bell(): q=T(1.7); return sum(a*np.sin(2*np.pi*1180*r*q)*np.exp(-q*d) for a,r,d in((1,1,2.6),(.7,2.01,3.6),(.5,2.74,4.6),(.3,4.1,7),(.2,5.43,10)))
put(fx,bell(),17.455,.062); put(fx,bell(),17.76,.042)
m=band(rs.randn(N),260,1300); m/=m.std(); fx+=m*.004*np.clip((tt-17.4)/.3,0,1)*np.clip((25-tt)/.5,0,1)*(1+.6*np.sin(2*np.pi*2.3*tt)*np.sin(2*np.pi*.9*tt))
# soft air for the zoom, the steam, the cloth swipe and the end card
r2=np.random.RandomState(5)
def air(d,pk,lo,hi): q=T(d); x=band(r2.randn(len(q)),lo,hi); x/=x.std(); u=q/d; return x*np.where(u<pk,(u/pk)**2,((1-u)/(1-pk))**1.6)
put(fx,air(.55,.62,250,2600),.80,.020); put(fx,air(1.0,.45,2500,9000),7.95,.010); put(fx,air(.70,.48,500,5200),11.76,.030); put(fx,air(.6,.6,250,1800),33.75,.014)
# duck music under voice
env=smooth(np.abs(voice),.12); act=np.clip(env/(.12*env.max()),0,1); act=smooth(act,.35); duck=1-.66*np.clip(act*1.15,0,1); fade=np.clip(tt/.25,0,1)*np.clip((TOT-tt)/.7,0,1)
bed=(music*duck*1.05+fx*(1-.35*act))*fade
spk=np.abs(voice)>.02; r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); gap=(r(voice[spk])-r(bed[spk]))
print(f"voice {r(voice[spk]):.1f} dB, music+sounds under voice {r(bed[spk]):.1f} dB, difference {gap:.1f} dB; music alone at the end {r(bed[int(34.3*SR):int(36.5*SR)]):.1f} dB")
d=int(.011*SR); wet=np.zeros(N)
for g,dl in((.30,.031),(.24,.047),(.18,.071),(.12,.109)): k=int(dl*SR); wet[k:]+=g*music[:-k]
Lc=voice+bed+wet*duck*fade*.5; Rc=voice+bed+np.roll(wet,d)*duck*fade*.5; mix=np.stack([Lc,Rc],1); mix=np.where(np.abs(mix)>.75,np.sign(mix)*(.75+.12*np.tanh((np.abs(mix)-.75)/.12)),mix)
print("peak",round(float(np.abs(mix).max()),3)); 
with wave.open("../d2/mix3.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype("<i2").tobytes())
