from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField


class Categoria(models.Model):
    nombre = models.CharField(max_length=80)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]


class Post(models.Model):
    titulo = models.CharField(max_length=200)
    resumen = models.CharField(max_length=300, blank=True)
    contenido = RichTextField()
    imagen = models.ImageField(upload_to="posts/", blank=True, null=True)
    fecha_publicacion = models.DateField(auto_now_add=True)
    autor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    categoria = models.ForeignKey(
        Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name="posts"
    )
    publicado = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
        ordering = ["-fecha_publicacion"]
