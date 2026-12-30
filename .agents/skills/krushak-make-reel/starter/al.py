import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s01-l01-ganesh.wav': 'सब्ज़ी को ज़रूरत से ज़्यादा खाद खिलाओगे, तो पत्ते बढ़ेंगे… और टोकरी खाली रह सकती है!', 's02-l02-sagar.wav': 'खाद से पहले तीन सवाल पूछो। पहला— मिट्टी में पहले से क्या है? ये मिट्टी की जांच बताएगी।', 's03-l03-sagar.wav': 'दूसरा— पौधा किस उम्र में है? बढ़ते समय की ज़रूरत अलग, फूल-फल के समय की अलग।', 's03-l04-ganesh.wav': 'तीसरा मैं बताता हूं— अब तक क्या-क्या डाला है? तारीख़ के साथ लिखो!', 's04-l05-sagar.wav': 'अच्छी सड़ी गोबर खाद या कंपोस्ट मिट्टी को सहारा देती है। सही मात्रा अपने KVK से पूछो।', 's04-l06-ganesh.wav': "आज से मेरी क्यारी में 'थोड़ी और' की एंट्री बंद!", 's1a.mp4': 'सब्ज़ी को ज़रूरत से ज़्यादा खाद खिलाओगे, तो पत्ते बढ़ेंगे… और टोकरी खाली रह सकती है!', 's2a.mp4': 'खाद से पहले तीन सवाल पूछो। पहला— मिट्टी में पहले से क्या है? ये मिट्टी की जांच बताएगी।', 's3a.mp4': 'दूसरा— पौधा किस उम्र में है? बढ़ते समय की ज़रूरत अलग, फूल-फल के समय की अलग। तीसरा मैं बताता हूं— अब तक क्या-क्या डाला है? तारीख़ के साथ लिखो!', 's4a.mp4': 'अच्छी सड़ी गोबर खाद या कंपोस्ट मिट्टी को सहारा देती है। सही मात्रा अपने KVK से पूछो।', 's4b.mp4': "आज से मेरी क्यारी में 'थोड़ी और' की एंट्री बंद!"}
part=int(sys.argv[1]); TX={k:v for i,(k,v) in enumerate(TX.items()) if i%3==part}
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4,local_files_only=True); tk=Tokenizer(m.hf_tokenizer,True,task='transcribe',language='hi'); R={}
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
