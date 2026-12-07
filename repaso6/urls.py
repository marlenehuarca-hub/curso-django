from django.urls import path
from . import views

urlpatterns = [
    path('disponibles/', views.disponibles, name='disponibles'),
]