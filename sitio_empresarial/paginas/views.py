from django.shortcuts import render
from django.views.generic import TemplateView


# Create your views here.
def vista_pagina_inicio(request):
    contexto = {
        "lista_inventario": ["Articulo 1", "Articulo 2", "Articulo 3"],
        "saludo": "Gracias por su visita",
    }

    return render(request, "inicio.html", contexto)


class VistaPaginaAcercade(TemplateView):
    template_name = "acercade.html"

    def get_context_data(self, **kwargs):  # se pasa un doble puntero
        contexto = super().get_context_data(**kwargs)
        contexto["contacto_direccion"] = "Calle Principal 123"
        contexto["telefono"] = "555-555-555"
        return contexto
