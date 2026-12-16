"""Transcreve trechos das faixas (conferência): python3 ouve.py a b [a b ...]"""
import sys,soundfile as sf,scipy.signal as ss
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
v=list(map(float,sys.argv[1:]))
for a,b in zip(v[::2],v[1::2]):
    for t in('fel','bru'):
        f=sf.SoundFile(t+'_d.wav'); f.seek(int(a*44100)); x=f.read(int((b-a)*44100),dtype='float32'); x=x.mean(1) if x.ndim==2 else x
        if not len(x): continue
        s,_=m.transcribe(ss.resample_poly(x,160,441).astype('float32'),language='pt',word_timestamps=True,condition_on_previous_text=False)
        print(f'{a:.0f}-{b:.0f} {t}:',' '.join(f'{w.word.strip()}[{a+w.end:.1f}]' for z in s for w in z.words),flush=True)
