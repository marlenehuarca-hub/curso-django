from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from catalogo.models import Libro


def pagina(request):
    pk = request.session.get('favorito')
    favorito = Libro.objects.filter(pk=pk).first()
    libros = Libro.objects.all()

    contexto = {
        'libros': libros,
        'favorito': favorito
    }

    return render(request, 'repaso12/pagina.html', contexto)


@require_POST
def elegir(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    request.session['favorito'] = libro.pk
    return redirect('repaso12')

@require_POST
def olvidar(request):
    request.session.pop('favorito', None)
    return redirect('repaso12')
# Create your views here.
