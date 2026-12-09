# paginas/views.py
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView  # nuevo


def vista_inicio(request):
    return HttpResponse("Hello, World!")


def vista_acerca_de(request):
    return HttpResponse("Esta es la pagina Acerca de.")


def vista_inicio(request):
    contexto = {
        "habilidades": ["Python", "Django", "Git"],
        "mensaje": "GRACIAS por VISITAR mi sitio.",
    }
    return render(request, "inicio.html", contexto)


def vista_acerca_de(request):  # nuevo
    contexto = {
        "nombre": "Yocelin Vanessa Gonzalez Santiago",
        "edad": 22,
    }
    return render(request, "acerca_de.html", contexto)


class VistaAcercaDe(TemplateView):  # nuevo
    template_name = "acerca_de.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre"] = "Yocelin Vanessa Gonzalez Santiago"
        contexto["edad"] = 22
        return contexto


def vista_saludo(request, nombre):  # nuevo
    return render(request, "saludo.html", {"nombre": nombre})
