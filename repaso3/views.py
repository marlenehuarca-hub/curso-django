from django.shortcuts import redirect, render
from .forms import RepasoForm

def repaso(request):
    if request.method == 'POST':
        form = RepasoForm(request.POST)
        if form.is_valid():
            
            return redirect('repaso3_gracias')  # Redirige a una página de agradecimiento
    else:
        form = RepasoForm()
    
    return render(request, 'repaso3/formulario.html', {'form': form})

def gracias(request):
    return render(request, 'repaso3/gracias.html')
# Create your views here.
