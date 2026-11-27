from django.urls import path
from . import views

urlpatterns = [
    path("m/<slug:slug>/", views.resume, name="resume"),
]
