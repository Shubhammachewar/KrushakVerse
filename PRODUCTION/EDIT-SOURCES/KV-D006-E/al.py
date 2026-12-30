import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
A='बिना जांच खाद डालना… वैसा ही है जैसे बिना रिपोर्ट के दवाई खाना!'; B='सही बात है सागर! बाहर से सब मिट्टी एक जैसी दिखती है, पर अंदर की ताकत हर खेत में अलग होती है।'; C='मिट्टी जांच से पता चलता है कि मिट्टी में किन पोषक तत्वों की कमी है, क्या ज़्यादा है, और मिट्टी कितनी उपजाऊ या अम्लीय-क्षारीय है। इससे अंदाज़े से ज़्यादा खर्च नहीं होता और मिट्टी की सेहत भी बचती है।'; C2='मिट्टी जांच से पता चलता है कि मिट्टी में किन पोषक तत्वों की कमी है, क्या ज़्यादा है, और मिट्टी कितनी अम्लीय-क्षारीय है।'; D='कोई भी फ़ॉर्मूला हर खेत पर नहीं चलता। सही नमूना लेने और रिपोर्ट समझने के लिए अपने नजदीकी केवीके या सरकारी मिट्टी जांच केंद्र की मदद लें।'; E='पहले जांच, फिर खाद! कल रविवार को मिलते हैं चाय की टपरी पर— पूरा गांव एक साथ!'
TX={'s1a.mp4':A,'s01-l01-sagar.wav':A,'s1b.mp4':B,'s01-l02-sarpanch.wav':B,'s2a.mp4':C2,'s02-l03-sagar.wav':C,'s3a.mp4':D,'s03-l04-sarpanch.wav':D,'s4a.mp4':E,'s04-l05-sagar.wav':E}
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
