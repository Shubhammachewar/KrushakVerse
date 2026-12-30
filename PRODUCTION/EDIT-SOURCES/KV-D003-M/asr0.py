import sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=5,num_workers=3)
from concurrent.futures import ThreadPoolExecutor
def f(s):
    g,_=m.transcribe(f'{sys.argv[1]}/{s}.wav',language='hi',word_timestamps=True,condition_on_previous_text=False)
    return s,[(w.word,round(w.start,2),round(w.end,2)) for x in g for w in x.words]
with ThreadPoolExecutor(3) as p:
    for s,w in p.map(f,['s1a','s1b','s2a','s2b','s3a','s3b','s4a']): print(s,' '.join(f'{a}[{b}-{c}]' for a,b,c in w))
