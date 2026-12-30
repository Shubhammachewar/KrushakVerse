import json,re,sys,numpy as np
from faster_whisper import WhisperModel,decode_audio
from faster_whisper.tokenizer import Tokenizer
TX={'s1a':'हर रोज़ दस मिनट खेत में घूमो… आधी परेशानी पहले ही पकड़ में आ जाएगी!','s1b':'अरे सागर भाई! कौन-सी जादुई दवाई डालते हो? खेत इतना हरा क्यों है?','s3a':'अरे सागर भाई! कौन-सी जादुई दवाई डालते हो? खेत इतना हरा क्यों है?','s3b':'आराम से भाई! पहले खेत देखो, फिर फ़ैसला लो।','s4a':'बिना देखे अंदाज़ा लगाने से नुकसान होता है।','s4b':'कल सुबह मिलिए राजू के मक्का के खेत में— वहां कुछ मज़ेदार होने वाला है!'}
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=6,local_files_only=True); tk=Tokenizer(m.hf_tokenizer,True,task='transcribe',language='hi'); R={}
for k,txt in TX.items():
    au=decode_audio(k+'.mp4'); F=m.feature_extractor(au); nf=min(F.shape[-1],3000); F=np.pad(F,((0,0),(0,max(0,3000-F.shape[-1]))))[:,:3000]
    al=m.find_alignment(tk,[tk.encode(' '+txt)],m.encode(F),nf)[0]; ch=[]
    for w in al:
        x=re.sub(r'\s','',w['word'])
        for j in range(len(x)): ch.append((w['start']+(w['end']-w['start'])*j/len(x),w['start']+(w['end']-w['start'])*(j+1)/len(x)))
    q=0; W=[]
    for w in txt.split(): e=ch[q:q+len(w)]; q+=len(w); W.append([w,round(float(e[0][0]),2),round(float(e[-1][1]),2)])
    h=800; n=len(au)//h; lev=10*np.log10((au[:n*h].reshape(n,h)**2).mean(1)+1e-9); R[k]=dict(w=W,lev=[round(float(x)) for x in lev])
    print(k,' '.join(f'{w}@{a}-{b}' for w,a,b in W)); print('   dB/0.05s:',' '.join(f'{x:.0f}' for x in lev[:140]),flush=True)
json.dump(R,open('al.json','w',encoding='utf-8'),ensure_ascii=False)
