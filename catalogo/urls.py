from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('libros/', views.lista_libros, name='lista_libros'),
    path('libros/<int:pk>/' , views.detalle_libro, name='detalle_libro'),
    path('libros/disponibles/', views.libros_disponibles,
         name='libros_disponibles'),
    path('sugerir/', views.sugerir, name='sugerir'),
    path('sugerir/gracias/', views.gracias, name='gracias'),
    path('api/libros/', views.api_libros, name='api_libros'),
    path('autores/', views.lista_autores, name='lista_autores'),
    path('autores/<int:pk>/', views.detalle_autor, name='detalle_autor'),
    path('generos/<int:pk>/', views.detalle_genero, name='detalle_genero'),
    path('sugerencias/', views.lista_sugerencias, name='lista_sugerencias'),
    path('vistos/borrar/', views.borrar_vistos, name='borrar_vistos'),
    path('tema/<str:tema>/', views.cambiar_tema, name='cambiar_tema'),
    path('cuenta/nueva', views.crear_cuenta, name='crear_cuenta'),
]

