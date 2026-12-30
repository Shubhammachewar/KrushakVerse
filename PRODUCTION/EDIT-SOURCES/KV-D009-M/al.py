import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s01-l01-ganesh.wav': 'अरे सुनो तो सही! मेरी क्यारी में चोरी हो गई— पत्ते ही पत्ते, बैंगन एक भी नहीं!', 's02-l02-raju.wav': 'चोर बड़ा चालाक है… पत्ते छोड़ गया, सिर्फ़ बैंगन ले गया!', 's02-l03-sagar.wav': 'चोरी नहीं हुई, यहां तो फूल ही गिनती के हैं। गणेश, खाद कब-कब डाली थी?', 's03-l04-ganesh.wav': 'एक बार डाली… फिर लगा थोड़ी और… फिर थोड़ी और!', 's03-l05-sagar.wav': 'कहीं लिखा है? नहीं? तो अभी सिर्फ़ शक है— खाद भी वजह हो सकती है, मौसम भी।', 's04-l06-raju.wav': "केस सुलझ गया! चोर का नाम है— 'थोड़ी और'!", 's04-l07-ganesh.wav': 'शाम को हिसाब लगाते हैं— मेरी क्यारी को आखिर चाहिए क्या!', 's1a.mp4': 'अरे सुनो तो सही! मेरी क्यारी में चोरी हो गई— पत्ते ही पत्ते, बैंगन एक भी नहीं!', 's2a.mp4': 'चोर बड़ा चालाक है… पत्ते छोड़ गया, सिर्फ़ बैंगन ले गया! चोरी नहीं हुई, यहां तो फूल ही गिनती के हैं। गणेश, खाद कब-कब डाली थी?', 's3a.mp4': 'एक बार डाली… फिर लगा थोड़ी और… फिर थोड़ी और! कहीं लिखा है? नहीं? तो अभी सिर्फ़ शक है— खाद भी वजह हो सकती है, मौसम भी।', 's4a.mp4': "केस सुलझ गया! चोर का नाम है— 'थोड़ी और'!", 's4b.mp4': 'शाम को हिसाब लगाते हैं— मेरी क्यारी को आखिर चाहिए क्या!'}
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
