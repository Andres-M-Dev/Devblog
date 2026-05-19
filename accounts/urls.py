from django.urls import path

from accounts.views import (
    registro, login_view, logout_view,
    perfil, editar_perfil, cambiar_password,
)

urlpatterns = [
    path("registro/", registro, name="registro"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("perfil/", perfil, name="perfil"),
    path("perfil/editar/", editar_perfil, name="editar_perfil"),
    path("perfil/password/", cambiar_password, name="cambiar_password"),
]
