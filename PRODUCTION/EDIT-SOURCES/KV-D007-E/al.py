import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s01-l01-chacha-ji.wav': 'एक सवाल पूछूं बच्चों? आज के जमाने में… सफल किसान आखिर कौन होता है?', 's1a.mp4': 'एक सवाल पूछूं बच्चों? आज के जमाने में… सफल किसान आखिर कौन होता है?', 's02-l02-sagar.wav': 'जो अंदाज़े नहीं, मिट्टी जांच और रोज़ खेत देखकर फ़ैसला ले।', 's2a.mp4': 'जो अंदाज़े नहीं, मिट्टी जांच और रोज़ खेत देखकर फ़ैसला ले।', 's02-l03-ganesh.wav': 'जो रोज़ की छोटी-छोटी देखभाल और मेहनत में ढील न दे।', 's2b.mp4': 'जो रोज़ की छोटी-छोटी देखभाल और मेहनत में ढील न दे।', 's02-l04-laxman.wav': 'जो क्वालिटी संभाले और हर खर्च-बिक्री का हिसाब रखे।', 's2c.mp4': 'जो क्वालिटी संभाले और हर खर्च-बिक्री का हिसाब रखे।', 's02-l05-raju.wav': 'जो गलती से शर्माए नहीं— बल्कि हर दिन नया सीखने को तैयार रहे!', 's2d.mp4': 'जो गलती से शर्माए नहीं— बल्कि हर दिन नया सीखने को तैयार रहे!', 's03-l06-chacha-ji.wav': 'वाह! और जिसमें सब्र हो, गांव के लिए साथ हो… और धरती के लिए इज़्ज़त हो— वही असली सफल किसान है।', 's3a.mp4': 'वाह! और जिसमें सब्र हो, गांव के लिए साथ हो… और धरती के लिए इज़्ज़त हो— वही असली सफल किसान है।', 's04-l07-sagar.wav': 'ये थी कृषक विलेज की पहली कड़ी— खेती की बातें, गांव वालों के साथ! कल से हफ्ता 2 शुरू… राजू की बड़ी चुनौती के साथ!', 's4a.mp4': 'ये थी कृषक विलेज की पहली कड़ी— खेती की बातें, गांव वालों के साथ! कल से हफ्ता 2 शुरू… राजू की बड़ी चुनौती के साथ!'}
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
