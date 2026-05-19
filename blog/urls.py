from django.urls import path

from blog.views import (
    inicio, about, buscar,
    ListaPosts, DetallePost, CrearPost,
    editar_post, eliminar_post,
    lista_categorias, crear_categoria, editar_categoria, eliminar_categoria,
)

urlpatterns = [
    # Home y About
    path("", inicio, name="inicio"),
    path("about/", about, name="about"),
    path("buscar/", buscar, name="buscar"),

    # Pages (posts)
    path("pages/", ListaPosts.as_view(), name="lista_posts"),
    path("pages/<int:id>/", DetallePost.as_view(), name="detalle_post"),
    path("pages/nuevo/", CrearPost.as_view(), name="crear_post"),
    path("pages/editar/<int:id>/", editar_post, name="editar_post"),
    path("pages/eliminar/<int:id>/", eliminar_post, name="eliminar_post"),

    # Categorías
    path("categorias/", lista_categorias, name="lista_categorias"),
    path("categorias/nueva/", crear_categoria, name="crear_categoria"),
    path("categorias/editar/<int:id>/", editar_categoria, name="editar_categoria"),
    path("categorias/eliminar/<int:id>/", eliminar_categoria, name="eliminar_categoria"),
]
