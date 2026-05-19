from django.contrib import admin

from blog.models import Categoria, Post


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nombre", "descripcion"]
    search_fields = ["nombre"]


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["titulo", "categoria", "publicado", "fecha_publicacion"]
    list_filter = ["publicado", "categoria"]
    search_fields = ["titulo", "contenido"]
