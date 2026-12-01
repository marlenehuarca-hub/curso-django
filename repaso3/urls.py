from django.urls import path
from .import views

urlpatterns = [
    path('', views.repaso, name='repaso3'),
    path('gracias/', views.gracias, name='repaso3_gracias')
]