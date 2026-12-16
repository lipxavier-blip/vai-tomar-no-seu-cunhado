import subprocess, numpy as np
for s in ['fel','bru']:
    raw = subprocess.run(['ffmpeg','-v','error','-i',f'{s}_p.wav','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); w=4096; n=len(x)//w
    fr = x[:n*w].reshape(n,w); db = 10*np.log10((fr**2).mean(1)+1e-12)
    nz = db[db>-110]; q = fr[(db>-110)&(db<np.percentile(nz,15))]
    sp = np.abs(np.fft.rfft(q*np.hanning(w),axis=1)).mean(0); f=np.fft.rfftfreq(w,1/44100)
    L=20*np.log10(sp+1e-12); med=np.array([np.median(L[max(0,i-20):i+20]) for i in range(len(L))])
    pk=np.argsort(L-med)[::-1]; out=[]
    for i in pk:
        if f[i]<60: continue
        if all(abs(f[i]-o)>50 for o,_ in out): out.append((f[i],L[i]-med[i]))
        if len(out)==6: break
    print(s, ' '.join(f'{a:.0f}Hz+{b:.1f}' for a,b in out))
