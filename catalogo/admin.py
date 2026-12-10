from django.contrib import admin
from.models import Autor, Sugerencia
from .models import Libro
from .models import Autor

# Register your models here.

admin.site.register(Libro)
admin.site.register(Sugerencia)
admin.site.register(Autor)