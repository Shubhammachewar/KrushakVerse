import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
A='अरे हमारे ज़माने में तो हम बिना फ़ोन के बारिश का टाइम बता देते थे! बस बादल देखा, हवा सूंघी… और कह दिया—'; A2='आज छाता लेकर चलो!'; G1='वाह चाचा जी! सच में?'; R1='चाचा जी, आज क्या कहती है हवा? बारिश होगी?'; C1='बिलकुल नहीं! धूप चमकेगी!'; G2='चाचा जी… आपने छाता पहले से क्यों रखा है?!'; C2='अरे अनुभव इसी को कहते हैं रे!'; C3='शाम को आओ— पुराना अनुभव और नई खेती, दोनों का जोड़ बताते हैं!'
TX={'s1a.mp4':A,'s01-l01-chacha-ji.wav':A+' '+A2,'s2a.mp4':G1,'s02-l02-ganesh.wav':G1,'s2b.mp4':R1,'s02-l03-raju.wav':R1,'s2c.mp4':C1,'s02-l04-chacha-ji.wav':C1,'s03-l05-ganesh.wav':G2,'s3a.mp4':C2,'s03-l06-chacha-ji.wav':C2,'s4a.mp4':C3,'s04-l07-chacha-ji.wav':C3}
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
