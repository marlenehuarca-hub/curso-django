from django.urls import path
from .views import indice

urlpatterns = [
    path('generos/', indice, name='indice_generos'),
]