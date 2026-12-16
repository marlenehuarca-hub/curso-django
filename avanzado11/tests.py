from django.contrib.auth.models import Permission, User
from django.test import TestCase
from django.urls import reverse
from catalogo.models import Libro


class CatalogoTests(TestCase):
    def setUp(self):
        self.libro = Libro.objects.create(
            titulo="Libro de prueba",
            anio=2000,
            precio="9.90",
        )

    def test_inicio_da_200(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)

    def test_lista_muestra_el_libro(self):
        respuesta = self.client.get(reverse("lista_libros"))
        self.assertContains(respuesta, "Libro de prueba")

    def test_detalle_da_200(self):
        url = reverse("detalle_libro", args=[self.libro.pk])
        respuesta = self.client.get(url)
        self.assertEqual(respuesta.status_code, 200)

    def test_detalle_inexistente_da_404(self):
        url = reverse("detalle_libro", args=[9999])
        respuesta = self.client.get(url)
        self.assertEqual(respuesta.status_code, 404)

    def test_sugerencias_sin_sesion_va_al_login(self):
        respuesta = self.client.get(reverse("lista_sugerencias"))
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("/login/", respuesta.url)


class PanelTests(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="probador",
            password="ClaveProbador#2026",
        )
        self.client.login(
            username="probador",
            password="ClaveProbador#2026",
        )

    def test_sin_permisos_da_403(self):
        respuesta = self.client.get(reverse("avanzado11_panel"))
        self.assertEqual(respuesta.status_code, 403)

    def test_con_permisos_da_200(self):
        for codigo in ["add_libro", "view_sugerencia"]:
            permiso = Permission.objects.get(codename=codigo)
            self.usuario.user_permissions.add(permiso)
        respuesta = self.client.get(reverse("avanzado11_panel"))
        self.assertEqual(respuesta.status_code, 200)
# Create your tests here.
