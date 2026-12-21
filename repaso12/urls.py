from django.urls import path
from . import views

urlpatterns = [
    path('', views.pagina, name='repaso12'),
    path('elegir/<int:pk>/', views.elegir, name='elegir_favorito'),
    path('olvidar/', views.olvidar, name='olvidar_favorito'),
]