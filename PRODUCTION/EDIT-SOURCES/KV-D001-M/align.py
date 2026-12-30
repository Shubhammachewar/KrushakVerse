# When is each approved word spoken? Lines up the known subtitle text with the approved voice files.
import re,json,wave,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
V="C:/Software/VideoMaker/SERIES/KrushakVerse/PRODUCTION/VOICEOVERS/KV-D001-M/"
L0={"s01-l01-chacha-ji":.25,"s02-l02-raju":8.5,"s02-l03-ganya":12.2,"s02-l04-pandu":14.65,"s03-l05-sarpanch":18.05,"s04-l06-sagar":25.2}
sec=lambda x:sum(float(a)*b for a,b in zip(x.split(':'),(3600,60,1)))
subs=[]
for l in open('subs2.ass',encoding='utf-8'):
    if l.startswith('Dialogue') and ',S,' in l: p=l.strip().split(',',9); subs.append(dict(a=sec(p[1]),b=sec(p[2]),text=re.sub(r'\{.*?\}','',p[9])))
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=5,local_files_only=True); tk=Tokenizer(m.hf_tokenizer,True,task='transcribe',language='hi')
st=sorted(L0.items(),key=lambda x:x[1])
for i,(n,t0) in enumerate(st):
    t1=st[i+1][1] if i+1<len(st) else 99; ss=[s for s in subs if t0-.12<=s['a']<t1-.12]
    au=decode_audio(V+n+'.wav'); F=m.feature_extractor(au); nf=min(F.shape[-1],3000); F=np.pad(F,((0,0),(0,max(0,3000-F.shape[-1]))))[:,:3000]
    en=m.encode(F); txt=' '.join(s['text'] for s in ss); al=m.find_alignment(tk,[tk.encode(' '+txt)],en,nf)[0]
    # model word pieces -> our words, by counting letters
    ch=[]; 
    for w in al:
        c=re.sub(r'\s','',w['word']); 
        for j,_ in enumerate(c): ch.append((w['start']+(w['end']-w['start'])*j/len(c),w['start']+(w['end']-w['start'])*(j+1)/len(c)))
    env=np.abs(au); k=0
    for s in ss:
        s['w']=[]
        for w in s['text'].split():
            e=ch[k:k+len(w)]; k+=len(w); s['w'].append([w,round(t0+e[0][0],3),round(t0+e[-1][1],3)])
    print(n,'letters matched',k,len(ch))
    for s in ss: print('  ',f"{s['a']:.2f}-{s['b']:.2f}",' '.join(f"{w}@{a:.2f}-{b:.2f}" for w,a,b in s['w']))
json.dump(subs,open('../d2/words.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
