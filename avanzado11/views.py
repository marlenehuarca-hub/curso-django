from django.contrib.auth.decorators import permission_required
from django.shortcuts import render

from catalogo.models import Sugerencia

@permission_required(
    ["catalogo.add_libro", "catalogo.view_sugerencia"],
   raise_exception=True,
   )
def panel(request):
    sugerencias = Sugerencia.objects.order_by("-fecha")
    return render(
        request,
        "avanzado11/panel.html",
        {"sugerencias": sugerencias},
    )
      
# Create your views here.
