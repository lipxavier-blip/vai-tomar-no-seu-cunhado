"""Corta as prévias de checagem do corte renderizado: vinheta, cada America alert, cada pedido ao Rômulo, cada bipe e a saída.
Uso: EP=81 V=1 python3 previas.py   → pasta "Temporada 6/<EP>/prévias corte <V>/" com mp3 numerados por ordem no episódio."""
import json, os, subprocess
EP, V = os.environ['EP'], os.environ['V']
base = os.path.expanduser(f'~/Podcasts/Vai Tomar no Seu Cunhado/Temporada 6/{EP}')
src = os.environ.get('OUT') or f'{base}/Episódio {EP} - corte {V} (normalizado).mp3'
dst = os.environ.get('DST') or f'{base}/prévias corte {V}'; os.makedirs(dst, exist_ok=True)
m = json.load(open('mapa.json'))
mm = lambda t: f'{int(t//60):02d}m{int(t%60):02d}s'
clips = [(0, 35, 'inicio'), (m['vinheta'] - 15, m['vinheta'] + 20, 'vinheta')]
O = lambda t: next(oa + t - a for a, b, oa in m['mapping'] if a <= t <= b)
clips += [(O(t) - 8, O(t) + 8, n) for t, n in ((2766.9, 'corte eu to gritando'), (2612.3, 'corte do mudo'), (13.6, 'corte do bastidor'), (2842.0, 'reverb no bruno'))]
clips += [(t - 8, t + 8, 'america alert') for t in m['alertas']]
clips += [(t - 8, t + 10, 'romulo ' + os.path.splitext(f)[0].removeprefix('sfx_')) for t, f in m['efeitos']]
clips += [(t - 10, t + 8, 'bipe') for t in m.get('bipes', [])]
clips += [(m['tchau'] - 45, m['fim'], 'saida')]
for i, (a, b, nome) in enumerate(sorted(clips), 1):
    a = max(0, a); f = f'{dst}/{i:02d} {nome} ({mm(a)}).mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.2f}', '-t', f'{b-a:.2f}', '-i', src,
                    '-af', 'afade=t=in:d=0.3,asetnsamples=n=1152:p=1', '-c:a', 'libmp3lame', '-b:a', '192k', f], check=True)
    print(f)
