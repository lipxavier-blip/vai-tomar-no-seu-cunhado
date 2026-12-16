import glob,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
for f in sys.argv[1:]:
    s,_=m.transcribe(f,language='pt',word_timestamps=True,condition_on_previous_text=False)
    print(f.split('/')[-1],' '.join(f'{w.word.strip()}[{w.start:.0f}]' if i%3==0 else w.word.strip() for i,w in enumerate(w for z in s for w in z.words)),flush=True)
