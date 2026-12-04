# Harbin: 3 talabamiz qishki dasturga tanlovdan o‘tdi (reels)

`AIFU_Harbin_3_talaba_reels.mp4` — 1080×1920, 0:50, 30 kadr/s, −14 LUFS. `cover.jpg` — muqova. Diktor: Adizbek (ElevenLabs), matni `ssenariy.md`;
bo‘limlar diktor jumlalariga moslangan (`src/shots.js` → `T`), musiqa nutq ostida −12…−15 dB.
Kadrlar to‘liq ekran (9:16): manba kliplarining to‘liq balandligi, subtitrsiz lahzalardan (`tools/capdet.py` bilan aniqlangan).

Tuzilishi: «3 talabamiz Xitoyga ketmoqda · Harbin» (xabar birinchi soniyada) → Harbin: muz shahri, −30 °C, muz va qor haykallari festivali →
Harbin Engineering University (AIFU hamkor universiteti, ikkala logotip) → qishki ta’lim dasturi: bir oy, dekabr 2026 — yanvar 2027, o‘qish va yotoqxona bepul →
«Dunyoning turli mamlakatlaridan arizalar… tanlovdan o‘tganlar: 3 AIFU talabasi» → uch karta: Gulasal Bobomurodova (Iqtisodiyot),
Bekzat Askarov (Filologiya va tillarni o‘qitish, xitoy tili), David Tsoy (Turizm va mehmondo‘stlik) → «Oq yo‘l!» → AIFU + HEU, 78 555 21 21.

## Manbalar (barchasi internetdan)
- Harbin kadrlari — Wikimedia Commons:
  «Harbin; Explore China’s Winter Wonderland and Ice Festival» (CC BY 3.0): castles_a/b/c, iceworld_day, sophia_a/b, heu_snow;
  «Ice and Snow World-Sculpture Festival 1» (CC BY-SA 4.0): slides_day;
  China News Service videolari (CC BY 3.0/4.0): «超级冰滑梯» (slides_night), «亚布力滑雪场» (skier, skiers2), «大雪人» (square), «童话小马一家» (pony).
  Subtitrli lahzalar ishlatilmagan; qolgan kichik yozuvlar kadr chetida qoladi (`cx`, `hf`, `cy`).
- Samolyot va qor — Mixkit (bepul litsenziya): plane, snowfall.
- Logotiplar: AIFU (oq, fonsiz), HEU muhri (foydalanuvchi bergan). Universitet rasmlari (`heu_winter.jpg`, `heu_main.jpg`) HEU rasmiy saytidan, hozir ishlatilmaydi.
- Musiqa: perkussiya (hook–tanlov), Evergreen (talabalar kartalaridan). Effektlar sintez qilingan.
- Talabalar fotosi yo‘q: kartalar ism va yo‘nalish bilan. Foto berilsa, kartaga qo‘shiladi.

## Qayta yig‘ish
```bash
node tools/frames.mjs        # src/frames/ (kadrlar)
python3 tools/mix.py         # build/mix.wav
node tools/render.mjs        # build/AIFU_Harbin_3_talaba_reels.mp4
```
Montaj ro‘yxati: `src/shots.js`; sahifa: `src/index.html`.
