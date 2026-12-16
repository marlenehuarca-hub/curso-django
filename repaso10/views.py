from urllib import request

from django.shortcuts import render
from catalogo.models import Genero

def indice(request):
    generos = Genero.objects.prefetch_related('libros')
    return render(request, 'repaso10/indice.html', {'generos': generos})
# Create your views here.
