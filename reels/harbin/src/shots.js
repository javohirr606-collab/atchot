// Edit list shared by index.html, tools/frames.mjs and tools/mix.py. Times in seconds on the timeline.
// Full-screen 9:16: each shot is the full source height, centred at cx. clip = file in assets/clips (.mp4) or
// assets/img (still); vs = source in-point; z0→z1 = slow push; dark = overlay. From DROP the cuts sit on the beat (0.4644 s).
(() => {
  const DROP = 2.5, BEAT = 0.4644, B = k => +(DROP + k * BEAT).toFixed(3);
  const T = { HEU: B(14), PROG: B(22), SEL: B(32), ST1: B(38), ST2: B(44), ST3: B(50), BON: B(56), END: B(62) };
  window.EDIT = {
    DUR: +(T.END + 5.0).toFixed(2), DROP, BEAT, T,
    SHOTS: [
      { t0: 0,      t1: DROP,   clip: 'slides_night', vs: 0.7, cx: 1,   z0: 1.0, z1: 1.08, dark: .3 },   // hook: blue ice slides at night
      { t0: DROP,   t1: B(2),   clip: 'square',       vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // snowman square, aerial
      { t0: B(2),   t1: B(4),   clip: 'tower',        vs: 0.0, cx: .5,  z0: 1.1, z1: 1.0 },              // ice tower
      { t0: B(4),   t1: B(6),   clip: 'rose',         vs: 0.5, cx: 1,   z0: 1.1, z1: 1.0 },              // yellow rose in ice
      { t0: B(6),   t1: B(8),   clip: 'pony',         vs: 2.5, cx: 1,   z0: 1.1, z1: 1.0 },              // snow pony
      { t0: B(8),   t1: B(10),  clip: 'arch',         vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // ice arch
      { t0: B(10),  t1: B(12),  clip: 'skier',        vs: 0.5, cx: 1,   z0: 1.1, z1: 1.0 },              // skier
      { t0: B(12),  t1: T.HEU,  clip: 'towers',       vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // ice towers, people
      { t0: T.HEU,  t1: T.PROG, clip: 'heu_winter.jpg', cx: .55, cy: .5, z0: 1.0, z1: 1.1, dark: .3 },  // HEU campus in winter
      { t0: T.PROG, t1: B(27),  clip: 'sculpture',    vs: 0.5, cx: .5,  z0: 1.0, z1: 1.06, dark: .5 },   // programme
      { t0: B(27),  t1: T.SEL,  clip: 'snowfall',     vs: 0.5, cx: .5,  z0: 1.0, z1: 1.06, dark: .5 },
      { t0: T.SEL,  t1: T.ST1,  clip: 'square',       vs: 3.5, cx: .5,  z0: 1.0, z1: 1.08, dark: .55 },  // selection
      { t0: T.ST1,  t1: T.ST2,  clip: 'castle',       vs: 0.5, cx: .5,  z0: 1.0, z1: 1.05, dark: .4 },   // students
      { t0: T.ST2,  t1: T.ST3,  clip: 'slides_day',   vs: 0.5, cx: .5,  z0: 1.0, z1: 1.05, dark: .4 },
      { t0: T.ST3,  t1: T.BON,  clip: 'skiers2',      vs: 0.3, cx: .5,  z0: 1.0, z1: 1.05, dark: .4 },
      { t0: T.BON,  t1: T.END,  clip: 'plane',        vs: 7.0, cx: .6,  z0: 1.0, z1: 1.08, dark: .3 },   // bon voyage
    ],
  };
})();
