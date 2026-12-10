from django.http import JsonResponse
from django.shortcuts import render
from catalogo.models import Libro


def api_clasicos(request):
    libros = Libro.objects.filter(anio__lt=1900)

    datos = []

    for libro in libros:
        datos.append({
            'id': libro.id,
            'titulo': libro.titulo
        })

    return JsonResponse({'libros': datos})


def pagina(request):
    return render(request, 'repaso7/clasicos.html')

# Create your views here.
