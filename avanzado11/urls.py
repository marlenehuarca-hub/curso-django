from django.urls import path
from . import views

urlpatterns = [
    path("avanzado11/panel/", views.panel, name="avanzado11_panel"),
]