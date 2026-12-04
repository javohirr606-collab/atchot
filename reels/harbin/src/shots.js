// Edit list shared by index.html, tools/frames.mjs and tools/mix.py. Times in seconds on the timeline.
// clip = file in assets/clips (.mp4) or assets/img (still); vs = source in-point; cx/cy = 9:16 crop centre (0..1);
// z0→z1 = slow push; dark = overlay strength. From DROP the cuts sit on the percussion beat (0.4644 s).
(() => {
  const DROP = 2.6, BEAT = 0.4644, B = k => +(DROP + k * BEAT).toFixed(3);
  const T = { HEU: B(16), PROG: B(26), SEL: B(36), ST1: B(42), ST2: B(49), ST3: B(56), FREE: B(63), BON: B(72), END: B(78) };
  window.EDIT = {
    DUR: +(T.END + 5.2).toFixed(2), DROP, BEAT, T,
    SHOTS: [
      { t0: 0,      t1: DROP,   clip: 'plane',    vs: 1.0,  cx: .6, z0: 1.0,  z1: 1.1,  dark: .2 },           // hook: take-off at sunset
      { t0: DROP,   t1: B(2),   clip: 'slide',    vs: 6.2,  hf: .62, cy: .32, cx: .55, z0: 1.1, z1: 1.0 },              // blue ice slides at night
      { t0: B(2),   t1: B(4),   clip: 'rabbit',   vs: 0.5,  hf: .62, cy: .32, z0: 1.1, z1: 1.0 },              // lit ice sculpture
      { t0: B(4),   t1: B(6),   clip: 'rose',     vs: 1.0,  hf: .85, cy: .12, cx: 1, z0: 1.1, z1: 1.0 },      // frozen roses
      { t0: B(6),   t1: B(8),   clip: 'snowman',  vs: 1.0,  hf: .62, cy: .32, cx: .6, z0: 1.1, z1: 1.0 },              // giant snowman
      { t0: B(8),   t1: B(10),  clip: 'lamp',     vs: 1.0,  z0: 1.1,  z1: 1.0 },                             // snowing street lamp
      { t0: B(10),  t1: B(12),  clip: 'ski',      vs: 2.0,  hf: .62, cy: .32, z0: 1.1, z1: 1.0 },              // Yabuli skiers
      { t0: B(12),  t1: B(14),  clip: 'ski',      vs: 5.0,  hf: .62, cy: .32, cx: .5, z0: 1.1, z1: 1.0 },      // ice flowers
      { t0: B(14),  t1: T.HEU,  clip: 'slide',    vs: 2.0,  hf: .62, cy: .32, z0: 1.1, z1: 1.0 },              // slides, aerial
      { t0: T.HEU,  t1: B(21),  clip: 'heu_winter.jpg', cx: .55, z0: 1.0, z1: 1.1, dark: .35 },             // university in winter
      { t0: B(21),  t1: T.PROG, clip: 'heu_main.jpg',   cx: .5,  z0: 1.12, z1: 1.0, dark: .35 },
      { t0: T.PROG, t1: B(31),  clip: 'icewall',  vs: 0.5,  hf: .85, cy: .12, cx: 1, z0: 1.0, z1: 1.06, dark: .55 },  // programme
      { t0: B(31),  t1: T.SEL,  clip: 'snowfall', vs: 0.5,  z0: 1.0,  z1: 1.06, dark: .55 },
      { t0: T.SEL,  t1: T.ST1,  clip: 'square',   vs: 0.5,  hf: .62, cy: .32, z0: 1.0, z1: 1.1, dark: .6 },    // selection
      { t0: T.ST1,  t1: T.ST2,  clip: 'snowman',  vs: 5.0,  hf: .62, cy: .32, cx: .6, z0: 1.0, z1: 1.06, dark: .5 },   // students
      { t0: T.ST2,  t1: T.ST3,  clip: 'slide',    vs: 7.0,  hf: .62, cy: .32, cx: .55, z0: 1.0, z1: 1.06, dark: .5 },
      { t0: T.ST3,  t1: T.FREE, clip: 'skier',    vs: 0.5,  hf: .62, cy: .18, z0: 1.0, z1: 1.06, dark: .5 },
      { t0: T.FREE, t1: T.BON,  clip: 'heu_winter.jpg', cx: .4, z0: 1.05, z1: 1.12, dark: .55 },            // covered by the host
      { t0: T.BON,  t1: T.END,  clip: 'plane',    vs: 7.5,  cx: .6, z0: 1.0,  z1: 1.1,  dark: .3 },          // bon voyage
    ],
  };
})();
