# paginas/views.py
from django.shortcuts import render
from django.views.generic import TemplateView


class VistaInicio(TemplateView):
    template_name = "inicio.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["habilidades"] = ["Python", "Django", "Git"]
        contexto["mensaje"] = "GRACIAS por VISITAR mi sitio."
        return contexto


class VistaAcercaDe(TemplateView):
    template_name = "acerca_de.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre"] = "Yocelin Vanessa Gonzalez Santiago"
        contexto["edad"] = 22
        return contexto


class VistaProyectos(TemplateView):
    template_name = "proyectos.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["proyectos"] = [
            "Sitio personal con Django",
            "Tablero de mensajes",
            "Blog con cuentas de usuario",
        ]
        return contexto


class VistaCuadrado(TemplateView):
    template_name = "cuadrado.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        numero = kwargs["numero"]
        contexto["numero"] = numero
        contexto["cuadrado"] = numero * numero
        return contexto


def vista_saludo(request, nombre):
    return render(request, "saludo.html", {"nombre": nombre})
