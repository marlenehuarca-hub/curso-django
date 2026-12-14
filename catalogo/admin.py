from django.contrib import admin
from .models import Autor, Genero, Libro, Sugerencia

# Register your models here.

admin.site.register(Genero)
admin.site.register(Sugerencia)
admin.site.register(Autor)

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    filter_horizontal = ('generos',)