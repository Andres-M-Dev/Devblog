from django import forms
from ckeditor.widgets import CKEditorWidget

from blog.models import Categoria, Post


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion"]


class PostForm(forms.ModelForm):
    contenido = forms.CharField(widget=CKEditorWidget())

    class Meta:
        model = Post
        fields = ["titulo", "resumen", "contenido", "imagen", "categoria", "publicado"]


class BusquedaForm(forms.Form):
    query = forms.CharField(label="Buscar", max_length=200)
