"""VERSÃO LEVE (ep 85): lê e grava em pedaços pelo disco (memmap), pico de poucas centenas de MB.
Montagem do Vai Tomar (modelo a partir do ep 80). Roda via master.sh, que define EP.
Edite só o bloco de tempos abaixo; todos os tempos são na linha do tempo do Riverside (segundos)."""
import json, os
import numpy as np, soundfile as sf
SR = 44100
S = lambda t: int(round(t * SR))
EP = os.environ['EP']

# vozes somadas e já limitadas (ver master.sh); a música entra depois, sem passar pelo limitador
import resource, subprocess
MAX_MB = 700
def trava():
    mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6      # macOS: bytes (conta também páginas de arquivo mapeado)
    return mb
CH = S(10)                                # pedaço de 10 s
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voice_lim.wav', '-ac', '1', '-f', 'f32le', 'voice.raw'], check=True)
class Raw:
    """áudio float32 em disco, lido e gravado por seek (sem mapear na memória)"""
    def __init__(s, path, ch, n=None):
        s.ch = ch; s.f = open(path, 'r+b' if n is None else 'w+b', buffering=0)
        if n is not None: s.f.truncate(n * 4 * ch)
        s.n = os.path.getsize(path) // (4 * ch)
    def __len__(s): return s.n
    def get(s, a, b):
        a = max(0, a); b = min(s.n, b); s.f.seek(a * 4 * s.ch); x = np.frombuffer(s.f.read((b - a) * 4 * s.ch), np.float32).copy()
        return x.reshape(-1, s.ch) if s.ch > 1 else x
    def put(s, a, x): s.f.seek(a * 4 * s.ch); s.f.write(np.ascontiguousarray(x, np.float32).tobytes())
    def __getitem__(s, k): return s.get(k.start or 0, s.n if k.stop is None else k.stop)
voice = Raw('voice.raw', 1)
load = lambda f: sf.read(f, dtype='float32')[0]
intro = load('intro44.wav')
S_ = lambda t: int(round(t * 44100))

# ---- tempos na linha do tempo do Riverside (segundos) ----
START, END = 1.6, 3784.0              # começa no "Quer que bate palma?" do Bruno (decisão dele no mapa); termina no "Sobe o som, Rômulo!"
CUTS = [(2766.95, 2786.7),            # 46:07 "eu tô gritando?" e a explicação do headset
        (13.7, 52.75),                # 0:14 qual áudio vai pro Rômulo; volta no "então eu não preciso nem preocupar" (prévias do corte 1: sem isso o "não vai fazer diferença" ficava sem contexto)
        (2612.4, 2620.45)]            # 43:32 silêncio + "foi mal, eu tô falando no mudo"; emenda em "já é uma parada de porco"
FINOS = [(95.83, 96.91, 'éee fel (marcado na mão)'),         # decisoes-finos.json, 16/12
         (244.32, 246.89, 'é isso fel (marcado na mão)'),
         (445.15, 446.59, 'é isso fel (marcado na mão)'),
         (1169.37, 1171.49, 'éee bru (marcado na mão)'),
         (1549.07, 1549.72, 'é isso bru (marcado na mão)'),
         (1791.61, 1792.09, 'éee fel (marcado na mão)')]     # ficam: 471, 477, 702, 1049 e 1148
GAPS_FILE = 'gaps_m.npy'              # pausas medidas nas faixas finais (depois dos mudos)
GAP_MIN, GAP_LEFT = 0.9, 0.25         # pausa acima de 0,9 s fica com 0,5 s
KEEP = [(2611.9, 2612.6), (3745.8, 3747.0)]   # silêncio que não encurta: o do mudo (já sai no corte acima) e o do grilo
INTRO_SPLIT = 464.35                  # fim do grito, em sincronia nas duas faixas
INTRO_LEAD = 0.8                      # a vinheta entra este tanto antes do fim do grito, por cima do finzinho (81: 0.8)
INTRO_SOLO = 5.0                      # segundos de vinheta sozinha antes da fala voltar
ALERTS = [(842.2, 2.4),               # "full remoto" (Bruno), na pausa antes do "né"
          (1841.35, 2.4)]             # "roommate" (Bruno), na pausa depois da palavra
