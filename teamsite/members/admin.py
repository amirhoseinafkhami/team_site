from django.contrib import admin
from .models import Education, Experience, Member, Project, Skill


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


class ExperienceInline(admin.StackedInline):
    model = Experience
    extra = 0


class ProjectInline(admin.StackedInline):
    model = Project
    extra = 0


class EducationInline(admin.TabularInline):
    model = Education
    extra = 0


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    """هر عضو فقط رکورد خودش را می‌بیند و ویرایش می‌کند؛ مدیر کل همه را."""
    list_display = ("name_fa", "name_en", "user", "order")
    inlines = [SkillInline, ExperienceInline, ProjectInline, EducationInline]
    fieldsets = (
        ("تنظیمات", {"fields": ("user", "slug", "order", "template_name")}),
        ("فارسی", {"fields": ("name_fa", "role_fa", "bio_fa")}),
        ("English", {"fields": ("name_en", "role_en", "bio_en")}),
        ("رسانه و لینک‌ها", {"fields": ("photo", "resume_pdf", "email", "github", "linkedin", "telegram")}),
    )
    SUPER_ONLY = ("user", "slug", "order", "template_name")

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs if request.user.is_superuser else qs.filter(user=request.user)

    def get_readonly_fields(self, request, obj=None):
        return () if request.user.is_superuser else self.SUPER_ONLY

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        if obj is not None and not request.user.is_superuser:
            return obj.user_id == request.user.id
        return super().has_change_permission(request, obj)
