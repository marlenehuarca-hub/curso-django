from django.db import models

from catalogo.models import Libro

class ListaLectura(models.Model):
    nombre = models.CharField(max_length=100)
    libros = models.ManyToManyField(
        Libro,
        through="Entrada",
        related_name="listas",
    )

    def __str__(self):
        return self.nombre

    
class Entrada(models.Model):
    lista = models.ForeignKey(ListaLectura, on_delete=models.CASCADE)
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField()
    fecha_alta = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["posicion"]

    def __str__(self):
        return f"{self.posicion}. {self.libro}"
# Create your models here.
