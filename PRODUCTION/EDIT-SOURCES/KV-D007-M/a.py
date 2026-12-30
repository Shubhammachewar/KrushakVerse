from faster_whisper import WhisperModel
import sys
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=5,local_files_only=True)
for i in sys.argv[1:]:
    s,_=m.transcribe(f'c{i}.mp4',language='hi',beam_size=3,word_timestamps=True,condition_on_previous_text=False)
    print(f'c{i}',' '.join(f'{w.word.strip()}({w.start:.1f})' for q in s for w in q.words),flush=True)
