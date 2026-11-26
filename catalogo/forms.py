from django import forms

class SugerenciaForm(forms.Form):
    titulo = forms.CharField(label='Título', max_length=200)
    autor = forms.CharField(label='Autor', max_length=100)
    anio = forms.IntegerField(label='Año de publicación')
    email = forms.EmailField(label='Tu email (opcional)', required=False)
    comentario = forms.CharField(
        label='Comentario (opcional)',
        widget=forms.Textarea,
        required=False,
    )