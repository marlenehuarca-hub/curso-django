from django.shortcuts import render, redirect
from .forms import ReservaForm


def reserva(request):

    if request.method == 'POST':
        form = ReservaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('confirmacion')

    else:
        form = ReservaForm()

    return render(
        request,
        'repaso8/reserva.html',
        {'form': form}
    )


def confirmacion(request):
    return render(
        request,
        'repaso8/confirmacion.html'
    )

# Create your views here.
