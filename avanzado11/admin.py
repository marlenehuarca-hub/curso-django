from django.contrib import admin

from catalogo.models import Autor, Libro

admin.site.unregister(Autor)


class LibroInline(admin.TabularInline):
    model = Libro
    extra = 1


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    inlines = [LibroInline]

# Register your models here.
