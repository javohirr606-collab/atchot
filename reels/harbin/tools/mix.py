"""Soundtrack: percussion bed for the hook and montage, Evergreen from the students' reveal, synthesized SFX. No narration.
Usage: python3 tools/mix.py   (needs node, ffmpeg and numpy; writes build/mix.wav). Section times come from src/shots.js.
"""
import json, os, subprocess, tempfile
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(ROOT, 'src', 'assets', 'audio')
OUT = os.path.join(ROOT, 'build')
os.makedirs(OUT, exist_ok=True)
E = json.loads(subprocess.run(['node', '-e', "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.EDIT))",
                               os.path.join(ROOT, 'src', 'shots.js')], check=True, capture_output=True, text=True).stdout)
T = E['T']; DROP = E['DROP']; BEAT = E['BEAT']; DUR = E['DUR']; END = T['END']; VO_AT = E['VO_AT']
SR = 48000; N = int(DUR * SR); t_axis = np.arange(N) / SR
rng = np.random.default_rng(5)


def load(path, af=None):
    with tempfile.TemporaryDirectory() as d:
        raw = os.path.join(d, 'x.f32')
        cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', path] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', raw]
        subprocess.run(cmd, check=True)
        return np.fromfile(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


db = lambda x: 10 ** (x / 20)


def place(bus, sig, at, gain=1.0):
    i = int(round(at * SR))
    if i < 0:
        sig = sig[-i:]; i = 0
    n = min(len(sig), N - i)
    if n > 0:
        bus[i:i + n] += sig[:n] * gain


def envelope(points):
    pts = sorted(points, key=lambda p: p[0])
    return db(np.interp(t_axis, [p[0] for p in pts], [p[1] for p in pts]))[:, None]



# ── narration (ElevenLabs, −20 LUFS): clean, present, placed at VO_AT ──
vo_chain = ('highpass=f=85,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=3,'
            'equalizer=f=9000:t=h:w=0.7:g=2,acompressor=threshold=-24dB:ratio=3:attack=6:release=90:makeup=4,'
            'loudnorm=I=-15:TP=-2:LRA=7')
vo = load(os.path.join(A, 'vo.mp3'), vo_chain)
voice = np.zeros((N, 2)); place(voice, vo, VO_AT)
# speech spans in file time (silencedetect −38 dB), shifted by VO_AT
SPEECH = [(0.05, 2.16), (2.35, 3.53), (3.94, 7.20), (7.53, 11.55), (11.86, 16.10), (16.37, 20.90), (21.11, 24.84), (25.07, 28.42),
          (28.62, 30.89), (31.11, 33.56), (33.75, 37.24), (37.44, 39.89), (40.15, 43.55), (43.80, 45.98), (46.20, 48.69)]
SPEECH = [(a + VO_AT, b + VO_AT) for a, b in SPEECH]


def duck(pts, t_from, t_to, under, gap):
    """Breakpoints between t_from and t_to: `under` dB inside speech, `gap` dB elsewhere."""
    out = [(t_from, gap)]
    for s0, s1 in SPEECH:
        if s1 < t_from or s0 > t_to:
            continue
        out += [(max(t_from, s0 - .12), gap), (max(t_from, s0), under), (min(t_to, s1), under), (min(t_to, s1 + .25), gap)]
    out.append((t_to, gap))
    return pts + out

# ── bed 1: percussion; its first big hit (3.76 s in the file) lands on DROP ──
EG = T['ST1']                       # Evergreen band entry (16.10 s in the file) lands on the first student card
perc = load(os.path.join(A, 'music_percussion.mp3'))
bus_p = np.zeros((N, 2)); place(bus_p, perc, DROP - 3.76)
pts = duck([], 0.0, EG - .2, -15, -7)
pts = [(t, g - 4 if t < DROP else g) for t, g in pts if t < EG - .2] + [(EG - .2, -15), (EG, -40), (EG + .5, -70), (DUR, -70)]
bus_p *= envelope(pts)
bus_p[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))[:, None]

# ── bed 2: Evergreen ──
eg = load(os.path.join(A, 'music_evergreen.mp3'))
bus_e = np.zeros((N, 2)); place(bus_e, eg, EG - 16.10)
pts = [(0, -80), (EG - 1.6, -80), (EG - 1.2, -12)]
pts = duck(pts, EG - 1.1, DUR - 1.6, -12, -3)
pts += [(DUR - .05, -45), (DUR, -60)]
bus_e *= envelope(pts)

# ── SFX ──
sfx = np.zeros((N, 2))
noise = lambda n: rng.standard_normal(n)


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc; y[i] = acc
    return y


def sweep_bp(x, f0, f1):
    n = len(x); f = np.geomspace(f0, f1, n); lo = np.empty(n); hi = np.empty(n); a1 = a2 = 0.0
    for i in range(n):
        c1 = np.exp(-2 * np.pi * f[i] * 1.6 / SR); c2 = np.exp(-2 * np.pi * f[i] / 1.6 / SR)
        a1 = (1 - c1) * x[i] + c1 * a1; a2 = (1 - c2) * x[i] + c2 * a2; lo[i] = a1; hi[i] = a2
    return lo - hi


def whoosh(d=.4, f0=350, f1=3200, level=-15):
    n = int(d * SR); y = sweep_bp(noise(n), f0, f1) * np.sin(np.linspace(0, np.pi, n)) ** 1.6
    y /= np.abs(y).max() + 1e-9; y *= db(level); p = np.linspace(-.6, .6, n)
    return np.stack([y * np.sqrt((1 - p) / 2) * 1.41, y * np.sqrt((1 + p) / 2) * 1.41], 1)


