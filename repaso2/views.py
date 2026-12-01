from django.http import HttpResponse

def acerca(request):
    return HttpResponse("La Biblioteca del ibros es un lugardonde podemos encontrar una gran variedad de linros de diferentes géneros y autores")

def horario(request):
    return HttpResponse("Nuestro horario de atención es de lunes a viernes de 9:00 a 18:00 horas, y los sábados de 10:00 a 14:00 horas. Los domingos permanecemos cerrados.")
# Create your views here.
