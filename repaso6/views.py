from django.shortcuts import render
from catalogo.models import Libro

def disponibles(request):
    libros = Libro.objects.filter(disponible=True).order_by('titulo')

    return render(
        request,
        'repaso6/disponibles.html',
        {'libros': libros}
    )

# Create your views here.
