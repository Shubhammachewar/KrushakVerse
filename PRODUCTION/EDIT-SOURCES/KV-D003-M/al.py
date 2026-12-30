import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
L=['हट जाओ भाई… आज मंडी में एक मिनट की देरी मतलब सारा खेल ख़त्म!','ताज़ा माल है भाई, ताज़ा माल!','ओ रे रॉकेट भाई! सब्ज़ी बेचने आए हो या क्रिकेट खेलने?','अरे लक्ष्मण भाई… सुबह से बस भाग रहा हूं!','जल्दी अच्छी बात है, पर टोकरा उलटा मत करना। ताज़ा और छांटा हुआ माल रखोगे, तो ग्राहक खुद रुककर देखेगा!','ओह हो… मतलब भागना कम, सजाना ज़्यादा?','शाम को आओ मेरी बारी पर— दिखाता हूं असली सब्ज़ी वाला! क्यों लक्ष्मण भाई?']
TX=dict(zip(['s1a.mp4','s1b.mp4','s2a.mp4','s2b.mp4','s3a.mp4','s3b.mp4','s4a.mp4'],L)); TX.update({'s01-l01-ganesh.wav':L[0]+' '+L[1],'s02-l02-laxman.wav':L[2],'s02-l03-ganesh.wav':L[3],'s03-l04-laxman.wav':L[4],'s03-l05-ganesh.wav':L[5],'s04-l06-ganesh.wav':L[6]})
part=int(sys.argv[1]); TX={k:v for i,(k,v) in enumerate(TX.items()) if i%3==part}
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=5,local_files_only=True); tk=Tokenizer(m.hf_tokenizer,True,task='transcribe',language='hi'); R={}
for k,txt in TX.items():
    au=decode_audio(k); F=m.feature_extractor(au); nf=min(F.shape[-1],3000); F=np.pad(F,((0,0),(0,max(0,3000-F.shape[-1]))))[:,:3000]
    al=m.find_alignment(tk,[tk.encode(' '+txt)],m.encode(F),nf)[0]; ch=[]
    for w in al:
        x=re.sub(r'\s','',w['word'])
        for j in range(len(x)): ch.append((w['start']+(w['end']-w['start'])*j/len(x),w['start']+(w['end']-w['start'])*(j+1)/len(x)))
    q=0; W=[]
    for w in txt.split(): e=ch[q:q+len(w)]; q+=len(w); W.append([w,round(float(e[0][0]),2),round(float(e[-1][1]),2)])
    h=800; n=len(au)//h; lev=10*np.log10((au[:n*h].reshape(n,h)**2).mean(1)+1e-9); R[k]=dict(w=W,lev=[round(float(x)) for x in lev])
    print(k,' '.join(f'{w}@{a}-{b}' for w,a,b in W)); print('   dB/0.05s:',' '.join(f'{x:.0f}' for x in lev[:280]),flush=True)
json.dump(R,open(f'al{part}.json','w',encoding='utf-8'),ensure_ascii=False)
