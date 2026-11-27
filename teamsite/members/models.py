from django.conf import settings
from django.db import models


class Member(models.Model):
    """یک عضو تیم. هر کاربر (User) دقیقاً به یک Member وصل است."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, verbose_name="حساب کاربری",
                                null=True, blank=True, on_delete=models.SET_NULL, related_name="member")
    slug = models.SlugField("نشانی (slug)", unique=True)
    order = models.PositiveSmallIntegerField("ترتیب نمایش", default=0)
    template_name = models.CharField("قالب رزومه", max_length=100, default="members/resume.html",
                                     help_text="برای صفحه اختصاصی: مثلاً members/custom_ali.html")

    name_fa = models.CharField("نام (فارسی)", max_length=80)
    name_en = models.CharField("Name (EN)", max_length=80, blank=True)
    role_fa = models.CharField("نقش (فارسی)", max_length=100, blank=True)
    role_en = models.CharField("Role (EN)", max_length=100, blank=True)
    bio_fa = models.TextField("درباره من (فارسی)", blank=True)
    bio_en = models.TextField("About me (EN)", blank=True)

    photo = models.ImageField("عکس", upload_to="members/", blank=True)
    resume_pdf = models.FileField("فایل PDF رزومه", upload_to="pdf/", blank=True)
    email = models.EmailField("ایمیل", blank=True)
    github = models.URLField("گیت‌هاب", blank=True)
    linkedin = models.URLField("لینکدین", blank=True)
    telegram = models.URLField("تلگرام", blank=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "عضو تیم"
        verbose_name_plural = "اعضای تیم"

    def __str__(self):
        return self.name_fa


class Skill(models.Model):
    member = models.ForeignKey(Member, related_name="skills", on_delete=models.CASCADE)
    name_fa = models.CharField("مهارت (فارسی)", max_length=60)
    name_en = models.CharField("Skill (EN)", max_length=60, blank=True)
    level = models.PositiveSmallIntegerField("سطح (۰ تا ۱۰۰)", default=50)

    class Meta:
        ordering = ["-level", "id"]
        verbose_name = "مهارت"
        verbose_name_plural = "مهارت‌ها"

    def __str__(self):
        return self.name_fa


class Experience(models.Model):
    member = models.ForeignKey(Member, related_name="experiences", on_delete=models.CASCADE)
    title_fa = models.CharField("سمت (فارسی)", max_length=100)
    title_en = models.CharField("Title (EN)", max_length=100, blank=True)
    place_fa = models.CharField("محل (فارسی)", max_length=100, blank=True)
    place_en = models.CharField("Place (EN)", max_length=100, blank=True)
    start = models.CharField("شروع", max_length=20, blank=True)
    end = models.CharField("پایان (خالی = تاکنون)", max_length=20, blank=True)
    desc_fa = models.TextField("توضیح (فارسی)", blank=True)
    desc_en = models.TextField("Description (EN)", blank=True)

    class Meta:
        ordering = ["-id"]
        verbose_name = "سابقه"
        verbose_name_plural = "سوابق"

    def __str__(self):
        return self.title_fa


class Project(models.Model):
    member = models.ForeignKey(Member, related_name="projects", on_delete=models.CASCADE)
    title_fa = models.CharField("عنوان (فارسی)", max_length=100)
    title_en = models.CharField("Title (EN)", max_length=100, blank=True)
    desc_fa = models.TextField("توضیح (فارسی)", blank=True)
    desc_en = models.TextField("Description (EN)", blank=True)
    url = models.URLField("لینک پروژه", blank=True)
    image = models.ImageField("تصویر", upload_to="projects/", blank=True)
    featured = models.BooleanField("نمایش در صفحه اصلی", default=False)

    class Meta:
        ordering = ["-id"]
        verbose_name = "پروژه"
        verbose_name_plural = "پروژه‌ها"

    def __str__(self):
        return self.title_fa


class Education(models.Model):
    member = models.ForeignKey(Member, related_name="educations", on_delete=models.CASCADE)
    degree_fa = models.CharField("مقطع / گواهینامه (فارسی)", max_length=100)
    degree_en = models.CharField("Degree / certificate (EN)", max_length=100, blank=True)
    school_fa = models.CharField("مؤسسه (فارسی)", max_length=100, blank=True)
    school_en = models.CharField("Institution (EN)", max_length=100, blank=True)
    year = models.CharField("سال", max_length=20, blank=True)

    class Meta:
        ordering = ["-id"]
        verbose_name = "تحصیلات / گواهینامه"
        verbose_name_plural = "تحصیلات و گواهینامه‌ها"

    def __str__(self):
        return self.degree_fa
