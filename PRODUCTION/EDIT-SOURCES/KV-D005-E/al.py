import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
A='चाचा जी, अब जमाना बदल गया! मोबाइल, मौसम ऐप, नई मशीनें— पुरानी बातें अब पुरानी हो गईं!'; B='ओहो! तो क्या मिट्टी का रंग और फसल की हालत देखना भी फ़ोन सिखाएगा?'; C='दोनों सही हो! चाचा जी का अनुभव सिखाता है खेत को करीब से समझना… और नई तकनीक— जैसे मिट्टी जांच, सही मौसम सूचना और रिकॉर्ड—'; C2='हमें अंदाज़े से बचाती है।'; D='बात तो तू सही बोला सागर… जड़ पुरानी हो और हवा नई, तभी पेड़ मजबूत खड़ा रहता है!'; E='अरे वाह चाचा जी— ये तो कमाल की बात कह दी!'; F='कल सुबह सरपंच जी ने पंचायत बुलाई है— लगता है गांव में कोई बड़ा ऐलान होने वाला है!'
TX={'s1a.mp4':A,'s01-l01-raju.wav':A,'s1b.mp4':B,'s01-l02-chacha-ji.wav':B,'s2a.mp4':C,'s02-l03-sagar.wav':C+' '+C2,'s3a.mp4':D,'s03-l04-chacha-ji.wav':D,'s3b.mp4':E,'s03-l05-raju.wav':E,'s4a.mp4':F,'s04-l06-sagar.wav':F}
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
