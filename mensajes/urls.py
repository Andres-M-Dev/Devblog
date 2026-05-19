from django.urls import path

from mensajes.views import bandeja_entrada, bandeja_enviados, ver_mensaje, nuevo_mensaje

urlpatterns = [
    path("", bandeja_entrada, name="bandeja_entrada"),
    path("enviados/", bandeja_enviados, name="bandeja_enviados"),
    path("<int:id>/", ver_mensaje, name="ver_mensaje"),
    path("nuevo/", nuevo_mensaje, name="nuevo_mensaje"),
]
