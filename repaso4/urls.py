from django.urls import path
from . import views

urlpatterns = [
path('clasicos/', views.clasicos, name='clasicos'),
]