from django.shortcuts import render
from django.http import HttpResponse
from .datos import LIBROS

def inicio(request):
    return HttpResponse(f"Biblioteca - {len(LIBROS)} libros en el catalogo")

def lista_libros(request):
    texto = "<h1>Catálogo</h1><ul>"
    for libro in LIBROS:
        texto += f"<li>{libro['titulo']}</li>"
    texto += "</ul>"
    return HttpResponse(texto)

def libros_disponibles(request):
    texto = "<h1>Libros disponibles</h1><ul>"
    for libro in LIBROS:
        if libro['disponible']:
            texto += f"<li>{libro['titulo']}</li>"
    texto += "</ul>"
    return HttpResponse(texto)
# Create your views here.
