import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
A='शांति… शांति! अरे एक साथ चार लोग बोलोगे तो फ़ैसला कैसे होगा?! आज गांव के लिए एक बहुत ज़रूरी ऐलान है!'; B='सरपंच जी! गांव में मुफ़्त ड्रोन बंट रहा है क्या?'; C='नहीं-नहीं, मंडी में नया दाम तय हुआ है?'; D='या सबकी सब्ज़ी खरीदने बड़ी गाड़ी आ रही है?'; E='न ड्रोन, न लॉटरी— अब पूरे गांव में होगी मिट्टी की जांच! और हां, जल्द ही डॉक्टर शर्मा भी आने वाले हैं।'; F='अरे… मिट्टी में क्या देखना है? वह तो भूरी ही होती है!'; G='शाम को मिलिए— बताता हूं भूरी मिट्टी के अंदर क्या-क्या राज़ छुपे होते हैं!'
TX={'s1a.mp4':A,'s01-l01-sarpanch.wav':A,'s2a.mp4':B,'s02-l02-raju.wav':B,'s2b.mp4':C,'s02-l03-laxman.wav':C,'s2c.mp4':D,'s02-l04-ganesh.wav':D,'s3a.mp4':E,'s03-l05-sarpanch.wav':E,'s3b.mp4':F,'s03-l06-raju.wav':F,'s4a.mp4':G,'s04-l07-sagar.wav':G}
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
