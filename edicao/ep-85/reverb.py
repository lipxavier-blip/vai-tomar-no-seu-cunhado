"""Reverb na voz do Bruno do "coloca um reverbzinho agora" até o "Esquece, Rômulo" do Felipe (decisão do mapa). Saída: bru_r.wav; fel_r.wav = fel_m.wav"""
import numpy as np, soundfile as sf, scipy.signal as ss, os
SR = 44100; A, B = 2839.6, 2845.25; T = 1.8
x, _ = sf.read('bru_m.wav', dtype='float32'); x = x.mean(1) if x.ndim == 2 else x
seg = x[int(A * SR):int(B * SR)].copy(); r = int(0.03 * SR); seg[-r:] *= np.linspace(1, 0, r)
t = np.arange(int(T * SR)) / SR
ir = np.random.default_rng(85).standard_normal(len(t)) * 10 ** (-3 * t / T)          # cai 60 dB em T s
ir = ss.sosfilt(ss.butter(2, [250, 5000], 'bandpass', fs=SR, output='sos'), ir); ir[:int(0.02 * SR)] = 0
wet = ss.fftconvolve(seg, ir); wet *= 0.8 * np.sqrt((seg ** 2).mean()) / np.sqrt((wet[:len(seg)] ** 2).mean())
i = int(A * SR); x[i:i + len(wet)] += wet.astype('float32')
sf.write('bru_r.wav', np.clip(x, -0.95, 0.95), SR, subtype='FLOAT')
if os.path.lexists('fel_r.wav'): os.remove('fel_r.wav')
os.symlink('fel_m.wav', 'fel_r.wav'); print('ok reverb')
