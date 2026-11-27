"""python manage.py setup_team

گروه «Members» با دسترسی محدود، سه کاربر عضو تیم و داده‌ی اولیه می‌سازد.
رمزهای تصادفی فقط یک بار چاپ می‌شوند؛ هر عضو بعداً رمزش را عوض کند.
"""
from django.contrib.auth.models import Group, Permission, User
from django.core.management.base import BaseCommand
from django.utils.crypto import get_random_string

from core.models import Service, SiteSetting, Stat
from members.models import Member

TEAM = [
    ("alireza", "alireza-asadlou", "علیرضا اسدلو", "Alireza Asadlou"),
    ("amirhossein", "amirhossein-afkhami", "امیرحسین افخمی", "Amirhossein Afkhami"),
    ("sadra", "sadra-safari", "صدرا صفری", "Sadra Safari"),
]


class Command(BaseCommand):
    help = "ساخت گروه دسترسی، کاربران اعضا و داده اولیه"

    def handle(self, *args, **opts):
        group, _ = Group.objects.get_or_create(name="Members")
        perms = Permission.objects.filter(content_type__app_label="members").exclude(
            codename__in=["add_member", "delete_member"])
        group.permissions.set(perms)

        for i, (username, slug, fa, en) in enumerate(TEAM):
            user, created = User.objects.get_or_create(username=username, defaults={"is_staff": True})
            if created:
                pw = get_random_string(12)
                user.set_password(pw)
                user.is_staff = True
                user.save()
                self.stdout.write(self.style.WARNING(f"کاربر {username}  رمز: {pw}"))
            user.groups.add(group)
            Member.objects.get_or_create(slug=slug, defaults={
                "user": user, "name_fa": fa, "name_en": en, "order": i})

        SiteSetting.load()
        if not Stat.objects.exists():
            for i, (v, fa, en) in enumerate([(0, "پروژه تکمیل‌شده", "Projects done"),
                                             (0, "همکار و مشتری", "Clients"),
                                             (0, "سال تجربه", "Years of experience"),
                                             (0, "دستاورد", "Achievements")]):
                Stat.objects.create(value=v, label_fa=fa, label_en=en, order=i)
        if not Service.objects.exists():
            for i in range(1, 4):
                Service.objects.create(title_fa=f"خدمت {i}", title_en=f"Service {i}", order=i)
        self.stdout.write(self.style.SUCCESS("آماده است. حالا createsuperuser را اجرا کنید."))
