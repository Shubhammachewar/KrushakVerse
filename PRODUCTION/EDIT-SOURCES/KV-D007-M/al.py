import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s01-l01-chacha-ji.wav': 'पूरा हफ्ता खेतों में पसीना… और रविवार को सबका एक ही अड्डा— चाय की टपरी!', 's1a.mp4': 'पूरा हफ्ता खेतों में पसीना… और रविवार को सबका एक ही अड्डा— चाय की टपरी!', 's01-l02-ganesh.wav': 'पर चाचा जी, आज चाय का बिल कौन देगा?', 's1b.mp4': 'पर चाचा जी, आज चाय का बिल कौन देगा?', 's02-l03-laxman.wav': 'हिसाब पक्का है— एक तरबूज के चक्कर में राजू पर पूरे हफ्ते की चाय उधार है!', 's2a.mp4': 'हिसाब पक्का है— एक तरबूज के चक्कर में राजू पर पूरे हफ्ते की चाय उधार है!', 's02-l04-ganesh.wav': 'और हां राजू, वो टिन वाला अलार्म अभी भी बजता है क्या?', 's2b.mp4': 'और हां राजू, वो टिन वाला अलार्म अभी भी बजता है क्या?', 's02-l05-raju.wav': 'अरे यार, दोस्त हो या दुश्मन?!', 's2c.mp4': 'अरे यार, दोस्त हो या दुश्मन?!', 's03-l06-raju.wav': 'ठीक है भाई, चाय मेरी तरफ़ से! पर सागर— कल से चुनौती पक्की! देखते हैं किसका खेत पहले बाज़ी मारता है!', 's3a.mp4': 'ठीक है भाई, चाय मेरी तरफ़ से! पर सागर— कल से चुनौती पक्की! देखते हैं किसका खेत पहले बाज़ी मारता है!', 's03-l07-sagar.wav': 'मंज़ूर है राजू— शर्त बस इतनी, बिना शॉर्टकट के!', 's04-l08-chacha-ji.wav': 'आज शाम मिलते हैं चौक पर— सवाल बड़ा है: सफल किसान आखिर कौन होता है?', 's4a.mp4': 'आज शाम मिलते हैं चौक पर— सवाल बड़ा है: सफल किसान आखिर कौन होता है?'}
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
