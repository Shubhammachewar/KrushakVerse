import subprocess,numpy as np
V='C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/VOICEOVERS/KV-D001-E/'
for n,t in {'s01-l01-sagar':.25,'s01-l02-raju':5.65,'s02-l03-sagar':10.45,'s03-l04-raju':22.9,'s03-l05-sagar':28.4,'s04-l06-sagar':33.45}.items():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+n+'.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); h=800; k=len(a)//h; l=10*np.log10((a[:k*h].reshape(k,h)**2).mean(1)+1e-9); q=l<l.max()-26; r=[];s=None
    for i,x in enumerate(list(q)+[False]):
        if x and s is None: s=i
        if not x and s is not None: 
            if i-s>=2: r.append(f'{s*.05:.2f}-{i*.05:.2f}')
            s=None
    print(n,'len',round(len(a)/16000,2),'quiet:',' '.join(r))
