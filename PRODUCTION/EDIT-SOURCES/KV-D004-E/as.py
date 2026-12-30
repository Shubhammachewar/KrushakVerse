import sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=5)
for f in sys.argv[1:]:
    s,_=m.transcribe(f,language='hi',word_timestamps=True,beam_size=5)
    print(f,' '.join('%s(%.2f-%.2f)'%(w.word.strip(),w.start,w.end) for x in s for w in x.words),flush=True)
