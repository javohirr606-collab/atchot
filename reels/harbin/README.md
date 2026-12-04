# Harbin: 3 talabamiz qishki dasturga tanlovdan o‘tdi (reels)

`AIFU_Harbin_3_talaba_reels.mp4` — 1080×1920, 0:37, 30 kadr/s, −14 LUFS. `cover.jpg` — muqova. Diktor yo‘q: musiqa, effektlar va matn.
Kadrlar 16:9: ekran o‘rtasida tiniq, orqa fonda xiralashtirilgan nusxasi (yangilik kliplaridagi subtitrlar kadrdan tashqarida qoladi, kattalashtirish yo‘q).

Tuzilishi: «3 talabamiz Xitoyga ketmoqda · Harbin» (xabar birinchi soniyada) → Harbin: muz shahri, −30 °C, muz va qor haykallari festivali →
Harbin Engineering University (AIFU hamkor universiteti, ikkala logotip) → qishki ta’lim dasturi: bir oy, dekabr 2026 — yanvar 2027, o‘qish va yotoqxona bepul →
«Dunyoning turli mamlakatlaridan arizalar… tanlovdan o‘tganlar: 3 AIFU talabasi» → uch karta: Gulasal Bobomurodova (Iqtisodiyot),
Bekzat Askarov (Filologiya va tillarni o‘qitish, xitoy tili), David Tsoy (Turizm va mehmondo‘stlik) → «Oq yo‘l!» → AIFU + HEU, 78 555 21 21.

## Manbalar (barchasi internetdan)
- Harbin kadrlari — Wikimedia Commons, China News Service videolari, CC BY 3.0/4.0:
  «哈尔滨：超级冰滑梯已建成9条滑道» (slide), «“冰封玫瑰”限定回归» (rose, icewall), «哈尔滨冰雪大世界推出"玉兔望月"冰雕» (rabbit),
  «哈尔滨冰雪季启幕 亚布力滑雪场开板» (ski, skier), «黑龙江哈尔滨：音乐公园大雪人建设基本完工» (snowman, square).
  Kliplardagi xitoycha subtitrlar va logotip kadrni kesish orqali olib tashlangan (`hf`, `cx`, `cy` parametrlari).
- Samolyot, qor, fonar — Mixkit (bepul litsenziya): plane, snowfall, lamp.
- Universitet rasmlari — Harbin Engineering University rasmiy sayti bannerlari (`heu_winter.jpg`, `heu_main.jpg`).
- Musiqa: perkussiya (hook–tanlov), Evergreen (talabalar kartalaridan). Effektlar sintez qilingan.
- Talabalar fotosi yo‘q: kartalar ism va yo‘nalish bilan. Foto berilsa, kartaga qo‘shiladi.

## Qayta yig‘ish
```bash
node tools/frames.mjs        # src/frames/ (kadrlar)
python3 tools/mix.py         # build/mix.wav
node tools/render.mjs        # build/AIFU_Harbin_3_talaba_reels.mp4
```
Montaj ro‘yxati: `src/shots.js`; sahifa: `src/index.html`.