def boom(level=-6, f0=110, f1=38, d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt * 9)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.2); m = int(.03 * SR)
    y[:m] += onepole_lp(noise(m), 1800) * np.exp(-np.arange(m) / SR * 140) * 3
    y /= np.abs(y).max(); y *= db(level); return np.stack([y, y], 1)


def pop(level=-14, f=880):
    n = int(.12 * SR); tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * tt * (1 + .6 * np.exp(-tt * 40))) * np.exp(-tt * 38) * db(level); return np.stack([y, y], 1)


def riser(d, level=-17):
    n = int(d * SR); env = np.linspace(0, 1, n) ** 2.4; y = sweep_bp(noise(n), 300, 7000)
    y = y / (np.abs(y).max() + 1e-9) * env * db(level)
    y += np.sin(2 * np.pi * np.cumsum(np.geomspace(180, 720, n)) / SR) * env * db(level - 8); return np.stack([y, y], 1)


def jet(d=2.6, level=-16):
    """Airliner take-off: low rumble rising, with a band-passed hiss."""
    n = int(d * SR); tt = np.arange(n) / SR
    env = np.minimum(1, tt / .6) * (1 - np.maximum(0, (tt - d + .5) / .5)) ** 2
    rumble = onepole_lp(noise(n), 160) * 6
    hiss = sweep_bp(noise(n), 400, 1400) * .9
    y = (rumble + hiss) * env * np.linspace(.6, 1, n); y /= np.abs(y).max() + 1e-9; y *= db(level)
    return np.stack([y * .95, y], 1)


def chime(level=-18):
    n = int(2.6 * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for f, dt in ((784, 0), (1174.66, .09), (1568, .18)):
        k = tt >= dt; u = tt[k] - dt; y[k] += (np.sin(2 * np.pi * f * u) * .8 + np.sin(4 * np.pi * f * u) * .15) * np.exp(-u * 2.2)
    y /= np.abs(y).max(); y *= db(level); return np.stack([y, y * .96], 1)


def sparkle(level=-24, d=.9):
    """Icy glitter: short high sines scattered over d seconds."""
    n = int(d * SR); y = np.zeros(n)
    for k in range(14):
        f = 2400 + rng.random() * 4200; st = int(rng.random() * (n - int(.1 * SR))); m = int(.1 * SR); u = np.arange(m) / SR
        y[st:st + m] += np.sin(2 * np.pi * f * u) * np.exp(-u * 45) * (.4 + rng.random() * .6)
    y /= np.abs(y).max() + 1e-9; y *= db(level); return np.stack([y, y * .9], 1)


W = lambda t, lvl=-16, d=.38: place(sfx, whoosh(d, level=lvl), t - d * .55)

place(sfx, sparkle(-22, 1.5), 0.0)                               # hook over the ice slides
place(sfx, pop(-16, 760), .15); place(sfx, whoosh(.4, 300, 2800, -17), .3); place(sfx, pop(-16, 1200), 1.25)
place(sfx, riser(1.5, -18), DROP - 1.5)
place(sfx, boom(-6), DROP); place(sfx, sparkle(-20, 1.2), DROP + .05)
for k in range(2, 20, 2):                                        # montage cuts on beats
    W(DROP + k * BEAT, -21, .32)
place(sfx, pop(-16, 760), DROP + 1.5)                            # −30° chip
W(DROP + 5.15, -17)
for key, lvl in (('HEU', -8), ('PROG', -11), ('SEL', -9), ('BON', -8)):
    W(T[key], -14, .45); place(sfx, boom(lvl, 100, 42, .9), T[key] + .03)
place(sfx, pop(-16, 760), T['HEU'] + .15); place(sfx, pop(-15, 660), T['HEU'] + .5); place(sfx, pop(-18, 990), T['HEU'] + 1.05)
place(sfx, pop(-16, 760), T['PROG'] + .13)
for d_ in (.6, 4.7):
    W(T['PROG'] + d_, -22, .3)
place(sfx, boom(-9, 140, 50, .7), T['SEL'] + 3.63); place(sfx, sparkle(-22, .8), T['SEL'] + 3.65)   # "3"
place(sfx, pop(-16, 990), T['SEL'] + 4.0)
place(sfx, riser(1.6, -19), EG - 1.6)
for key in ('ST1', 'ST2', 'ST3'):                                # student cards
    t0 = T[key]; W(t0, -15, .4); place(sfx, boom(-12, 120, 48, .6), t0 + .06); place(sfx, pop(-17, 880), t0 + .3)
place(sfx, pop(-17, 990), T['BON'] + 2.65)
W(END, -14, .5); place(sfx, boom(-10, 100, 42, 1.0), END + .25); place(sfx, chime(-19), END + .45); place(sfx, pop(-15, 660), END + .65); place(sfx, pop(-16, 760), END + 1.02)

mix = voice + bus_p + bus_e + sfx
raw = os.path.join(OUT, 'mix_raw.f32'); mix.astype(np.float32).tofile(raw)
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw,
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9:linear=false,alimiter=limit=0.84,volume=-2.5dB',
                '-ar', str(SR), '-c:a', 'pcm_s16le', os.path.join(OUT, 'mix.wav')], check=True)
os.remove(raw); print('wrote build/mix.wav')
