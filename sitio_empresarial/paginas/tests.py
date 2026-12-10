from django.test import SimpleTestCase
from django.urls import reverse


# Create your tests here.
class PruebasPaginaInicio(SimpleTestCase):

    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertEqual(respuesta.status_code, 200)

    def test_nombre_template_correcto(self):
        respuesta = self.client.get("inicio")
        self.assertTemplateUsed(respuesta, "inicio.html")

    def test_contenido_template(self):
        respuesta = self.client.get(reverse("inicio"))
        self.assertContains(respuesta, "<h1>Pagina de la Empresa<h1>")


class PruebasPaginaAcercade(SimpleTestCase):

    def test_url_existe_en_ubicacion_correcta(self):
        respuesta = self.client.get("/acercade/")
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):  # viene siendo como def de inicio
        respuesta = self.client.get(reverse("acercade"))
        self.assertEqual(respuesta.status_code, 200)

        def test_nombre_template_correcto(self):
            respuesta = self.client.get(reverse("acercade"))
            self.assertTemplateUsed(respuesta, "acercade.html")

    def test_nombre_template_correcto(self):
        respuesta = self.client.get(reverse("acercade"))
        self.assertContains(respuesta, "<h1>Pagina de la Empresa<h1>")
