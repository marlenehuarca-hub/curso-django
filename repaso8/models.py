from django.db import models


class Reserva(models.Model):
    nombre = models.CharField(max_length=100)
    titulo_libro = models.CharField(max_length=200)
    fecha = models.DateField()

    def __str__(self):
        return f"{self.nombre} - {self.titulo_libro}"
# Create your models here.
