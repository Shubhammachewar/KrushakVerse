import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
A='सारा तरबूज एक ही ढेर में बेचोगे… तो सबसे अच्छे फल की कीमत भी घट जाएगी!'; N='नमस्कार, मैं हूं लक्ष्मण— और मेरा एक ही उसूल है: भाव से पहले क्वालिटी बोलती है!'; B='मंडी में अच्छा सौदा सिर्फ़ किस्मत से नहीं मिलता। तीन बातें पक्की रखो— एक: फल को संभालकर उठाओ और नर्म पुआल पर रखो ताकि खरोंच न लगे।'; B2='दो: आकार और हालत के हिसाब से अलग-अलग छांटो।'; C='और तीन: हर खर्च और बिक्री का छोटा-सा हिसाब लिखो! गारंटी कोई नहीं देता भाई, पर साफ़ माल और पक्का हिसाब आपकी ताकत बढ़ाता है।'; D='कल सुबह चाय की टपरी पर चाचा जी पुराने ज़माने के किस्से खोलने वाले हैं— मिस मत करना!'
TX={'s1a.mp4':A,'s01-l01-laxman.wav':A+' '+N,'s02-l02-laxman.wav':B+' '+B2,'s2a.mp4':B,'s3a.mp4':C,'s03-l03-laxman.wav':C,'s4a.mp4':D,'s04-l04-laxman.wav':D}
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
