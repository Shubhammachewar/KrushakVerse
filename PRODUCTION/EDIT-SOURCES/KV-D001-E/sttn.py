from faster_whisper import WhisperModel
import json
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=8); o={}
for k in ('n2a','n3a'):
    s,_=m.transcribe(k+'.mp4',language='hi',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    o[k]=[(w.word.strip(),round(w.start,2),round(w.end,2)) for x in s for w in x.words]; print(k,o[k])
json.dump(o,open('sttn.json','w',encoding='utf-8'),ensure_ascii=False)
