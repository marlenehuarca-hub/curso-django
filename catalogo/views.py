from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse, JsonResponse
from .datos import LIBROS
from .forms import SugerenciaForm
from .models import Autor, Genero, Libro

def inicio(request):
    libros = Libro.objects.all()
    return render(request, 'catalogo/inicio.html', {'libros': libros})

def lista_libros(request):
    libros = Libro.objects.select_related('autor')
    libros = libros.prefetch_related('generos')
    genero = request.GET.get('genero')
    if genero and genero.isdigit():
        libros = libros.filter(generos__pk=genero)
    return render(request, 'catalogo/lista_libros.html',{'libros': libros})

def libros_disponibles(request):
    return render(request, 'catalogo/lista_libros.html', {'libros': LIBROS})

def sugerir(request):
    if request.method == 'POST':
        form = SugerenciaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gracias')
        
            # Aquí puedes procesar los datos del formulario, por ejemplo, guardarlos en la base de datosreturn redirect('inicio')  # Redirige a la página de inicio después de enviar el formulario
    else:
        form = SugerenciaForm()

    return render(request, 'catalogo/sugerir.html', {'form': form})

def gracias(request):
    return render(request, 'catalogo/gracias.html')

def detalle_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    return render(
        request,
        'catalogo/detalle_libro.html',
        {'libro': libro},
    )


def api_libros(request):
    q = request.GET.get('q', '')
    libros = Libro.objects.filter(titulo__icontains=q)
    datos = []
    for libro in libros:
        datos.append({
         'id': libro.id,
         'titulo': libro.titulo,
         'anio': libro.anio,
         'precio': float(libro.precio),
         'disponible': libro.disponible,
        })
    return JsonResponse({'libros': datos})

def lista_autores(request):
    autores = Autor.objects.all()
    return render(
        request,
        'catalogo/autores.html',
        {'autores': autores},
        )

def detalle_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    return render(
        request,
        'catalogo/detalle_autor.html',
        {'autor': autor},
    )

def detalle_genero(request, pk):
    genero = get_object_or_404(Genero, pk=pk)
    return render(
        request,
        'catalogo/detalle_genero.html',
        {'genero': genero},
    )

# Create your views here.
 

