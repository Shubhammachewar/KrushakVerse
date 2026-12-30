import json
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=8,local_files_only=True)
o={}
for k in ['s1a','s1b','s2b','s3a','s3b','s4a','s4b']:
    seg,_=m.transcribe(k+'.mp4',language='hi',beam_size=5,condition_on_previous_text=False,word_timestamps=True)
    o[k]=[[w.word.strip(),round(w.start,2),round(w.end,2),round(w.probability,2)] for s in seg for w in (s.words or [])]
    print(k,' '.join(f'{w}@{a}-{b}' for w,a,b,p in o[k]),flush=True)
json.dump(o,open('stt.json','w',encoding='utf-8'),ensure_ascii=False)
