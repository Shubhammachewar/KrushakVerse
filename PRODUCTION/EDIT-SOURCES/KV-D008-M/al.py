import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s01-l01-raju.wav': 'फ़ैसला हो गया सागर! मेरा मक्का तेरे धान से तीन हाथ ऊंचा है— मैं जीत गया!', 's1a.mp4': 'फ़ैसला हो गया सागर! मेरा मक्का तेरे धान से तीन हाथ ऊंचा है— मैं जीत गया!', 's02-l02-sagar.wav': 'राजू, ये तो ऊंट और बकरी की लंबाई का मुकाबला हुआ!', 's2a.mp4': 'राजू, ये तो ऊंट और बकरी की लंबाई का मुकाबला हुआ! तो बकरी ने हार मान ली?', 's02-l03-raju.wav': 'तो बकरी ने हार मान ली?', 's3a.mp4': 'अरे, मुकाबला कद का नहीं, देखभाल का करो!', 's03-l04-chacha-ji.wav': 'अरे, मुकाबला कद का नहीं, देखभाल का करो!', 's03-l05-sagar.wav': 'तो शर्त ये— सात दिन, रोज़ सुबह दस मिनट अपने खेत का चक्कर। जो एक दिन चूका, वो हारा!', 's3b.mp4': 'तो शर्त ये— सात दिन, रोज़ सुबह दस मिनट अपने खेत का चक्कर। जो एक दिन चूका, वो हारा!', 's04-l06-raju.wav': 'बस दस मिनट? बाएं हाथ का खेल है! कल सुबह पांच बजे देख लेना!', 's4a.mp4': 'बस दस मिनट? बाएं हाथ का खेल है! कल सुबह पांच बजे देख लेना!', 's04-l07-chacha-ji.wav': 'ये लड़का आज तक सात बजे से पहले उठा है क्या?', 's4b.mp4': 'ये लड़का आज तक सात बजे से पहले उठा है क्या?'}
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
