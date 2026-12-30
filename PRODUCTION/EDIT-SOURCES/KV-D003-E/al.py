import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
L=['सब्ज़ी की खेती में एक दिन की लापरवाही… सीधे मंडी की जेब पर असर डालती है!','राम-राम जी, मैं हूं गणेश— और ये है मेरी सब्ज़ी की बारी!','अनाज के मुकाबले सब्ज़ियां जल्दी बढ़ती और जल्दी बदलती हैं। इसलिए रोज़ दो काम पक्के— पत्तों के नीचे की जांच ताकि दिक्कत शुरुआत में दिखे,','और क्यारियों की हल्की साफ़-सफ़ाई।','और हां— तुड़ाई प्यार से करो और छांव में रखो! दबी हुई या मुरझाई सब्ज़ी कोई नहीं लेता।','कल सुबह मिलिए लक्ष्मण से— उसके तरबूज वाले करोड़पति सपने सुनने हैं तो!']
TX={'s1a.mp4':L[0],'s1b.mp4':L[1],'s2a.mp4':L[2],'s3a.mp4':L[4],'s4a.mp4':L[5],'s01-l01-ganesh.wav':L[0]+' '+L[1],'s02-l02-ganesh.wav':L[2]+' '+L[3],'s03-l03-ganesh.wav':L[4],'s04-l04-ganesh.wav':L[5]}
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
