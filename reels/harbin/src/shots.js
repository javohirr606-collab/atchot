// Edit list shared by index.html, tools/frames.mjs and tools/mix.py. Times in seconds on the timeline.
// Full-screen 9:16: each shot is the full source height, centred at cx. clip = file in assets/clips (.mp4) or
// assets/img (still); vs = source in-point; z0→z1 = slow push; dark = overlay. From DROP the cuts sit on the beat (0.4644 s).
(() => {
  const DROP = 2.65, BEAT = 0.4644, B = k => +(DROP + k * BEAT).toFixed(3);
  // section starts follow the narration (src/assets/audio/vo.mp3 placed at VO_AT = 0.3 s)
  const T = { HEU: 12.1, PROG: 16.6, SEL: 25.3, ST1: 31.4, ST2: 34.0, ST3: 37.7, BON: 40.4, END: 44.0 };
  window.EDIT = {
    DUR: +(T.END + 6.5).toFixed(2), DROP, BEAT, T, VO_AT: 0.3,
    SHOTS: [
      { t0: 0,      t1: DROP,   clip: 'castles_a',    vs: 0.5, cx: .5,  z0: 1.0, z1: 1.08, dark: .25 },  // hook: ice castles at night, aerial
      { t0: DROP,   t1: B(2),   clip: 'sophia_a',     vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // St Sophia in snowfall
      { t0: B(2),   t1: B(4),   clip: 'iceworld_day', vs: 4.5, cx: .5, hf: .84, cy: 0, z0: 1.1, z1: 1.0 }, // ice world by day
      { t0: B(4),   t1: B(6),   clip: 'castles_b',    vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // castles, closer
      { t0: B(6),   t1: B(8),   clip: 'pony',         vs: 2.5, cx: 1,   z0: 1.1, z1: 1.0 },              // snow pony
      { t0: B(8),   t1: B(10),  clip: 'slides_night', vs: 0.7, cx: 1,   z0: 1.1, z1: 1.0 },              // blue ice slides
      { t0: B(10),  t1: B(12),  clip: 'skier',        vs: 0.5, cx: 1,   z0: 1.1, z1: 1.0 },              // skier
      { t0: B(12),  t1: B(14),  clip: 'castles_c',    vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // castle towers
      { t0: B(14),  t1: B(16),  clip: 'square',       vs: 0.5, cx: .5,  z0: 1.1, z1: 1.0 },              // snowman square
      { t0: B(16),  t1: B(18),  clip: 'slides_day',   vs: 2.5, cx: .5,  z0: 1.1, z1: 1.0 },              // ice slides by day
      { t0: B(18),  t1: T.HEU,  clip: 'castles_a',    vs: 3.5, cx: .5,  z0: 1.1, z1: 1.0 },              // castles again
      { t0: T.HEU,  t1: T.PROG, clip: 'heu_snow',     vs: 0.5, cx: .5,  z0: 1.0, z1: 1.08, dark: .3 },   // "HEU" written in snow, aerial
      { t0: T.PROG, t1: 21.3,   clip: 'sophia_b',     vs: 0.3, cx: .5,  z0: 1.0, z1: 1.06, dark: .5 },   // programme
      { t0: 21.3,   t1: T.SEL,  clip: 'snowfall',     vs: 0.5, cx: .5,  z0: 1.0, z1: 1.06, dark: .5 },
      { t0: T.SEL,  t1: T.ST1,  clip: 'square',       vs: 0.8, cx: .5,  z0: 1.0, z1: 1.08, dark: .55 },  // selection
      { t0: T.ST1,  t1: T.ST2,  clip: 'castles_b',    vs: 3.0, cx: .5,  z0: 1.0, z1: 1.05, dark: .4 },   // students
      { t0: T.ST2,  t1: T.ST3,  clip: 'slides_day',   vs: 0.3, cx: .5,  z0: 1.0, z1: 1.05, dark: .4 },
      { t0: T.ST3,  t1: T.BON,  clip: 'skiers2',      vs: 0.3, cx: .5,  z0: 1.0, z1: 1.05, dark: .4 },
      { t0: T.BON,  t1: T.END,  clip: 'plane',        vs: 7.0, cx: .6,  z0: 1.0, z1: 1.08, dark: .3 },   // bon voyage
    ],
  };
})();
