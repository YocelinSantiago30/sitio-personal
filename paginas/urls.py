# paginas/urls.py
from django.urls import path

from .views import (
    VistaAcercaDe,
    VistaCuadrado,
    VistaInicio,
    VistaProyectos,
    vista_saludo,
)

urlpatterns = [
    path("saludo/<str:nombre>/", vista_saludo, name="saludo"),
    path("cuadrado/<int:numero>/", VistaCuadrado.as_view(), name="cuadrado"),
    path("proyectos/", VistaProyectos.as_view(), name="proyectos"),
    path("acerca-de/", VistaAcercaDe.as_view(), name="acerca_de"),
    path("", VistaInicio.as_view(), name="inicio"),
]
