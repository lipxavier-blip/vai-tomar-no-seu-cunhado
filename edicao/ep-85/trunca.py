import sys,soundfile as sf,scipy.signal as ss
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
t,a=sys.argv[1],float(sys.argv[2])
for b in map(float,sys.argv[3:]):
    f=sf.SoundFile(t+'_m.wav'); f.seek(int(a*44100)); x=f.read(int((b-a)*44100),dtype='float32'); x=x.mean(1) if x.ndim==2 else x
    s,_=m.transcribe(ss.resample_poly(x,160,441).astype('float32'),language='pt',condition_on_previous_text=False,without_timestamps=True); print(b,' '.join(z.text for z in s),flush=True)
