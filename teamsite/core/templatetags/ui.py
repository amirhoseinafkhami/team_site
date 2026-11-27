"""تگ‌های قالب برای دوزبانه‌سازی.

{% t "key" %}          -> متن ثابت رابط کاربری به زبان فعلی
{% loc obj "name" %}   -> فیلد name_fa یا name_en (با جایگزین اگر خالی بود)
"""
from django import template

register = template.Library()

STRINGS = {
    "fa": {
        "back": "بازگشت", "view_resume": "مشاهده رزومه", "download_pdf": "دانلود رزومه (PDF)",
        "print": "چاپ / ذخیره PDF", "skills": "مهارت‌ها", "assessment": "ارزیابی مهارت‌ها",
        "experience": "سوابق و تجربیات", "education": "تحصیلات و گواهینامه‌ها", "projects": "نمونه‌کارها",
        "contact": "تماس", "featured_projects": "پروژه‌های منتخب", "services": "خدمات و توانایی‌های تیم",
        "contact_title": "با ما در تماس باشید", "name": "نام", "email": "ایمیل", "message": "پیام",
        "send": "ارسال پیام", "rights": "تمامی حقوق محفوظ است.", "present": "تاکنون",
        "toggle_theme": "تغییر حالت تیره/روشن", "other_lang": "EN", "team": "تیم", "visit": "مشاهده",
        "prev": "قبلی", "next": "بعدی", "no_items": "هنوز موردی اضافه نشده است.",
    },
    "en": {
        "back": "Back", "view_resume": "View resume", "download_pdf": "Download resume (PDF)",
        "print": "Print / Save as PDF", "skills": "Skills", "assessment": "Skill assessment",
        "experience": "Experience", "education": "Education & certificates", "projects": "Portfolio",
        "contact": "Contact", "featured_projects": "Featured projects", "services": "What we do",
        "contact_title": "Get in touch", "name": "Name", "email": "Email", "message": "Message",
        "send": "Send message", "rights": "All rights reserved.", "present": "Present",
        "toggle_theme": "Toggle dark / light", "other_lang": "FA", "team": "Team", "visit": "Visit",
        "prev": "Previous", "next": "Next", "no_items": "Nothing here yet.",
    },
}


@register.simple_tag(takes_context=True)
def t(context, key):
    lang = context.get("LANG", "fa")
    return STRINGS.get(lang, STRINGS["fa"]).get(key, key)


@register.simple_tag(takes_context=True)
def loc(context, obj, field):
    lang = context.get("LANG", "fa")
    other = "en" if lang == "fa" else "fa"
    return getattr(obj, f"{field}_{lang}", "") or getattr(obj, f"{field}_{other}", "") or ""
