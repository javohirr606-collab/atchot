"""Soundtrack: narration (ElevenLabs) + percussion bed ducked under it + synthesized UI sound effects.
Usage: node tools/events.mjs && python3 tools/mix.py   (needs ffmpeg and numpy; writes build/mix.wav)
Event times come from the page (window.R.events() → build/events.json).
"""
import json, os, subprocess, tempfile
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(ROOT, 'src', 'assets', 'audio')
OUT = os.path.join(ROOT, 'build')
SR = 48000
META = json.load(open(os.path.join(OUT, 'events.json')))
EV = META['events']; DUR = META['DUR']; DROP = META['DROP']; VO_AT = META['VO_AT']
N = int(DUR * SR); t_axis = np.arange(N) / SR
rng = np.random.default_rng(3)


def load(path, af=None):
    with tempfile.TemporaryDirectory() as d:
        raw = os.path.join(d, 'x.f32')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', path] + (['-af', af] if af else []) +
                       ['-ac', '2', '-ar', str(SR), '-f', 'f32le', raw], check=True)
        return np.fromfile(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def db(x): return 10 ** (x / 20)


def place(bus, sig, at, gain=1.0):
    i = int(round(at * SR))
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), N - i)
    if n > 0: bus[i:i + n] += sig[:n] * gain


def envelope(points):
    pts = sorted(points, key=lambda p: p[0])
    return db(np.interp(t_axis, [p[0] for p in pts], [p[1] for p in pts]))[:, None]


# ── narration ──
vo_chain = ('highpass=f=85,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=3,'
            'equalizer=f=9000:t=h:w=0.7:g=2,acompressor=threshold=-24dB:ratio=3:attack=6:release=90:makeup=4,'
            'loudnorm=I=-15:TP=-2:LRA=7')
voice = np.zeros((N, 2)); place(voice, load(os.path.join(A, 'vo.mp3'), vo_chain), VO_AT)
# speech spans in the file (silencedetect −38 dB), shifted by VO_AT
SPEECH = [(0.0, 1.20), (1.50, 4.62), (5.0, 5.61), (5.79, 9.12), (9.60, 15.85), (16.42, 20.80), (21.0, 22.43), (22.95, 26.30),
          (26.65, 33.86), (34.07, 36.10), (36.57, 41.71), (42.17, 51.05), (51.27, 52.61)]
SPEECH = [(a + VO_AT, b + VO_AT) for a, b in SPEECH]

# ── music: the percussion's first big hit (3.76 s in the file) lands on DROP; ducked under the voice ──
music = load(os.path.join(A, 'music_percussion.mp3'))
bus = np.zeros((N, 2)); place(bus, music, DROP - 3.76)
UNDER, GAP = -18, -10
pts = [(0, UNDER - 2)]
for a, b in SPEECH:
    pts += [(a - .12, GAP), (a, UNDER), (b, UNDER), (b + .3, GAP)]
pts = [(t, g - 2 if t < DROP else g) for t, g in pts]
pts += [(DROP, -9), (DROP + .6, UNDER), (SPEECH[-1][1] + .4, -6), (DUR - 1.4, -6), (DUR - .05, -45), (DUR, -60)]
pts = sorted(pts, key=lambda p: p[0])
bus *= envelope(pts)
bus[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))[:, None]


# ── SFX ──
def noise(n): return rng.standard_normal(n)


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc = (1 - a) * x[i] + a * acc; y[i] = acc
    return y


def st(y, pan=0.0): return np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1)


def click(level=-14):
    n = int(.03 * SR); tt = np.arange(n) / SR
    x = noise(n); x = x - lp(x, 1800)
    y = x * np.exp(-tt * 260) + .5 * np.sin(2 * np.pi * 1300 * tt) * np.exp(-tt * 180)
    return st(y / np.abs(y).max() * db(level))


def key(level=-22):
    n = int(.025 * SR); tt = np.arange(n) / SR
    x = noise(n); x = x - lp(x, 1200 + rng.uniform(-300, 300))
    y = x * np.exp(-tt * 300)
    return st(y / np.abs(y).max() * db(level + rng.uniform(-2, 1)), rng.uniform(-.15, .15))


def tone(freqs, dur=.18, level=-18, decay=14, gap=.07):
    n = int((dur + gap * len(freqs)) * SR); y = np.zeros(n); tt = np.arange(n) / SR
    for i, f in enumerate(freqs):
        k = tt >= i * gap; u = tt[k] - i * gap
        y[k] += (np.sin(2 * np.pi * f * u) + .25 * np.sin(4 * np.pi * f * u)) * np.exp(-u * decay) * np.minimum(1, u / .004)
    return st(y / np.abs(y).max() * db(level))


