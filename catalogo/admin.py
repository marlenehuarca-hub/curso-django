from django.contrib import admin
from .models import Autor, Genero, Libro, Sugerencia

# Register your models here.
admin.site.register(Autor)
admin.site.register(Genero)


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'anio', 'precio', 'disponible')
    list_filter = ('disponible', 'autor')
    search_fields = ('titulo', 'autor__nombre')
    filter_horizontal = ('generos',)

@admin.register(Sugerencia)
class SugerenciaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'anio', 'fecha')