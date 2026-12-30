import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s01-l01-raju.wav': 'सागर भाई, तेरे धान में दाना तो एक भी नहीं! फसल फेल हो गई क्या?', 's1a.mp4': 'सागर भाई, तेरे धान में दाना तो एक भी नहीं! फसल फेल हो गई क्या? फेल नहीं राजू, अभी बचपन चल रहा है! धान के तीन पड़ाव होते हैं।', 's01-l02-sagar.wav': 'फेल नहीं राजू, अभी बचपन चल रहा है! धान के तीन पड़ाव होते हैं।', 's02-l03-sagar.wav': 'पहला— बढ़वार। पौधा जड़ जमाता है और कल्ले निकालता है, यानी एक पौधे से कई तने।', 's2a.mp4': 'पहला— बढ़वार। पौधा जड़ जमाता है और कल्ले निकालता है, यानी एक पौधे से कई तने।', 's02-l04-sagar.wav': 'दूसरा— बाली का पड़ाव। तने के अंदर बाली बनती है, फिर बाहर आकर फूलती है।', 's03-l05-raju.wav': 'और तीसरे पड़ाव में दावत?', 's3a.mp4': 'और तीसरे पड़ाव में दावत?', 's03-l06-sagar.wav': 'तीसरा— पकना। दाने में पहले दूध जैसा रस भरता है, फिर वो सख़्त और सुनहरा होता है।', 's04-l07-sagar.wav': 'फूल आने का समय सबसे नाज़ुक है— तब पानी की कमी से दाने खाली रह सकते हैं। पहले पड़ाव पहचानो, फिर काम तय करो।', 's4a.mp4': 'फूल आने का समय सबसे नाज़ुक है— तब पानी की कमी से दाने खाली रह सकते हैं। पहले पड़ाव पहचानो, फिर काम तय करो।', 's04-l08-raju.wav': 'सो जा बेटा, अभी तू छोटा है!', 's4b.mp4': 'सो जा बेटा, अभी तू छोटा है!'}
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
