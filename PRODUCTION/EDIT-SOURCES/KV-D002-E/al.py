import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s1a.mp4':'सागर भाई, मैंने सोचा ज़्यादा पौधे डाल दूंगा तो ज़्यादा भुट्टे मिलेंगे… पर ये कोने वाले पौधे कमज़ोर क्यों लग रहे हैं?','s1b.mp4':'गलती यही है राजू— पौधों को भी सांस लेने और धूप की जगह चाहिए!','s2a.mp4':'मक्का में तीन सीधी आदतें ध्यान रखो— किस्म और मौसम के हिसाब से सही दूरी, कतारों में खरपतवार की सफाई, और पानी निकासी की जांच।','s3a.mp4':'मतलब असली आइडिया जुगाड़ नहीं, सही दूरी और देखभाल है! और सही दूरी किस्म देखकर पूछनी पड़ेगी?','s4a.mp4':'बिल्कुल! अपने क्षेत्र के केवीके या कृषि सलाह से पक्का कर लो।','s4b.mp4':'कल सुबह मिलेंगे गणेश से— मंडी की भगदड़ के साथ!'}
TX.update({'s01-l01-raju.wav':TX['s1a.mp4'],'s01-l02-sagar.wav':TX['s1b.mp4'],'s02-l03-sagar.wav':TX['s2a.mp4']+' वरना पानी रुकते ही जड़ें परेशान होती हैं।','s03-l04-raju.wav':TX['s3a.mp4'],'s04-l05-sagar.wav':TX['s4a.mp4']+' '+TX['s4b.mp4']})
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
