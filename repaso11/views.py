from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from catalogo.models import Sugerencia


@login_required
def mi_zona(request):
    total = Sugerencia.objects.count()
    return render(request, 'repaso11/mi_zona.html', {'total': total})