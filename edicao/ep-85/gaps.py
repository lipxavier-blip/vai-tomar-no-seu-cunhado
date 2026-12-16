"""Pausas em que as duas faixas ficam abaixo de -50 dB (energia em janelas de 10 ms), juntando silêncios separados por até 150 ms."""
import sys, numpy as np, soundfile as sf
SR = 44100; W = 441
suf = sys.argv[1] if len(sys.argv) > 1 else 'd'
E = {}
for s in ('fel', 'bru'):
    x, _ = sf.read(f'{s}_{suf}.wav', dtype='float32'); x = x.mean(1) if x.ndim == 2 else x
    n = len(x) // W; E[s] = 10 * np.log10((x[:n * W].reshape(n, W) ** 2).mean(1) + 1e-12)
    np.save(f'E10_{s}.npy', E[s])
n = max(len(E['fel']), len(E['bru']))   # ep 85: a faixa do Felipe acaba antes; o que falta conta como silêncio
for s in E: E[s] = np.pad(E[s], (0, n - len(E[s])), constant_values=-120)
q = (E['fel'][:n] < -50) & (E['bru'][:n] < -50)
runs = []; i = 0
while i < n:
    if q[i]:
        j = i
        while j < n and q[j]: j += 1
        if runs and i - runs[-1][1] <= 15: runs[-1][1] = j
        else: runs.append([i, j])
        i = j
    else: i += 1
g = np.array([(a / 100, (b - a) / 100) for a, b in runs if b - a >= 20])
np.save('gaps.npy' if suf == 'd' else f'gaps_{suf}.npy', g)
print(len(g), 'pausas >= 0,2 s;', (g[:, 1] > 0.9).sum(), 'acima de 0,9 s; maior', g[:, 1].max())
