from django.urls import path
from .views import vista_pagina_inicio, VistaPaginaAcercade

urlpatterns = [
    path("", vista_pagina_inicio, name="inicio"),
    path(
        "acercade/", VistaPaginaAcercade.as_view(), name="acercade"
    ),  # es necesario porque lo que recibe la ruta es una vista
]
