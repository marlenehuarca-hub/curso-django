from django.urls import path
from . import views

urlpatterns = [
    path('clasicos/', views.pagina, name='pagina'),
    path('api/clasicos/', views.api_clasicos, name='api_clasicos'),
]