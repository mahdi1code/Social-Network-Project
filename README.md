# Social Network Project 🧑‍🤝‍🧑

این پروژه یک **شبکه اجتماعی ساده** است که با **Django** در بک‌اند و **Node.js** در فرانت‌اند پیاده‌سازی شده است.  
هدف پروژه تمرین مفاهیم بک‌اند، احراز هویت کاربران، پست‌ها و مدیریت فایل‌های رسانه‌ای می‌باشد.

---

## 🛠 Tech Stack

### Backend
- Python
- Django 5.2.8
- SQLite (در حالت توسعه)
- Django Authentication System

### Frontend
- Node.js
- HTML / CSS / JavaScript
- (در صورت استفاده: Tailwind CSS)

---

## 📂 Project Structure

```text
socialproject/
│
├── users/          # مدیریت کاربران (ثبت‌نام، لاگین، پروفایل)
├── posts/          # پست‌ها و محتوای کاربران
├── socialproject/  # تنظیمات اصلی پروژه
├── media/          # فایل‌های آپلود شده (عکس پروفایل، پست‌ها)
├── db.sqlite3      # دیتابیس
└── manage.py
⚙️ Settings Overview
برخی تنظیمات مهم پروژه:

DEBUG = True (فقط برای توسعه)

دیتابیس پیش‌فرض: SQLite

مسیر فایل‌های مدیا:

python
Copy code
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
احراز هویت:

python
Copy code
LOGIN_URL = 'login'
LOGOUT_URL = 'logout'
ایمیل‌ها در حالت توسعه در کنسول نمایش داده می‌شوند:

python
Copy code
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
🚀 Installation & Run
Backend (Django)
bash
Copy code
python -m venv venv
source venv/bin/activate   # ویندوز: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
سرور روی آدرس زیر اجرا می‌شود:

cpp
Copy code
http://127.0.0.1:8000/
Frontend (Node.js)
bash
Copy code
npm install
npm run dev
✨ Features
ثبت‌نام و ورود کاربران

سیستم لاگین و لاگ‌اوت

ایجاد پست

آپلود عکس (پروفایل / پست)

نمایش پست‌ها

ساختار مناسب برای توسعه بیشتر

🧪 Development Status
🚧 پروژه در حال توسعه است
برنامه‌ریزی برای اضافه شدن:

لایک و کامنت

فالو / آنفالو

API با Django REST Framework

اتصال به دیتابیس MySQL یا PostgreSQL

👤 Author
GitHub: mahdi1code

Backend Developer (Python & Django)

📄 License
این پروژه صرفاً جهت آموزش و تمرین ساخته شده است.


---

اگر بخوای:
- نسخه **خیلی ساده‌تر**
- یا نسخه **کاملاً حرفه‌ای برای استخدام**
- یا مخصوص **پروژه API + DRF**

بگو برات همونو ادیت می‌کنم 👌