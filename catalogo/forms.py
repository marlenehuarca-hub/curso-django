from datetime import date

from django import forms
from.models import Libro, Sugerencia

class SugerenciaForm(forms.ModelForm):
    confirmar_email = forms.EmailField(
        label='Repite tu email',
        required=False,
    )

    class Meta:
        model = Sugerencia
        fields = [
            'titulo', 'autor', 'anio', 'email',
            'confirmar_email', 'comentario'   
        ]
        labels = {
            'titulo': 'Título',
            'autor': 'Autor',
            'anio': 'Año de publicación',
            'email': 'Tu email (opcional)',
            'comentario': 'Comentario (opcional)',
        }

    def clean_anio(self):
        anio = self.cleaned_data.get('anio')
        if anio > date.today().year:
            raise forms.ValidationError(
                'El año no puede ser posterior al actual.'
            )
        return anio

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        confirmar_email = cleaned_data.get('confirmar_email')
        if email and email != confirmar_email:
            raise forms.ValidationError('Los dos emails no coinciden.')
        return cleaned_data

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo')
        if Libro.objects.filter(titulo=titulo).exists():
            raise forms.ValidationError('Ese libro ya no está en el catálogo.')
        return titulo