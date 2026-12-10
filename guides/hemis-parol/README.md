# HEMIS: talaba parolini tiklash (reels qo‘llanma)

`AIFU_HEMIS_parol_reels.mp4` — 1080×1920, 0:54, 30 kadr/s, diktor bilan. `cover.jpg` — muqova.
Asos: o‘quv bo‘limi yuborgan ekran yozuvi (74 s, telefon). Undagi qadamlar qayta qurilgan. Diktor matni: `ssenariy.md`, ovoz: `src/assets/audio/vo.mp3` (ElevenLabs).

## Tuzilishi
| Vaqt | Diktor | Ekranda |
|---|---|---|
| 0:00–0:05 | «Parolni unutdingizmi?…» | Hook: qulf silkinadi → ochiladi, «HEMIS · student.aifu.uz», «5 qadamda tiklaymiz» |
| 0:05–0:10 | «Birinchi…» | **1/5 Saytga kiring** — manzil qatoriga `student.aifu.uz` yoziladi, sahifa ochiladi |
| 0:10–0:17 | «Ikkinchi… uch nuqtani bosing» | **2/5 Parolni bekor qilish** — ⋮ menyu → «Parolni bekor qilish» |
| 0:17–0:24 | «Uchinchi… talaba ID… rasmdagi kod» | **3/5 Talaba ID raqami** — ID + tekshiruv kodi → «Davom etish»; PIN yuborilgani haqidagi xabarlar |
| 0:24–0:37 | «To‘rtinchi… SMS… Eslatma…» | **4/5 PIN kodni kiriting** — 4064 dan SMS; eslatma kartasi: raqam hisobida pul bo‘lishi kerak, PIN pochtaga ham keladi; PIN → «Tekshirish» |
| 0:37–0:42 | «Beshinchi… ikki marta…» | **5/5 Yangi parol** — yangi parol va tasdig‘i → «Parolni o‘zgartirish» |
| 0:42–0:47 | «Tayyor!» | Katta belgi, konfetti, HEMIS bosh sahifasi, «Parol muvaffaqiyatli yangilandi» |
| 0:47–0:54 | «Savol bo‘lsa… videoni saqlab qo‘ying» | O‘quv bo‘limi — @aifu_admin5, student.aifu.uz |

- Telefon va HEMIS sahifalari HTML’da qayta chizilgan, **soxta ma’lumot bilan** (ID 312241100458, PIN 482915, ALIYEV A. A., maskalangan pochta/telefon). Asl yozuvdagi talabaning ID, pochta, telefon raqami, ismi va PIN kodi ishlatilmagan.
- Kamera har qadamda kerakli maydonga yaqinlashadi; bosishdan oldin pushti ramka, bosishda to‘lqin; yozish harfma-harf.
- Har bir harakat diktor so‘ziga to‘g‘ri keladi: `src/index.html` dagi `WARP` animatsiya vaqtini videodagi vaqtga moslaydi (so‘z vaqtlari ASR bilan o‘lchangan).
- Ovoz: diktor + perkussiya trek (birinchi zarbasi qulf ochilgandan keyingi «drop»ga to‘g‘ri keladi; ovoz ostida pasayadi) + sintez effektlar: klaviatura, bosish, whoosh, SMS signali, ogohlantirish, muvaffaqiyat akkordi, konfetti uchqunlari.

## Qayta yig‘ish
```bash
node tools/events.mjs        # build/events.json (effektlar vaqti sahifadan)
python3 tools/mix.py         # build/mix.wav (numpy kerak)
node tools/render.mjs        # build/AIFU_HEMIS_parol_reels.mp4
./tools/sheet.sh out.jpg 5 12 20   # tekshirish uchun kadrlar
```
Vaqtlar, bosishlar, kamera va qadam matnlari: `src/index.html` (`T`, `WARP`, `TAPS`, `RINGS`, `CAM`, `STEPS`). Diktor bo‘laklari va musiqa pasayishi: `tools/mix.py` (`SPEECH`).
