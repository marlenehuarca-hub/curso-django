from django.shortcuts import redirect, render
from django.http import HttpResponse
from .datos import LIBROS
from .forms import SugerenciaForm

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

def sugerir(request):
    if request.method == 'POST':
        form = SugerenciaForm(request.POST)
        if form.is_valid():
            return redirect('gracias')
        
            # Aquí puedes procesar los datos del formulario, por ejemplo, guardarlos en la base de datosreturn redirect('inicio')  # Redirige a la página de inicio después de enviar el formulario
    else:
        form = SugerenciaForm()

    return render(request, 'catalogo/sugerir.html', {'form': form})

def gracias(request):
    return render(request, 'catalogo/gracias.html')
# Create your views here.
 