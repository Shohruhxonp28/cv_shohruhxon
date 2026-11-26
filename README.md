# 🖥️ Shohruhxon Professional Dasturchi Portfoliose Platformasi

Ajoyib, zamonaviy, texnik jihatdan mukammal va to'liq moslashtirilgan shaxsiy raqamli identifikatsiya va portfolio platformasi. Ushbu platforma **Python**, **Django**, **PostgreSQL** va **Vanilla CSS/JS** yordamida yaratilgan.

U kontentga asoslangan, admin panel (premium **Jazzmin** mavzusi bilan sozlangan) orqali to'liq boshqariladigan bo'lib, gibrid **PDF Rezyume/CV generatoriga** ega, **uchta tilni** (UZ, EN, RU) va **Tungi/Kunduzgi rejimni** qo'llab-quvvatlaydi.

Ushbu loyihada buyurtmaga muvofiq **sertifikatlar modellari butunlay olib tashlangan** hamda o'rniga dinamik ta'lim va o'rganishlar (**Education & Learning**) tizimi joriy qilingan.

---

## 🚀 Asosiy Imkoniyatlar

*   **Premium Dizayn**: Tahririy va terminal uslubidagi, darhol e'tiborni tortadigan moslashuvchan dizayn.
*   **To'liq boshqariladigan kontent**: Tarjimai hol, tajribalar, ko'nikmalar, ta'lim, loyihalar, blog va ijtimoiy tarmoq havolalarini to'g'ridan-to'g'ri admin paneldan boshqaring.
*   **Dinamik CV tizimi**: 3 xil CV dizaynidan birini tanlash (Minimal, Modern, Developer) va ularni yuqori sifatli, matni tanlanadigan PDF formatida yuklab olish.
*   **Spamdan himoyalangan aloqa formasi**: Admin panelni spam-botlardan himoya qiluvchi honeypot (tuzoq) validatsiyasiga ega.
*   **Ko'p tilli qo'llab-quvvatlash**: O'zbek (standart), Ingliz va Rus tillari o'rtasida oson o'tish.
*   **SEO Optimizatsiya**: Dinamik metadata, kanonik URL-manzillar, OG teglar, dinamik sitemap.xml va moslashtirilgan robots.txt shabloni.

---

## 🛠️ Texnologiyalar

*   **Backend**: Python 3.12+, Django 5.x, Django ORM, django-decouple, django-markdownx.
*   **Ma'lumotlar bazasi**: PostgreSQL (lokal ishlash uchun trust avtorizatsiyani qo'llab-quvvatlaydi).
*   **Frontend**: Semantik HTML5, Maxsus CSS3 o'zgaruvchilari, Vanilla JavaScript, FontAwesome, Devicon.
*   **PDF Eksport qiluvchi**: Gibrid WeasyPrint (C-kutubxona yordamida) + xhtml2pdf (Sof Python zaxira varianti).

---

## ⚙️ Lokal sharoitda ishga tushirish

Windows operatsion tizimida platformani lokal ishga tushirish uchun quyidagi bosqichlarni bajaring:

### 1. Talablar va Python o'rnatish
*   Kompyuteringizda [Python 3.12](https://www.python.org/downloads/) o'rnatilganligiga ishonch hosil qiling.
*   PostgreSQL o'rnatilgan va faol ishlash rejimida ekanligini tekshiring.

### 2. Virtual muhitni sozlash
Loyihani yuklab oling va virtual muhit (virtual environment) yarating:
```powershell
# Muhit yaratish
python -m venv venv

# Muhitni faollashtirish
venv\Scripts\activate
```

### 3. Kutubxonalarni o'rnatish
Barcha paketlar va bog'liqliklarni o'rnating:
```powershell
pip install -r requirements.txt
```

### 4. Ma'lumotlar bazasini yaratish
PostgreSQL ma'lumotlar bazasini yarating:
```sql
CREATE DATABASE portfolio_db;
```

### 5. Muhit parametrlarini sozlash (Environment Variables)
`.env.example` faylini nusxalab `.env` nomiga o'zgartiring va ma'lumotlar bazasi hisob ma'lumotlarini kiriting:
```env
SECRET_KEY=django-insecure-your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=portfolio_db
DB_USER=postgres
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=5432
```

### 6. Migratsiyalarni amalga oshirish
Tizim jadvallarini ma'lumotlar bazasida yarating:
```powershell
python manage.py migrate
```

### 7. Ma'lumotlarni yuklash (Seed data)
Loyiha uchun namuna tariqasidagi tarjimai hol, CV sozlamalari, ijtimoiy tarmoqlar, namunaviy loyihalar va blog maqolalarini avtomatik to'ldirish uchun seeder skriptini ishga tushiring:
```powershell
python seed.py
```
*Eslatma: Ushbu skript avtomatik ravishda superuser (administrator) ham yaratadi:*
*   **Foydalanuvchi nomi**: `admin`
*   **Parol**: `adminpass123`

### 8. Statik fayllarni yig'ish
Loyiha statik fayllarini server uchun yig'ing:
```powershell
python manage.py collectstatic --no-input
```

### 9. Lokal serverni ishga tushirish
Serverni ishga tushiring:
```powershell
python manage.py runserver
```
Veb-saytga havola: `http://127.0.0.1:8000/`  
Admin panelga havola: `http://127.0.0.1:8000/admin/`

---

## ☁️ Render xizmatiga joylashtirish (Deployment)

Loyiha **Render** bulutli platformasiga joylashtirishga tayyor holatda sozlangan:

1.  **Render** saytidan hisob yarating va loyihaning GitHub repozitoriysiga ulang.
2.  **Environment** (Muhit): Python tanlang.
3.  **Build Command** (Yig'ish buyrug'i): `./build.sh` (faylning ishga tushish huquqi (executable) borligiga ishonch hosil qiling: `chmod +x build.sh`).
4.  **Start Command** (Ishga tushirish buyrug'i): `gunicorn config.wsgi:application`.
5.  **Environment Variables** (Muhit o'zgaruvchilari):
    *   `DJANGO_SETTINGS_MODULE` - `config.settings.production` (Renderda avtomatik tanlanadi, `DEBUG=False` bo'lishi uchun).
    *   `SECRET_KEY` - xavfsiz tasodifiy satr.
    *   `ALLOWED_HOSTS` - sizning maxsus domenlaringiz (masalan, `cv-shohruhxon.onrender.com`).
    *   PostgreSQL ma'lumotlar bazasini qo'shing va `DATABASE_URL` (tavsiya etiladi, Render ichki ulanish URL manzili) yoki `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` hamda `DB_SSLMODE=require` o'zgaruvchilarini Render boshqaruv panelida bog'lang. (*Eslatma: Render Free PostgreSQL bazalari 30 kundan keyin muddati tugaydi va to'xtatiladi.*)