ALERT_GAIN = 0.4                      # nível aprovado no 84 (-8 dB)
SFX = [(3752.6, 'sfx_whatsapp.wav', 0.0, -4.0),   # notificação antes do "ah, ele me mandou mensagem" (prévias do corte 1; som do próprio WhatsApp)
       (3746.2, 'sfx_grilo.wav', 0.0, -12.0)]   # grilo no silêncio depois do "Ficou bom, Felipe?" (Cricket Swarm 02)
DUCK = [(3745.9, 3750.5)]             # a trilha some neste trecho (silêncio do grilo) e volta na fala
BEEPS = []                            # (a, b): censura; a voz some de a até b e o bipe (sfx_beep.wav) toca só nesse tempo
TCHAU_AT = 3783.5                     # fim do "Sobe o som, Rômulo!": a trilha sobe daqui
FIRST_BED = 'm_cozy.wav'              # cobre do fim da vinheta até o primeiro bloco de BEDS
# blocos de música de fundo: (início no Riverside, arquivo); o último bloco vai até o fim do episódio
BEDS = [(792.0, 'm_diner.wav'),       # 13:12 a empresa, o hotel, o Uber
        (1149.4, 'm_funkybar.wav'),   # 19:09 o esquenta de sexta
        (1703.0, 'm_cozy.wav'),       # 28:23 o after recusado, a energia, o colega de quarto
        (1891.0, 'm_diner.wav'),      # 31:31 a festa de sábado, a comida
        (2686.0, 'm_funkybar.wav'),   # 44:46 karaokê, tequila, caipirinha
        (3204.0, 'm_cozy.wav')]       # 53:24 ucranianas, línguas, volta pra casa, gancho e fim
BED_BELOW_SPEECH_DB = 27.7                # 84: com 29 todas mediram 28,7–29,3 dB abaixo da fala; meta 27–28
BED_TRIM = {}                         # ajuste fino por faixa em dB, depois de medir a camada de música (ex.: {'m_x.wav': -1.5})
STING_DB_ABOVE_SPEECH = 10.0          # vinheta marcante
END_FULL = 0.45                       # nível da trilha final depois do tchau (relativo à intro)
END_TAIL = 20.0                       # segundos de música cheia depois do tchau
END_FADE = 5.0
END_SONG = None                       # ('m_x.wav', t no Riverside): música pedida no ar pro fim

assert not BEEPS, 'versão leve não trata BEEPS: usar edit_memoria_cheia.py'

gaps = np.load(GAPS_FILE)
CUTS = [(a, b) for a, b in CUTS] + [(a, b) for a, b, _ in FINOS]
_ev = [t for t, _ in ALERTS] + [t for t, *_ in SFX]
for st, d in gaps:
    if d > GAP_MIN and START < st < END and not any(a <= st <= b for a, b in CUTS) \
            and not (INTRO_SPLIT - 5 < st < INTRO_SPLIT + 3) and not any(a <= st <= b for a, b in KEEP) \
            and not any(st - 1.0 <= t <= st + d + 1.0 for t in _ev):
        CUTS.append((st + GAP_LEFT, st + d - GAP_LEFT))
CUTS.sort()

segs = []; cur = START
for a, b in CUTS:
    if b <= cur: continue
    segs.append((cur, max(cur, a))); cur = b
segs.append((cur, END))
segs = [(a, b) for a, b in segs if b - a > 0.05]

F = S(0.015)
def piece(a, b, fade_out=None):
    x = voice[S(a):S(b)].copy()
    r = np.linspace(0, 1, F, dtype=np.float32); x[:F] *= r
    fo = S(fade_out) if fade_out else F
    x[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)
    return x

