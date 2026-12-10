from datetime import date

from django import forms
from .models import Reserva


class ReservaForm(forms.ModelForm):

    class Meta:
        model = Reserva
        fields = ['nombre', 'titulo_libro', 'fecha']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'})
        }

    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']

        if fecha < date.today():
            raise forms.ValidationError(
                'No se permiten fechas pasadas.'
            )

        return fecha