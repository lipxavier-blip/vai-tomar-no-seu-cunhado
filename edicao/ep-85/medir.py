import numpy as np, soundfile as sf, subprocess, os
SR=44100; W=441; E={}
for s in ('fel','bru'):
    x,_=sf.read(s+'.wav',dtype='float32'); n=len(x)//W
    e=10*np.log10((x[:n*W].reshape(n,W)**2).mean(1)+1e-12); E[s]=e
    nz=e>-110
    print(s,'dur',round(len(x)/SR,1),'silêncio digital %',round(100*(~nz).mean(),1),'piso p5/p10/p20 sem zeros',np.percentile(e[nz],[5,10,20]).round(1),'fala p90/p95',np.percentile(e[nz],[90,95]).round(1),'amostras clipadas',int((abs(x)>0.99).sum()))
    z=~nz; i=0; r=[]
    while i<n:
        if z[i]:
            j=i
            while j<n and z[j]: j+=1
            if j-i>=1000: r.append((round(i/100,1),round((j-i)/100,1)))
            i=j
        else: i+=1
    print('  zeros >=10 s:',r[-12:])
    act=np.where(e>-40)[0]; print('  última energia de fala:',act[-1]/100)
p=os.path.expanduser('~/Downloads/85.mp3')
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,dtype='float32')
n=len(y)//W; m=10*np.log10((y[:n*W].reshape(n,W)**2).mean(1)+1e-12)
def env(e): 
    v=np.clip(e,-60,0); return v-v.mean()
for s in ('fel','bru'):
    for c in (600,1800,3000):
        a=env(E[s][c*100:c*100+6000]); best=(-9,0)
        for d in range(-1000,1001,2):
            b=m[c*100+d:c*100+d+6000]
            if len(b)<6000: continue
            b=env(b); r=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9)
            best=max(best,(float(r),d/100))
        print('85.mp3 x',s,'em',c,'s: correlação',round(best[0],2),'atraso',best[1])
