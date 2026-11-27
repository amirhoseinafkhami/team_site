# سایت تیمی (Django)

سایت سه‌نفره‌ی تیم: صفحه اصلی با سه پنل عمودی، رزومه‌ی خلاقِ Bento برای هر عضو، دوزبانه (FA/EN)، حالت تیره/روشن،
فرم تماس، لودر و کارسر سفارشی. هر عضو رزومه‌ی خودش را از پنل مدیریت ویرایش می‌کند و مدیر کل همه‌چیز را کنترل می‌کند.

## راه‌اندازی (یک‌بار)
```bash
python -m venv venv
source venv/bin/activate          # ویندوز: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations core members
python manage.py migrate
python manage.py setup_team       # ساخت گروه دسترسی + ۳ کاربر عضو + داده اولیه (رمزها یک‌بار چاپ می‌شوند)
python manage.py createsuperuser  # مدیر کل
python manage.py runserver
```
- سایت: http://127.0.0.1:8000/
- پنل مدیریت: http://127.0.0.1:8000/admin/

## چه کسی چه چیزی را ویرایش می‌کند
| کاربر | دسترسی در /admin/ |
|---|---|
| **مدیر کل** (superuser) | همه‌چیز: اعضا و کاربران، تنظیمات سایت، آمار، خدمات، پیام‌های تماس، پروژه‌های منتخب |
| **هر عضو** (alireza / amirhossein / sadra) | فقط رکورد «عضو تیم» خودش: نام، نقش، درباره من، عکس، PDF، لینک‌ها + مهارت‌ها، سوابق، پروژه‌ها، تحصیلات |

عضو نمی‌تواند عضو دیگر را ببیند، عضو جدید بسازد یا slug/ترتیب را عوض کند. تیک «نمایش در صفحه اصلی» روی پروژه، آن را در اسلایدر خانه می‌گذارد.

## ساختار پوشه‌ها: چی کجاست
```
teamsite/
├─ manage.py                       # ورودی دستورات Django
├─ requirements.txt                # Django, Pillow
├─ config/                         # تنظیمات پروژه
│  ├─ settings.py                  #   تنظیمات کلی، زبان، media/static
│  ├─ urls.py                      #   مسیر اصلی + عنوان پنل ادمین
│  └─ wsgi.py / asgi.py
├─ core/                           # صفحه اصلی و بخش‌های کل سایت
│  ├─ models.py                    #   SiteSetting, Stat (آمار), Service (خدمات), ContactMessage
│  ├─ views.py                     #   home، تغییر زبان، فرم تماس
│  ├─ admin.py                     #   پنل مدیر کل برای این مدل‌ها
│  ├─ context.py                   #   زبان/جهت/تنظیمات سایت برای همه قالب‌ها
│  └─ templatetags/ui.py           #   {% t "key" %} متن‌های ثابت دوزبانه، {% loc obj "field" %}
├─ members/                        # اعضا و رزومه‌ها
│  ├─ models.py                    #   Member, Skill, Experience, Project, Education
│  ├─ admin.py                     #   محدود کردن هر عضو به رکورد خودش
│  ├─ views.py / urls.py           #   صفحه‌ی /m/<slug>/
│  └─ management/commands/setup_team.py   # ساخت کاربران و گروه دسترسی
├─ templates/
│  ├─ base.html                    #   هدر، لودر، کارسر، دکمه زبان/تم
│  ├─ core/home.html               #   پنل‌ها، آمار، اسلایدر، خدمات، تماس و فوتر
│  └─ members/resume.html          #   رزومه‌ی Bento (قالب پیش‌فرض همه)
├─ static/
│  ├─ css/theme.css                #   رنگ‌ها (ایندیگو)، تم تیره، ریسپانسیو، چاپ
│  └─ js/ main.js (تم/لودر/کارسر/شمارنده)، home.js (پنل‌ها/اسلایدر)، radar.js (نمودار رادار)
└─ media/                          # عکس‌ها و PDFهای آپلودشده (در Git نمی‌رود)
```

## کارهای رایج
- **تغییر رنگ/فونت کل سایت:** بالای `static/css/theme.css` (متغیرهای `--accent` و ...).
- **متن ثابت رابط (دکمه‌ها و عنوان‌ها):** دیکشنری `STRINGS` در `core/templatetags/ui.py`.
- **محتوای دوزبانه:** هر فیلد دو نسخه `_fa` و `_en` دارد؛ اگر نسخه‌ی زبان فعلی خالی باشد از زبان دیگر نمایش می‌دهد.
- **صفحه‌ی اختصاصی برای یک عضو:** فایل جدید `templates/members/custom_ali.html` بسازید (با `{% extends "base.html" %}`)
  و در ادمین مقدار «قالب رزومه» همان عضو را `members/custom_ali.html` بگذارید.
- **دانلود PDF:** اگر عضو فایل PDF آپلود کند همان دانلود می‌شود، وگرنه دکمه‌ی چاپ/ذخیره PDF مرورگر با استایل چاپ آماده کار می‌کند.
- **اسکرول افقی اسلایدر / آکاردئون موبایل:** `static/js/home.js`.

## کار تیمی با Git
1. هر نفر شاخه‌ی خودش (`feat/ali-custom-resume`) و فقط فایل‌های خودش را تغییر دهد.
2. `base.html`، `theme.css` و `main.js` را فقط یک نفر (مسئول UI) تغییر دهد تا ظاهر یکدست بماند.
3. محتوا (متن، عکس، مهارت) از ادمین وارد می‌شود، نه از کد؛ دیتابیس `db.sqlite3` و `media/` را commit نکنید.
4. قبل از merge روی موبایل و دسکتاپ و هر دو زبان تست کنید.

## قبل از انتشار (production)
- `DJANGO_DEBUG=0`، یک `DJANGO_SECRET_KEY` قوی و `DJANGO_ALLOWED_HOSTS=yourdomain.com` تنظیم کنید.
- `python manage.py collectstatic` و سرو فایل‌های static/media با Nginx یا WhiteNoise.
- رمز کاربران اولیه را از ادمین عوض کنید.
