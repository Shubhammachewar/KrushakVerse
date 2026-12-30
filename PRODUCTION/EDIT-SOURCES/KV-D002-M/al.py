import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s1a.mp4':'इस बार पक्का… मेरा जुगाड़ पूरे कृषक विलेज को चौंका देगा!','s1b.mp4':'नमस्ते जी, मैं हूं राजू— गांव का सबसे बड़ा एक्सपेरिमेंटल किसान!','s2a.mp4':'राजू भाई… ये मक्का का खेत है या जासूसों का जाल?','s2b.mp4':'अरे तू बस देख! कोई चिड़िया तो छोड़ो, हवा भी बिना पूछे अंदर नहीं आएगी!','s3b.mp4':'…तो टेस्टिंग अभी चल रही है!','s4a.mp4':'शाम को मिलिए— आज असली मक्का की खेती भी सीखनी पड़ेगी!'}
TX.update({'s01-l01-raju.wav':TX['s1a.mp4']+' '+TX['s1b.mp4'],'s02-l02-sagar.wav':TX['s2a.mp4'],'s02-l03-raju.wav':TX['s2b.mp4'],'s03-l04-raju.wav':TX['s3b.mp4'],'s04-l05-sagar.wav':TX['s4a.mp4']})
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=10,local_files_only=True); tk=Tokenizer(m.hf_tokenizer,True,task='transcribe',language='hi'); R={}
for k,txt in TX.items():
    au=decode_audio(k); F=m.feature_extractor(au); nf=min(F.shape[-1],3000); F=np.pad(F,((0,0),(0,max(0,3000-F.shape[-1]))))[:,:3000]
    al=m.find_alignment(tk,[tk.encode(' '+txt)],m.encode(F),nf)[0]; ch=[]
    for w in al:
        x=re.sub(r'\s','',w['word'])
        for j in range(len(x)): ch.append((w['start']+(w['end']-w['start'])*j/len(x),w['start']+(w['end']-w['start'])*(j+1)/len(x)))
    q=0; W=[]
    for w in txt.split(): e=ch[q:q+len(w)]; q+=len(w); W.append([w,round(float(e[0][0]),2),round(float(e[-1][1]),2)])
    h=800; n=len(au)//h; lev=10*np.log10((au[:n*h].reshape(n,h)**2).mean(1)+1e-9); R[k]=dict(w=W,lev=[round(float(x)) for x in lev])
    print(k,' '.join(f'{w}@{a}-{b}' for w,a,b in W)); print('   dB/0.05s:',' '.join(f'{x:.0f}' for x in lev[:178]),flush=True)
json.dump(R,open('al.json','w',encoding='utf-8'),ensure_ascii=False)
