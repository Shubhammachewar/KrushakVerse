import sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=7)
for f in sys.argv[1:]:
    s,_=m.transcribe(f,language='hi',word_timestamps=True,beam_size=3,vad_filter=False,condition_on_previous_text=False)
    print(f,' | '.join(f'[{x.start:.2f}-{x.end:.2f}] '+' '.join(f'{w.word.strip()}({w.start:.2f})' for w in x.words) for x in s),flush=True)
