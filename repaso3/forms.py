from django import forms

class RepasoForm(forms.Form):
    nombre = forms.CharField(label='Nombre', max_length=100)
    comentario = forms.CharField(
        label='Comentario',
        widget=forms.Textarea
        )
