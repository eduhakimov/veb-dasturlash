# QA jurnali — Veb-dasturlash

## Umumiy tekshiruv (2026-11-28)
- Statik tekshiruv (`tekshir.py`, barcha darslar): 0 xato.
- Brauzer (headless Chrome, har bir sahifa): JS xatolar 0; barcha w-py/w-trace/w-sql/w-web vidjet testlari yechim bilan o‘tdi; har sahifadagi tugmalar bosib ko‘rildi — xato yo‘q; 404 resurs yo‘q; buzilgan rasm yo‘q; © va profil havolasi bor.
- Emoji: manbada emoji bor, lekin dvigatel ularni qurishda SVG ikonga aylantiradi — qurilgan sahifada emoji qoldig‘i 0 (faqat dvigatel bezagi ✎ ☰ — dvigatel egasiga xabar berildi).
- Mobil (375px): toshish topildi (sarlavha, pager — dvigatelda tuzatildi; vidjet panjaralari, jadvallar, uzun fayl nomlari) → `tema.css` oxiriga «QA: mobil toshishdan himoya» bloki qo‘shildi. Natija: 0 sahifa toshadi.
- Mazmun: alohida agent barcha darslarni reja.py/kurs.py bilan solishtirdi, test kalitlari, faktlar, imlo tekshirildi; topilmalar qo‘lda tasdiqlanib tuzatildi (pastda).

## Tuzatildi
- a15: str_pad natijasi `[G‘ani  ]` (2 bo‘sh joy) → `[G‘ani ]` («‘» 3 bayt, faqat 1 bo‘sh joy qo‘shiladi).
- m13, a19: «in’ektsiya» → «in’yeksiya» (m15 bilan bir xil).
- Mobil: veb-dasturlashda har bir «Mustahkamlash» sarlavhasi 375px da toshardi (sec-head flex) — tema.css bilan tuzatildi.
## Qoldirildi
- m01 w-web demo ichidagi `<a href>` havolalar — talaba kodidagi namuna, oldindan ko‘rish oynasida.
