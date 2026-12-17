from unittest.mock import patch

from django.test import SimpleTestCase
from django.urls import reverse

from .views import VistaProyectos


class PruebasPaginaInicio(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantilla_correcta(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertTemplateUsed(respuesta, "inicio.html")

    def test_contenido_plantilla(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertContains(respuesta, "<h1>Página de inicio</h1>")


class PruebasPaginaAcercaDe(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/acerca-de/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse("acerca_de"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantilla_correcta(self):
        respuesta = self.client.get(reverse("acerca_de"))
        self.assertTemplateUsed(respuesta, "acerca_de.html")

    def test_contenido_plantilla(self):
        respuesta = self.client.get(reverse("acerca_de"))
        self.assertContains(respuesta, "Me llamo Yocelin Vanessa Gonzalez Santiago")


class PruebasPaginaSaludo(SimpleTestCase):
    def test_saludo_con_nombre(self):
        respuesta = self.client.get(reverse("saludo", args=["luis"]))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "¡Hola, Luis!")


class PruebasPaginaProyectos(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/proyectos/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse("proyectos"))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantilla_correcta(self):
        respuesta = self.client.get(reverse("proyectos"))
        self.assertTemplateUsed(respuesta, "proyectos.html")
        self.assertTemplateUsed(respuesta, "base.html")

    def test_contenido_plantilla(self):
        respuesta = self.client.get(reverse("proyectos"))
        self.assertContains(respuesta, "<h1>Mis proyectos</h1>")
        self.assertContains(respuesta, "Tablero de mensajes")

    def test_lista_vacia_muestra_mensaje(self):
        with patch.object(
            VistaProyectos,
            "get_context_data",
            lambda self, **kwargs: {"proyectos": []},
        ):
            respuesta = self.client.get(reverse("proyectos"))
        self.assertContains(respuesta, "Todavía no tengo proyectos.")


class PruebasPaginaCuadrado(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/cuadrado/7/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse("cuadrado", args=[7]))
        self.assertEqual(respuesta.status_code, 200)

    def test_plantilla_correcta(self):
        respuesta = self.client.get(reverse("cuadrado", args=[7]))
        self.assertTemplateUsed(respuesta, "cuadrado.html")

    def test_calcula_el_cuadrado(self):
        respuesta = self.client.get(reverse("cuadrado", args=[7]))
        self.assertContains(respuesta, "El cuadrado de 7 es 49")

    def test_texto_en_lugar_de_numero_da_404(self):
        respuesta = self.client.get("/cuadrado/abc/")
        self.assertEqual(respuesta.status_code, 404)


class PruebasMenu(SimpleTestCase):
    def test_menu_tiene_enlaces_con_url(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertContains(respuesta, f'href="{reverse("acerca_de")}"')
        self.assertContains(respuesta, f'href="{reverse("proyectos")}"')
        self.assertContains(respuesta, f'href="{reverse("cuadrado", args=[7])}"')
