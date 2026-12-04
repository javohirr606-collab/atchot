// Edit list shared by index.html, tools/frames.mjs and tools/mix.py. Times in seconds on the timeline.
// Every shot is a 16:9 picture: the page shows it sharp in the middle band and blurred as the full-frame background.
// clip = file in assets/clips (.mp4) or assets/img (still); vs = source in-point; news = China News clip (the frame is
// taken above its burned-in captions: y 10–72 %, 16:9, centred at cx); cx = horizontal centre (0..1); z0→z1 = slow push.
(() => {
  const DROP = 3.0, BEAT = 0.4644, B = k => +(DROP + k * BEAT).toFixed(3);
  const T = { HEU: B(14), PROG: B(22), SEL: B(32), ST1: B(38), ST2: B(44), ST3: B(50), BON: B(56), END: B(62) };
  window.EDIT = {
    DUR: +(T.END + 5.0).toFixed(2), DROP, BEAT, T,
    SHOTS: [
      { t0: 0,      t1: DROP,   clip: 'slide',   vs: 6.0, news: true, cx: .6,  z0: 1.0, z1: 1.08 },   // hook: blue ice slides at night
      { t0: DROP,   t1: B(2),   clip: 'square',  vs: 1.0, news: true, cx: .5,  z0: 1.1, z1: 1.0 },    // giant snowman square, aerial
      { t0: B(2),   t1: B(4),   clip: 'slide',   vs: 1.5, news: true, cx: .55, z0: 1.1, z1: 1.0 },    // slides, aerial
      { t0: B(4),   t1: B(6),   clip: 'snowman', vs: 0.5, news: true, cx: .5,  z0: 1.1, z1: 1.0 },    // snowman square, wide
      { t0: B(6),   t1: B(8),   clip: 'slide',   vs: 3.5, news: true, cx: .55, z0: 1.1, z1: 1.0 },    // slides, aerial
      { t0: B(8),   t1: B(10),  clip: 'rose',    vs: 0.5, news: true, cx: .5,  z0: 1.1, z1: 1.0 },    // frozen roses
      { t0: B(10),  t1: B(12),  clip: 'ski',     vs: 2.0, news: true, cx: .5,  z0: 1.1, z1: 1.0 },    // Yabuli skiers
      { t0: B(12),  t1: T.HEU,  clip: 'ski',     vs: 5.0, news: true, cx: .5,  z0: 1.1, z1: 1.0 },    // skier close
      { t0: T.HEU,  t1: T.PROG, clip: 'heu_winter.jpg',  cx: .5, z0: 1.0, z1: 1.08 },                 // university in winter
      { t0: T.PROG, t1: B(27),  clip: 'icewall', vs: 0.5, news: true, cx: .5,  z0: 1.0, z1: 1.06 },   // programme
      { t0: B(27),  t1: T.SEL,  clip: 'snowfall', vs: 0.5, z0: 1.0, z1: 1.06 },
      { t0: T.SEL,  t1: T.ST1,  clip: 'square',  vs: 4.0, news: true, cx: .5,  z0: 1.0, z1: 1.08 },   // selection
      { t0: T.ST1,  t1: T.ST2,  clip: 'snowman', vs: 6.0, news: true, cx: .55, z0: 1.0, z1: 1.05 },   // students
      { t0: T.ST2,  t1: T.ST3,  clip: 'slide',   vs: 7.0, news: true, cx: .6,  z0: 1.0, z1: 1.05 },
      { t0: T.ST3,  t1: T.BON,  clip: 'skier',   vs: 0.5, news: true, cx: .5,  z0: 1.0, z1: 1.05 },
      { t0: T.BON,  t1: T.END,  clip: 'plane',   vs: 7.0, cx: .6, z0: 1.0, z1: 1.08 },                // bon voyage
    ],
  };
})();
