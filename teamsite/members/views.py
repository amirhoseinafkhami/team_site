from django.shortcuts import get_object_or_404, render
from .models import Member


def resume(request, slug):
    m = get_object_or_404(Member, slug=slug)
    # هر عضو می‌تواند template_name اختصاصی داشته باشد
    return render(request, m.template_name, {
        "m": m,
        "skills": m.skills.all(),
        "experiences": m.experiences.all(),
        "projects": m.projects.all(),
        "educations": m.educations.all(),
    })
