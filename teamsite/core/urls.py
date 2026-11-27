from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("lang/<str:code>/", views.set_lang, name="set_lang"),
    path("contact/", views.contact, name="contact"),
]
