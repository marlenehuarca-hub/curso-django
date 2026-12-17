from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse, JsonResponse, request
from django.views.decorators.http import require_POST
from .models import Autor, Genero, Libro, Sugerencia
from .forms import SugerenciaForm

def inicio(request):
    libros = Libro.objects.all()
    vistos = []
    for pk in reversed(request.session.get('vistos', [])):
        libro = Libro.objects.filter(pk=pk).first()
        if libro:
            vistos.append(libro)
    contexto = {'libros': libros, 'vistos': vistos}
    return render(request, 'catalogo/inicio.html', contexto)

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
    fichas = request.session.get('fichas_vistas', 0)
    vistos = request.session.get('libros_vistos', [])
    if libro.pk in vistos:
        vistos.remove(libro.pk)
    vistos.append(libro.pk)
    vistos = vistos[-5:]  
    request.session['vistos'] = vistos
    request.session['fichas_vistas'] = fichas + 1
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

@login_required
def lista_sugerencias(request):
    sugerencias = Sugerencia.objects.order_by('-fecha')
    return render(
        request,
        'catalogo/sugerencias.html',
        {'sugerencias': sugerencias},
)

def crear_cuenta(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'catalogo/crear_cuenta.html', {'form': form})

@require_POST
def borrar_vistos(request):
    request.session.pop('vistos', None)
    return redirect('inicio')

def cambiar_tema(request, tema):
    if tema in ('claro', 'oscuro'):
        request.session['tema'] = tema
    return redirect('inicio')
# Create your views here.
 

