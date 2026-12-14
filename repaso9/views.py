from django.shortcuts import render
from catalogo.models import Autor

def espanoles(request):
    autores = Autor.objects.filter(nacionalidad='española')
    return render(request, 'repaso9/espanoles.html', {'autores': autores})
# Create your views here.