def sweep(d, f0, f1, x):
    n = len(x); f = np.geomspace(f0, f1, n); y = np.empty(n); a1 = a2 = 0.0
    for i in range(n):
        c1 = np.exp(-2 * np.pi * f[i] * 1.6 / SR); c2 = np.exp(-2 * np.pi * f[i] / 1.6 / SR)
        a1 = (1 - c1) * x[i] + c1 * a1; a2 = (1 - c2) * x[i] + c2 * a2; y[i] = a1 - a2
    return y


def whoosh(d=.4, f0=400, f1=3500, level=-17):
    n = int(d * SR); y = sweep(d, f0, f1, noise(n)) * np.sin(np.linspace(0, np.pi, n)) ** 1.6
    return st(y / np.abs(y).max() * db(level))


def riser(d=1.6, level=-17):
    n = int(d * SR); env = np.linspace(0, 1, n) ** 2.4
    y = sweep(d, 300, 7000, noise(n)); y = y / (np.abs(y).max() + 1e-9) * env * db(level)
    y += np.sin(2 * np.pi * np.cumsum(np.geomspace(180, 720, n)) / SR) * env * db(level - 8)
    return st(y)


def hit(level=-9, f1=42, f0=112, d=.9):
    n = int(d * SR); tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt * 9); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.5)
    m = int(.03 * SR); y[:m] += lp(noise(m), 1800) * np.exp(-np.arange(m) / SR * 140) * 3
    return st(y / np.abs(y).max() * db(level))


def ding(level=-15):
    """Phone notification: two bell partials, second note a fifth up."""
    n = int(1.1 * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for f, dt in ((1318.5, 0), (1975.5, .12)):
        k = tt >= dt; u = tt[k] - dt
        y[k] += (np.sin(2 * np.pi * f * u) + .35 * np.sin(2 * np.pi * f * 2.76 * u) * np.exp(-u * 9)) * np.exp(-u * 5) * np.minimum(1, u / .003)
    return st(y / np.abs(y).max() * db(level))


def unlock(level=-12):
    c = click(level + 2)[:, 0]; n = int(.45 * SR); tt = np.arange(n) / SR
    y = np.zeros(n); y[:len(c)] += c
    y += np.sin(2 * np.pi * np.cumsum(np.geomspace(500, 1400, n)) / SR) * np.exp(-tt * 7) * db(level - 4)
    return st(y)


def sparkle(level=-21, d=1.4):
    n = int(d * SR); y = np.zeros(n)
    for _ in range(22):
        f = 2400 + rng.random() * 4200; s0 = int(rng.random() * (n - int(.12 * SR))); m = int(.12 * SR); u = np.arange(m) / SR
        y[s0:s0 + m] += np.sin(2 * np.pi * f * u) * np.exp(-u * 40) * (.4 + rng.random() * .6)
    y /= np.abs(y).max() + 1e-9
    return np.stack([y * db(level), np.roll(y, 300) * db(level)], 1)


GEN = {
    'click': lambda: click(-12), 'key': lambda: key(-21), 'enter': lambda: click(-11),
    'whoosh': lambda: whoosh(.38, level=-21), 'swish': lambda: whoosh(.6, 300, 3000, -15),
    'pop': lambda: tone([880], .12, -18, 30), 'tick': lambda: tone([1760], .06, -23, 60),
    'success': lambda: tone([1046.5, 1318.5, 1568], .6, -14, 6, .09), 'alert': lambda: tone([659.3, 523.3], .35, -15, 9, .14),
    'hit': lambda: hit(-8), 'hit2': lambda: hit(-13, 50, 130, .7), 'ding': lambda: ding(-13), 'unlock': lambda: unlock(-12),
    'rattle': lambda: click(-24), 'riser': lambda: riser(1.6, -18), 'sparkle': lambda: sparkle(-20),
}
OFFS = {'whoosh': -.2, 'swish': -.3}
sfx = np.zeros((N, 2))
for e in EV:
    place(sfx, GEN[e['type']](), e['t'] + OFFS.get(e['type'], 0))

mix = voice + bus + sfx
raw = os.path.join(OUT, 'mix_raw.f32'); mix.astype(np.float32).tofile(raw)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw,
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:linear=false,alimiter=limit=0.84,volume=-1.5dB', '-ar', str(SR), '-c:a', 'pcm_s16le',
                os.path.join(OUT, 'mix.wav')], check=True)
os.remove(raw)
print('wrote build/mix.wav')
