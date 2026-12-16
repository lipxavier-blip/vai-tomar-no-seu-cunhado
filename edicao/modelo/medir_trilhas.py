"""Cada bloco de trilha contra a fala (janelas de 400 ms com gate, sem alerta, efeito e vinheta). Meta: 27 a 28 dB abaixo."""
import json, numpy as np, soundfile as sf
SR = 44100; w = int(.4 * SR); m = json.load(open('mapa.json'))
import os
fv = open('v.raw', 'rb'); pm = sf.SoundFile(f"ep{os.environ['EP']}_premaster.wav"); n = min(os.path.getsize('v.raw') // 4, len(pm)) // w; M = []; V = []
for c in range(0, n, 25):
    k = min(25, n - c); x = np.frombuffer(fv.read(k * w * 4), np.float32); y = pm.read(k * w, dtype='float32').mean(1)
    V += list(np.sqrt((x.reshape(k, w) ** 2).mean(1))); M += list(np.sqrt(((y - x).reshape(k, w) ** 2).mean(1)))
M = np.array(M); V = np.array(V)
T = np.arange(n) * .4; ok = np.ones(n, bool)
for t in m['alertas'] + [e[0] for e in m['efeitos']]: ok &= ~((T > t - 1) & (T < t + 6))
ok &= ~((T > m['vinheta'] - 1) & (T < m['vinheta'] + 22))
g = lambda x, th=10 ** -2.5: 20 * np.log10(np.sqrt((x[x > th] ** 2).mean()))
O = lambda t: next(oa + max(0, t - a) for a, b, oa in m['mapping'] if b >= t)
import ast
C = {t.targets[0].id: t.value for t in ast.parse(open('edit.py').read()).body if isinstance(t, ast.Assign) and isinstance(t.targets[0], ast.Name)}
c = lambda k: ast.literal_eval(C[k])
nome = lambda f: f[2:-4]
B = [(c('INTRO_SPLIT'), nome(c('FIRST_BED')))] + [(t, nome(f)) for t, f in c('BEDS')] + [(c('TCHAU_AT') - .1, '')]   # blocos lidos do topo do edit.py
fala = g(V[ok & (T < m['tchau'])]); print('fala %.1f dB' % fala)
for (a, f), (b, _) in zip(B, B[1:]):
    s = ok & (T > O(a) + 5) & (T < O(b) - 5); print(f'{f:9s} {O(a)/60:5.1f} min  {fala - g(M[s], 1e-5):.1f} dB abaixo')
