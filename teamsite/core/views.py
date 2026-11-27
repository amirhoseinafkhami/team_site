from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from members.models import Member, Project
from .models import ContactMessage, Service, Stat


def home(request):
    members = Member.objects.all()
    projects = Project.objects.filter(featured=True).select_related("member")
    return render(request, "core/home.html", {
        "members": members,
        "projects": projects,
        "stats": Stat.objects.all(),
        "services": Service.objects.all(),
    })


def set_lang(request, code):
    if code in ("fa", "en"):
        request.session["lang"] = code
    nxt = request.META.get("HTTP_REFERER", "/")
    if not url_has_allowed_host_and_scheme(nxt, allowed_hosts={request.get_host()}):
        nxt = "/"
    return redirect(nxt)


@require_POST
def contact(request):
    lang = request.session.get("lang", "fa")
    # فیلد مخفی website برای فریب ربات‌هاست
    if not request.POST.get("website"):
        name = request.POST.get("name", "").strip()[:80]
        email = request.POST.get("email", "").strip()[:254]
        text = request.POST.get("message", "").strip()[:3000]
        if name and email and text:
            ContactMessage.objects.create(name=name, email=email, message=text)
            messages.success(request, "پیام شما ارسال شد. ممنون!" if lang == "fa" else "Message sent. Thank you!")
        else:
            messages.error(request, "همه فیلدها را پر کنید." if lang == "fa" else "Please fill in all fields.")
    return redirect("/#contact")
