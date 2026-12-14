from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50, blank=True)


    class Meta:
        verbose_name_plural = "Autores"

    def __str__(self):
        return self.nombre

class Genero(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = 'géneros'

    def __str__(self):
        return self.nombre

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)

    generos = models.ManyToManyField(
        Genero,
        blank=True,
        related_name='libros',
        )

    anio = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    disponible = models.BooleanField(default=True)
    sinopsis = models.TextField(blank=True)



    autor = models.ForeignKey(
        Autor,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='libros'
        )

    def __str__(self):
        return self.titulo

class Sugerencia(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    anio = models.PositiveIntegerField()
    email = models.EmailField(blank=True)
    comentario = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
# Create your models here.