# som ambiente pras pausas inseridas (silêncio digital denuncia o corte): a maior pausa real do episódio
_g = max(((st, d) for st, d in gaps if START < st and st + d < END), key=lambda z: z[1])
ROOM = voice[S(_g[0] + 0.2):S(_g[0] + _g[1] - 0.2)].copy()

vraw = open('v.raw', 'wb'); pos = 0; mapping = []   # (src_a, src_b, out_a)
def emit(a, b, fade_out=None):
    global pos
    mapping.append((a, b, pos)); i0, i1 = S(a), S(b); n = i1 - i0
    for c in range(0, n, CH):
        x = voice.get(i0 + c, min(i1, i0 + c + CH)); k = np.arange(c, c + len(x), dtype=np.float32)
        if c < F: x *= np.minimum(1, k / F)
        if c + len(x) > n - F: x *= np.clip((n - 1 - k) / F, 0, 1)
        vraw.write(x.tobytes())
    pos += n
def gap(sec):
    global pos
    n = S(sec); x = np.resize(ROOM, n).astype(np.float32)
    r = min(S(0.05), n // 2); x[:r] *= np.linspace(0, 1, r, dtype=np.float32); x[-r:] *= np.linspace(1, 0, r, dtype=np.float32)
    vraw.write(x.tobytes()); pos += n

# eventos que abrem (ou não) pausa na fala: (t, tipo, pausa, extra)
events = [(INTRO_SPLIT, 'intro_solo', INTRO_SOLO, None)] + \
         [(t, 'alert', g, None) for t, g in ALERTS] + \
         [(t, 'sfx', g, (f, db)) for t, f, g, db in SFX]
events.sort()
marks = {'alert': [], 'sfx': []}
for a, b in segs:
    for t, kind, g, extra in events:
        if a <= t < b:
            emit(a, t, None)   # prévias do corte 1: a palavra termina inteira antes do alerta (os 60 ms por baixo comiam o fim)
            if kind == 'intro_solo': marks[kind] = pos
            else: marks[kind].append((pos, extra))
            if g: gap(g)
            a = t
    emit(a, b)
vraw.close()

def O(t):
    for a, b, oa in mapping:
        if a <= t <= b: return oa + S(t) - S(a)
        if t < a: return oa                  # caiu num trecho cortado: vale o começo do próximo pedaço
    raise ValueError(t)

speech_end = pos
L = speech_end + S(END_TAIL + END_FADE + 5)
v = Raw('v.raw', 1); mix = Raw('mix.raw', 2, L)
for c in range(0, speech_end, CH):
    x = v.get(c, c + CH); mix.put(c, np.stack([x, x], axis=1))

def rms(x): return float(np.sqrt(np.mean(x ** 2)) + 1e-9)
def loud_de(ler, n):
    """potência média das janelas de 400 ms acima de -50 dBFS (aproxima o LUFS com gate), em pedaços"""
    w = S(0.4); tot = 0.0; q = 0; passo = w * 25
    for c in range(0, n // w * w, passo):
        x = ler(c, min(n // w * w, c + passo)); x = x.mean(axis=1) if x.ndim > 1 else x
        fr = np.mean(x.reshape(-1, w) ** 2, axis=1); fr = fr[fr > 10 ** (-50 / 10)]; tot += float(fr.sum()); q += len(fr)
    return float(np.sqrt(tot / max(1, q)))
def loud(x): return loud_de(lambda a, b: x[a:b], len(x))
speech_rms = loud_de(lambda a, b: voice.get(S(START) + a, S(START) + b), S(END) - S(START))
bed_rms = speech_rms * 10 ** (-BED_BELOW_SPEECH_DB / 20)
def bed_gain(track):
    return bed_rms / loud(track)
print(f"fala {20*np.log10(speech_rms):.1f} dB, fundo {20*np.log10(bed_rms):.1f} dB")

def env(points, length): return (points, length)
def add_fn(ler, n, at, envelope):
    """soma ler(a, b) * envelope na mix, 10 s por vez"""
    pts, length = envelope; n = min(n, length, L - at)
    tt = np.array([p[0] for p in pts]) * SR; gg = np.array([p[1] for p in pts])
    for c in range(0, n, CH):
        d = min(n, c + CH); g = np.interp(np.arange(c, d), tt, gg).astype(np.float32)
        if g.any(): m = mix.get(at + c, at + d); m += ler(c, d) * g[:, None]; mix.put(at + c, m)
def add(track, at, envelope): add_fn(lambda a, b: track[a:b], len(track), at, envelope)
def looped(track, xf=S(3)):
    """devolve ler(a, b) da faixa repetida com crossfade de 3 s"""
    N = len(track); passo = N - xf
    def ler(a, b):
        r = np.zeros((b - a, 2), np.float32)
        for k in range(max(0, (a - N) // passo), b // passo + 1):
            p = k * passo; i, j = max(a, p), min(b, p + N)
            if i >= j: continue
            q = np.arange(i - p, j - p, dtype=np.float32); g = np.clip((N - 1 - q) / xf, 0, 1)
            if k > 0: g = g * np.clip(q / xf, 0, 1)
            r[i - a:j - a] += track[i - p:j - p] * g[:, None]
        return r
    return ler

def mmss(n): return f"{n/SR//60:.0f}m{n/SR%60:04.1f}s"

XF = 4.0   # crossfade entre blocos de fundo
# ---- vinheta: entra cheia no fim do grito, solo, desce pra fundo e some em ~12s de conversa ----
solo = marks['intro_solo']; i0 = solo - S(INTRO_LEAD)
t_full = 0.005                           # só o suficiente pra não estalar
t_solo_end = (solo + S(INTRO_SOLO) - i0) / SR
g_bed_intro = bed_gain(intro)
STING_GAIN = speech_rms * 10 ** (STING_DB_ABOVE_SPEECH / 20) / loud(intro[:S(10)])
intro_len = len(intro) / SR
intro_end = t_solo_end + 12.0
pts = [(0, 0.0), (t_full, STING_GAIN), (t_solo_end - 0.3, STING_GAIN),
       (t_solo_end + 1.5, STING_GAIN * 0.5), (t_solo_end + 5.0, STING_GAIN * 0.2),
       (t_solo_end + 9.0, g_bed_intro), (intro_end, 0.0), (intro_len, 0.0)]
add(intro, i0, env(pts, S(intro_len)))
intro_out_end = i0 + S(min(intro_end, intro_len))
print(f"vinheta {mmss(i0)}, fundo da intro até {mmss(intro_out_end)}")

# fundo nunca para: FIRST_BED cobre o buraco entre a intro e o primeiro bloco
bed_starts = [(O(t), f) for t, f in BEDS]
if not bed_starts or intro_out_end < bed_starts[0][0]:
    bed_starts.insert(0, (intro_out_end - S(6.0), FIRST_BED))

# ---- blocos; o último segue até o fim e sobe depois do tchau (sem trocar de música) ----
o_end = O(TCHAU_AT)
for k, (b0, f) in enumerate(bed_starts):
    tr = load(f)
    if k + 1 < len(bed_starts):
        b1 = bed_starts[k + 1][0] + S(XF); length = b1 - b0
        g = (bed_rms / loud_de(looped(tr), length)) * 10 ** (BED_TRIM.get(f, 0) / 20)    # ganho medido no trecho que toca (faixa curta e irregular erra pela média)
        e = env([(0, 0), (XF, g), (length / SR - XF, g), (length / SR, 0)], length)
    elif END_SONG:
        b1 = O(END_SONG[1]) + S(XF); length = b1 - b0
        g = (bed_rms / loud_de(looped(tr), length))
        e = env([(0, 0), (XF, g), (length / SR - XF, g), (length / SR, 0)], length)
    else:
        g = bed_gain(tr); g_full = END_FULL * rms(intro[:S(8)]) / rms(tr[:S(8)])
        rise0 = (max(o_end, b0 + S(XF)) - b0) / SR      # sobe a partir do tchau, por cima do fim da fala
        rise1 = max(rise0, (speech_end - b0) / SR) + 1.5
        length = S(rise1 + END_TAIL + END_FADE); b1 = b0 + length
        e = env([(0, 0), (XF, g), (rise0, g), (rise1, g_full),
                 (rise1 + END_TAIL, g_full), (length / SR, 0)], length)
    add_fn(looped(tr), length, b0, e)
    print(f"fundo {f:16s} {mmss(b0)} → {mmss(b1)}")

if END_SONG:
    song = load(END_SONG[0]); s0 = O(END_SONG[1]); g = bed_gain(song)
    g_full = END_FULL * rms(intro[:S(8)]) / rms(song[S(10):S(18)])
    rise0 = max(0.0, (o_end - s0) / SR); rise1 = max(rise0, (speech_end - s0) / SR) + 1.5
    length = min(len(song), S(rise1 + END_TAIL + END_FADE))
    add(song, s0, env([(0, 0), (XF, g), (rise0, g), (rise1, g_full), (length / SR - END_FADE, g_full), (length / SR, 0)], length))
    print(f"fim com {END_SONG[0]} {mmss(s0)}, sobe em {mmss(s0 + S(rise1))}")

# ---- trilha some nos trechos de DUCK (silêncio de piada), com rampa de 0,4 s ----
for a, b in DUCK:
    p0, p1 = O(a), O(b); r = S(0.4); i, j = p0 - r, p1 + r
    g = np.interp(np.arange(i, j), [i, p0, p1, j], [1, 0, 0, 1]).astype(np.float32)[:, None]
    x = v.get(i, j)[:, None]; m = mix.get(i, j); mix.put(i, x + (m - x) * g)

# ---- America alert: ~1,5 s cheio e fade até ~4 s, por cima da fala ----
if marks['alert']:
    alert = load('alert44.wav')
    alert = alert[int(np.argmax(np.abs(alert).max(axis=1) > 10 ** (-40 / 20))):]   # pula o silêncio do começo do arquivo
    # cheio até o 1º pico da frase (~2 s), depois cai; a fala volta no fim da pausa (ALERTS, 2.4 s), já com ele baixando
    for p, _ in marks['alert']:
        add(alert * ALERT_GAIN, p, env([(0, 1.0), (2.0, 1.0), (2.4, 0.45), (3.0, 0.15), (3.8, 0.0), (4.0, 0)], S(4.0)))
        print(f"alerta {mmss(p)}")

# ---- pedidos ao Rômulo: efeito no ponto, nível relativo à fala ----
for p, (f, db) in marks['sfx']:
    fx = load(f); g = speech_rms * 10 ** (db / 20) / loud(fx)
    n = len(fx); add(fx, p, env([(0, g), (n / SR - 0.05, g), (n / SR, 0)], n))
    print(f"efeito {f} {mmss(p)}")

last = L
for c in range(L // CH * CH, -1, -CH):
    z = np.nonzero(np.abs(mix.get(c, c + CH)).max(axis=1) > 1e-4)[0] if c < L else []
    if len(z): last = min(L, c + int(z[-1]) + S(0.3)); break
with sf.SoundFile(f'ep{EP}_premaster.wav', 'w', SR, 2, subtype='FLOAT') as w:
    for c in range(0, last, CH): w.write(mix.get(c, min(last, c + CH)))

# mapa pras prévias e pra converter minuto do corte → Riverside
json.dump({'mapping': [(a, b, oa / SR) for a, b, oa in mapping],
           'vinheta': i0 / SR, 'alertas': [p / SR for p, _ in marks['alert']],
           'efeitos': [[p / SR, f] for p, (f, _) in marks['sfx']],
           'bipes': [O(a) / SR for a, b in BEEPS], 'tchau': o_end / SR, 'fim': last / SR,
           'finos': [[O(a) / SR, txt] for a, b, txt in FINOS if any(x <= a <= y for x, y, _ in mapping)]},
          open('mapa.json', 'w'), indent=1, ensure_ascii=False)
print(f"saída {mmss(o_end)}, duração {mmss(last)}")

print(f'pico de memória {trava():.0f} MB')
