# HEMIS: talaba parolini tiklash (reels qo‘llanma)

`AIFU_HEMIS_parol_reels.mp4` — 1080×1920, 0:40, 30 kadr/s, −14 LUFS. `cover.jpg` — muqova.
Asos: o‘quv bo‘limi yuborgan ekran yozuvi (74 s, telefon). Undagi qadamlar qayta qurilgan; diktor yo‘q, hamma ko‘rsatma ekranda.

## Tuzilishi
| Vaqt | Ekranda |
|---|---|
| 0:00–0:03 | Hook: qulf silkinadi → ochiladi, «Parolni unutdingizmi?», «HEMIS · student.aifu.uz», «5 qadamda tiklaymiz» |
| 0:03–0:09 | **1/5 Saytga kiring** — manzil qatoriga `student.aifu.uz` yoziladi, sahifa ochiladi |
| 0:09–0:13 | **2/5 Parolni bekor qilish** — login sahifasidagi ⋮ menyu → «Parolni bekor qilish» |
| 0:13–0:18 | **3/5 Talaba ID raqami** — ID + rasmdagi tekshiruv kodi → «Davom etish»; pochta va telefonga PIN yuborilgani haqidagi xabarlar |
| 0:18–0:26 | **4/5 PIN kodni kiriting** — 4064 dan SMS tushadi; eslatma: raqam hisobida pul bo‘lishi kerak, PIN pochtaga ham keladi; PIN → «Tekshirish» |
| 0:26–0:30 | **5/5 Yangi parol** — yangi parol va tasdig‘i → «Parolni o‘zgartirish» |
| 0:30–0:33 | **Tayyor!** — katta belgi, konfetti, HEMIS bosh sahifasi, «Parol muvaffaqiyatli yangilandi» |
| 0:33–0:40 | O‘quv bo‘limi — @aifu_admin5, student.aifu.uz, «videoni saqlab qo‘ying» |

- Telefon va HEMIS sahifalari HTML’da qayta chizilgan, **soxta ma’lumot bilan** (ID 312241100458, PIN 482915, ALIYEV A. A., maskalangan pochta/telefon). Asl yozuvdagi talabaning ID, pochta, telefon raqami, ismi va PIN kodi ishlatilmagan.
- Kamera har qadamda kerakli maydonga yaqinlashadi; bosishdan oldin pushti ramka, bosishda to‘lqin; yozish harfma-harf.
- Ovoz: perkussiya trek (birinchi zarbasi qulf ochilgandan keyingi «drop»ga to‘g‘ri keladi) + sintez effektlar: klaviatura, bosish, whoosh, SMS signali, ogohlantirish, muvaffaqiyat akkordi, konfetti uchqunlari.

## Qayta yig‘ish
```bash
node tools/events.mjs        # build/events.json (effektlar vaqti sahifadan)
python3 tools/mix.py         # build/mix.wav (numpy kerak)
node tools/render.mjs        # build/AIFU_HEMIS_parol_reels.mp4
./tools/sheet.sh out.jpg 5 12 20   # tekshirish uchun kadrlar
```
Vaqtlar, bosishlar, kamera va qadam matnlari: `src/index.html` (`T`, `TAPS`, `RINGS`, `CAM`, `STEPS`).
