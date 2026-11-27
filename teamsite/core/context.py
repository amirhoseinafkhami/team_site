from .models import SiteSetting


def site(request):
    """زبان فعلی، جهت صفحه و تنظیمات سایت را به همه قالب‌ها می‌دهد."""
    lang = request.session.get("lang", "fa")
    if lang not in ("fa", "en"):
        lang = "fa"
    return {"LANG": lang, "DIR": "rtl" if lang == "fa" else "ltr", "SITE": SiteSetting.load()}
