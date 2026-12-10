from django.urls import path
from . import views

urlpatterns = [
    path('', views.reserva, name='reserva'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
]