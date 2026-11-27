from django.db import models


class SiteSetting(models.Model):
    """تنظیمات کلی سایت (فقط یک رکورد). فقط مدیر کل ویرایش می‌کند."""
    team_name_fa = models.CharField("نام تیم (فارسی)", max_length=80, default="تیم ما")
    team_name_en = models.CharField("Team name (EN)", max_length=80, default="Our Team")
    tagline_fa = models.CharField("شعار (فارسی)", max_length=160, blank=True)
    tagline_en = models.CharField("Tagline (EN)", max_length=160, blank=True)
    email = models.EmailField("ایمیل تماس", blank=True)
    telegram = models.URLField("تلگرام", blank=True)
    instagram = models.URLField("اینستاگرام", blank=True)
    github = models.URLField("گیت‌هاب", blank=True)

    class Meta:
        verbose_name = "تنظیمات سایت"
        verbose_name_plural = "تنظیمات سایت"

    def __str__(self):
        return self.team_name_fa

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Stat(models.Model):
    """کارت‌های آمار و دستاوردها (شمارنده انیمیشنی)."""
    value = models.PositiveIntegerField("عدد", default=0)
    suffix = models.CharField("پسوند (مثل +)", max_length=5, blank=True)
    label_fa = models.CharField("عنوان (فارسی)", max_length=60)
    label_en = models.CharField("Label (EN)", max_length=60, blank=True)
    order = models.PositiveSmallIntegerField("ترتیب", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "آمار"
        verbose_name_plural = "آمار و دستاوردها"

    def __str__(self):
        return self.label_fa


class Service(models.Model):
    """خدمات و توانایی‌های تیم."""
    title_fa = models.CharField("عنوان (فارسی)", max_length=80)
    title_en = models.CharField("Title (EN)", max_length=80, blank=True)
    desc_fa = models.TextField("توضیح (فارسی)", blank=True)
    desc_en = models.TextField("Description (EN)", blank=True)
    order = models.PositiveSmallIntegerField("ترتیب", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "خدمت"
        verbose_name_plural = "خدمات تیم"

    def __str__(self):
        return self.title_fa


class ContactMessage(models.Model):
    name = models.CharField("نام", max_length=80)
    email = models.EmailField("ایمیل")
    message = models.TextField("پیام", max_length=3000)
    created = models.DateTimeField("زمان", auto_now_add=True)
    is_read = models.BooleanField("خوانده شد", default=False)

    class Meta:
        ordering = ["-created"]
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"

    def __str__(self):
        return f"{self.name} · {self.created:%Y-%m-%d}"
