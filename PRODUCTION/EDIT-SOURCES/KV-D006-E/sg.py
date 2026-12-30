from faster_whisper import WhisperModel,decode_audio
import numpy as np
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=8,local_files_only=True); a=decode_audio('s1a.mp4')
for x,y in((0,1.95),(1.95,2.8),(2.85,4.15),(4.2,5.52),(5.5,6.6),(6.6,8)):
    p=np.pad(a[int(x*16000):int(y*16000)],(4000,8000)); s,_=m.transcribe(p,language='hi',beam_size=3,condition_on_previous_text=False,temperature=0,max_new_tokens=30); print(x,y,' | '.join(f'{q.text} (nospeech {q.no_speech_prob:.2f})' for q in s),flush=True)
