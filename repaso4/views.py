from django.shortcuts import render
from catalogo.datos import LIBROS

def clasicos(request):
    clasicos = []
    for libro in LIBROS:
        if libro["anio"] < 1990:
            clasicos.append(libro)
    return render(request, 'repaso4/clasicos.html', {'libros': clasicos})

# Create your views here.
