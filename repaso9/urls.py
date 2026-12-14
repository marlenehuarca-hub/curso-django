from django.urls import path
from . import views

urlpatterns = [
    path('espanoles/', views.espanoles, name='espanoles'),
]