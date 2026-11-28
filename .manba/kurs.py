# -*- coding: utf-8 -*-
FAN = {
    "nom": "Veb dasturlashga kirish",
    "kod": "VT2606",
    "yonalish": "60610300 – Kompyuter injiniringi: Multimedia texnologiyalari",
    "shakl": "kunduzgi",
    "kurs": "3-kurs", "semestr": "6-semestr", "kredit": 6,
    "soat": "180 soat: 30 soat ma’ruza, 42 soat tajriba, 108 soat mustaqil ta’lim",
    "manba": r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Veb dasturlashga kirish.pdf",
    "tuzuvchi": "X.U.Mamadaliyev, Andijon davlat universiteti “Kompyuter injiniringi” kafedrasi o‘qituvchisi.",
    "maqsad": "talabalarga Butunjahon o‘quv tarmog‘i (WWW) texnologiyalari, veb-arxitektura, mijoz-server modeli, front-end (HTML, CSS, JavaScript) va back-end (PHP, MySQL) dasturlash asoslari bo‘yicha chuqur bilim hamda zamonaviy veb-ilovalarni yaratish amaliy ko‘nikmalarini berish.",
}
AMALIY_TUR = "laboratoriya"   # fan dasturida «Tajriba mashg‘ulotlar (A)», T1–T21
MARUZA = [
    (2, "Web texnologiyalarga kirish.", [
        "Web tarixi va evolyutsiyasi.",
        "Internet va WWW.",
        "Web arxitekturasi va asosiy protokollar (HTTP, DNS, TCP/IP). [1,2,3]",
    ]),
    (2, "Web arxitekturasi va mijoz-server modeli.", [
        "Mijoz-server arxitekturasi.",
        "Veb-serverlar va brauzerlar.",
        "Statik va dinamik veb-saytlar. [1,3]",
    ]),
    (2, "Zamonaviy veb-freymvorklar va MVC.", [
        "Freymvorklar haqida umumiy tavsif.",
        "MVC arxitekturasi.",
        "Ishlab chiqish muhitlari bilan tanishtirish. [3,5]",
    ]),
    (2, "HTML5 va ochiq veb-platforma.", [
        "HTML5 semantik elementlari va tuzilishi.",
        "Multimedia (audio, video).",
        "Formalar va kiritishni tekshirish. [1,5]",
    ]),
    (2, "CSS3 va Responsive Web Design.", [
        "CSS sintaksisi va selektorlari.",
        "Box model, Flexbox, Grid.",
        "Media so‘rovlar va mobil birinchi yondashuv. [1,5]",
    ]),
    (2, "CSS xususiyatlari va effektlar.", [
        "Ranglar, shriftlar, o‘lchov birliklari.",
        "Transformatsiyalar, o‘tishlar (transition) va animatsiyalar. [1,5]",
    ]),
    (2, "JavaScript asoslari.", [
        "O‘zgaruvchilar, ma’lumotlar turlari, operatorlar.",
        "Boshqaruv tuzilmalari va funksiyalar. [2,5]",
    ]),
    (2, "JavaScript ma’lumotlar tuzilmalari.", [
        "Massivlar, obyektlar.",
        "Satrlar bilan ishlash.",
        "Muntazam ifodalar. [2,5]",
    ]),
    (2, "JavaScript DOM va asinxron dasturlash.", [
        "Hodisalarga asoslangan dasturlash.",
        "DOM manipulyatsiyasi.",
        "Promises, Fetch va AJAX. [2,5]",
    ]),
    (2, "PHP sintaksisi va asoslari.", [
        "PHP asoslari.",
        "O‘zgaruvchilar, ma’lumotlar turlari, operatorlar.",
        "Boshqaruv tuzilmalari. [3,5]",
    ]),
    (2, "PHP funksiyalar.", [
        "Tayyor funksiyalar.",
        "Foydalanuvchi funksiyalari.",
        "Ko‘lam (scope) va rekursiya. [3,5]",
    ]),
    (2, "PHP massivlar va satrlar.", [
        "Massivlar bilan ishlash.",
        "Satr funksiyalari.",
        "PHP da muntazam ifodalar. [3,5]",
    ]),
    (2, "PHP va MySQL integratsiyasi.", [
        "MySQL/MariaDB.",
        "Ma’lumotlar bazasiga ulanish va so‘rovlar.",
        "CRUD amallari. [3,6]",
    ]),
    (2, "PHP veb-ilovalarni ishlab chiqish.", [
        "Sessiyalarni boshqarish.",
        "Formalarni qayta ishlash.",
        "Fayllarni yuklash.",
        "Xavfsizlik asoslari. [3,6]",
    ]),
    (2, "Veb-xavfsizlik, SEO va zamonaviy texnologiyalar.", [
        "Umumiy zaifliklar (XSS, SQL injection, CSRF).",
        "HTTPS va SSL/TLS.",
        "Meta teglar, sayt xaritalari.",
        "XML, JSON, AJAX. [3,4,6]",
    ]),
]
AMALIY = [
    (2, "Web-dizayn tamoyillari va HTML hujjat tuzilishi. Sarlavhalar, paragraflar, ro‘yxatlar."),
    (2, "HTML jadvallar va formalar bilan ishlash. Kiritish maydonlari va validatsiya."),
    (2, "Gipermurojatlar va navigatsiya menyularini yaratish."),
    (2, "CSS integratsiya usullari (inline, internal, external) va asosiy stillarni qo‘llash."),
    (2, "CSS Box model, Flexbox va Grid tizimlari yordamida sahifa maketini tuzish."),
    (2, "Responsive dizayn va mobil birinchi yondashuv. Media so‘rovlardan foydalanish."),
    (2, "CSS xususiyatlari: ranglar, shriftlar, fonlar, chegaralar va soyalar."),
    (2, "CSS gradientlar, o‘tishlar va kalit kadrli animatsiyalar yaratish."),
    (2, "JavaScript ni HTML ga ulash va asosiy operatorlar bilan ishlash."),
    (2, "JavaScript massivlar, obyektlar va ular ustida amallar bajarish."),
    (2, "JavaScript DOM elementlarini manipulyatsiya qilish va hodisalarni boshqarish."),
    (2, "JavaScript yordamida interaktiv elementlar va oddiy animatsiyalar yaratish."),
    (2, "Web serverni (Apache/Nginx) mahalliy kompyuterda o‘rnatish va sozlash."),
    (2, "PHP sintaksisi va asosiy dasturlash tuzilmalari (shartlar, tsikllar) bilan ishlash."),
    (2, "PHP funksiyalar, massivlar va satrlar bilan ishlash."),
    (2, "PHP da fayllarni yuklash va serverda saqlash."),
    (2, "PHP formalarni qayta ishlash va ma’lumotlarni tekshirish."),
    (2, "PHP sessiyalarni boshqarish va oddiy foydalanuvchi autentifikatsiyasi."),
    (2, "PHP bilan MySQL ma’lumotlar bazasiga ulanish va CRUD so‘rovlarini bajarish."),
    (2, "AJAX yordamida veb-sahifani serverdan ma’lumotlar bilan yangilash (asinxron so‘rov)."),
    (2, "Yakuniy loyiha: front-end (HTML, CSS, JS) va back-end (PHP, MySQL) birlashtirilgan to‘liq veb-ilovani ishlab chiqish va taqdimot qilish."),
]
MUSTAQIL = [
    (6, "Web texnologiyalar tarixi va evolyutsiyasi (HTTP/1.1 dan HTTP/3 gacha rivojlanish) ni o‘rganish."),
    (6, "DNS tizimining ishlash prinsipi va domen nomlari ierarxiyasini tahlil qilish."),
    (6, "Mijoz-server va peer-to-peer arxitekturalarini qiyosiy tahlil qilish."),
    (6, "HTML5 ning yangi semantik elementlari va ularning SEO ga ta’sirini o‘rganish."),
    (6, "CSS Flexbox va Grid tizimlarini taqqoslash va amaliy misollar yaratish."),
    (6, "Responsive dizayn strategiyalari (Mobile First, Desktop First) ni amaliy o‘rganish."),
    (6, "JavaScript da Closure, Callback va Promise mexanizmlarini o‘rganish va misollar yozish."),
    (6, "Zamonaviy front-end freymvorklar (React, Vue, Angular) haqida tahliliy ma’lumot tayyorlash."),
    (6, "PHP da ob’ektga yo‘naltirilgan dasturlash asoslari (sinf, obyekt, meros) ni o‘rganish."),
    (6, "PHP va MySQL yordamida oddiy blog tizimi uchun ma’lumotlar bazasi sxemasini ishlab chiqish."),
    # 11–18: skanda juda xira (IZOH ga qarang)
    (6, "Veb-ilovalarda keng tarqalgan xavfsizlik zaifliklari (OWASP Top 10) ni o‘rganish."),
    (6, "HTTPS va SSL/TLS sertifikatlarning ishlash mexanizmini tahlil qilish."),
    (6, "Qidiruv tizimlari uchun optimallashtirish (SEO) ning asosiy omillarini o‘rganish."),
    (6, "XML va JSON formatlarini taqqoslash, ularning veb xizmatlardagi o‘rnini o‘rganish."),
    (6, "REST API tushunchasi va undan AJAX yordamida foydalanish bo‘yicha amaliy ish."),
    (6, "CMS tizimlari (WordPress) va freymvorklar (Laravel) ning qiyosiy tahlili."),
    (6, "Veb-ilovalarda unumdorlikni oshirish usullari (keshlash, CDN) ni o‘rganish."),
    (6, "Yakuniy mustaqil loyiha: tanlangan mavzu bo‘yicha to‘liq veb-sayt yaratish va himoya qilish."),
]
TN = [
    "WWW, veb-arxitekturasi, mijoz-server modeli va asosiy protokollar (HTTP, DNS) haqidagi fundamental tushunchalarni biladi.",
    "HTML5, CSS3 va JavaScript yordamida standartlarga mos, interaktiv veb-sahifalar yarata oladi.",
    "PHP dasturlash tili va MySQL ma’lumotlar bazasidan foydalanib, dinamik veb-ilovalarni ishlab chiqa oladi.",
    "Veb-ilovalarda xavfsizlik (XSS, SQL injection, CSRF), SEO va unumdorlikni optimallashtirish choralarini qo‘llay oladi.",
    "Responsive veb-dizayn, Flexbox/Grid tizimlari va media so‘rovlardan foydalangan holda mobil qurilmalarga moslashuvchan sahifalar yaratadi.",
    "JavaScript orqali DOM manipulyatsiyasi, hodisalarni boshqarish va asinxron so‘rovlar (AJAX, Fetch) amalga oshiradi.",
    "PHP va MySQL yordamida CRUD (Create, Read, Update, Delete) amallarini bajaruvchi back-end qismini loyihalaydi.",
    "Sessiyalar, formalar, fayl yuklash va autentifikatsiya mexanizmlarini o‘z ichiga olgan to‘liq veb-loyihani yakuniy mahsulot sifatida yetkazib bera oladi.",
]
ADABIYOT = [
    # Asosiy adabiyotlar
    "1. Duckett, J. HTML & CSS: Design and Build Websites. Wiley, 2011.",
    "2. Duckett, J. JavaScript & jQuery: Interactive Front-End Web Development. Wiley, 2014.",
    "3. Nixon, R. Learning PHP, MySQL & JavaScript: A Step-by-Step Guide to Creating Dynamic Websites. O‘Reilly Media, 2021.",
    "4. Matthes, E. Python Crash Course. No Starch Press, 2023. (Server tomoni tushunchalar uchun)",
    "5. W3Schools Online Web Tutorials: https://www.w3schools.com/",
    "6. MDN Web Docs: https://developer.mozilla.org/",
    # Qo‘shimcha adabiyotlar
    "7. Flanagan, D. JavaScript: The Definitive Guide. O‘Reilly Media, 2020.",
    "8. Williams, B., Damstra, J. Professional WordPress. Wrox, 2020. (CMS tushunchalari uchun)",
    # Axborot manbaalari
    "9. https://www.w3.org/",
    "10. https://www.php.net/",
    "11. https://dev.mysql.com/doc/",
    "12. https://httpd.apache.org/docs/",
    "13. https://nodejs.org/en/docs/ (zamonaviy veb texnologiyalari uchun)",
]
MOSLIK = [
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Sirtqi\Veb dasturlashga kirish.pdf",
     "60610300 – Kompyuter injiniringi: (AT-Servis), 4-kurs sirtqi, 7-semestr, kod VDK2806, 4 kredit; 120 soat: 8 ma’ruza (M1–M4), 8 amaliy (A1–A4), 104 mustaqil (18 topshiriq: 17×6 + 2). "
     "Asosiysining qisqartirilgan varianti: ma’ruzalar yiriklashtirilgan (M1 Veb-dasturlashga kirish; M2 Front-end texnologiyalar: HTML5 va CSS3; M3 JavaScript va interaktivlik; M4 Server tomoni dasturlash: PHP va MySQL), "
     "mashg‘ulot turi «amaliy» (asosiyda «tajriba»), maqsad/TN matnlari qisqaroq, MT mavzulari asosiysiga mazmunan mos, lekin qisqa ifodalangan; tuzuvchi va adabiyotlar asosiyga o‘xshash."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Veb texnalogiyalar.pdf", "alohida fan «Veb texnologiyalar» (bog‘liq, birlashtirilmadi)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Veb texnalogiyalar (2).pdf", "alohida fan «Veb texnologiyalar» (bog‘liq, birlashtirilmadi)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Sirtqi\Veb texnologiyalar (3).pdf", "alohida fan «Veb texnologiyalar» (bog‘liq)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Masofaviy\Veb texnologiyalar (4).pdf", "alohida fan «Veb texnologiyalar» (bog‘liq)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Veb ilovalarni dasturlash.pdf", "alohida fan «Veb ilovalarni dasturlash» (bog‘liq; boshqa variantlari: ..._kunduzgi.pdf, 3- kurs masofaviy, 4-kurs Sirtqi (2), 4-kurs Masofaviy (3))"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Veb tizimlar.pdf", "alohida fan «Veb tizimlar(i)» (bog‘liq; 3- kurs masofaviy\\Veb tizimlari.pdf ham bor)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\3-kurs Kunduzgi\Veb dizayn.pdf", "alohida fan «Veb dizayn» (bog‘liq; shuningdek «kompyuter grafikasi va veb dizayn.pdf»)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\magstr", "magistratura «Web texnologiyalar va tillar» (4 fayl) — alohida fan"),
]
IZOH = (
    "1) Asosiy (kunduzgi) faylda muqovada fan nomi «VEB DASTURLASHGA KIRISH», lekin 1-jadvaldagi «Fanning nomi» katagida «Veb texnologiyalar» deb yozilgan; "
    "3-bo‘limda «“Veb texnologiyalar” fanini o‘zlashtirish uchun…» va 8-bo‘limda «“Veb texnologiyalar” fani bo‘yicha…» deyilgan, baholash mezonida ham «Veb texnologiyalar … shablon/plagin» iboralari bor — matn boshqa fandan ko‘chirilgan ko‘rinadi. Kod VT2606 ham «VT» (Veb texnologiyalar) ga ishora qiladi; sirtqi variantda kod VDK2806 va nom to‘g‘ri. "
    "2) Mashg‘ulot turi jadvalda «Tajriba» (42 soat), ro‘yxat sarlavhasi «Tajriba mashg‘ulotlar (A)», bandlar T1–T21 — shu sababli AMALIY_TUR = \"laboratoriya\". "
    "3) Soatlar yig‘indisi mos: ma’ruza 15×2=30, tajriba 21×2=42, MT 18×6=108. "
    "4) 6-sahifaning yuqori qismi (MT 11–18 bandlari va izohning boshi) skanda juda xira/qiyshaygan; matn kattalashtirib o‘qildi va sirtqi variantdagi mos bandlar bilan solishtirib tekshirildi, ammo ishonch past: "
    "ayniqsa 12-band («sertifikatlarning» yoki «sertifikatlarining») va 14-band oxiri («o‘rnini o‘rganish») so‘zlarini qayta ko‘rib chiqish tavsiya etiladi. "
    "5) Ma’ruza kichik mavzulari skanda kursiv emas, oddiy matn; gaplar bo‘yicha ajratildi, oxirgi bandda adabiyot havolasi ([1,2,3] kabi) aynan saqlandi. "
    "6) «Web»/«Veb», «obyekt»/«ob’ekt», «Gipermurojatlar» kabi yozuvlar asl holicha qoldirildi."
)
