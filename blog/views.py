from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from blog.models import Categoria, Post
from blog.forms import CategoriaForm, PostForm, BusquedaForm


# ── Home ───
def inicio(request):
    posts = Post.objects.filter(publicado=True)[:6]
    return render(request, "blog/inicio.html", {
        "posts": posts,
        "total_posts": Post.objects.filter(publicado=True).count(),
        "total_categorias": Categoria.objects.count(),
    })


# ── About ───
def about(request):
    return render(request, "blog/about.html")


# ── Búsqueda ──
def buscar(request):
    form = BusquedaForm(request.GET or None)
    resultados = []
    query = ""
    if form.is_valid():
        query = form.cleaned_data["query"]
        resultados = (
            Post.objects.filter(publicado=True, titulo__icontains=query) |
            Post.objects.filter(publicado=True, contenido__icontains=query)
        ).distinct()
    return render(request, "blog/buscar.html", {
        "form": form, "resultados": resultados, "query": query,
    })


# ── Posts — CBV 
class ListaPosts(View):
    def get(self, request):
        posts = Post.objects.filter(publicado=True)
        return render(request, "blog/lista_posts.html", {"posts": posts})


class DetallePost(View):
    def get(self, request, id):
        post = get_object_or_404(Post, id=id, publicado=True)
        return render(request, "blog/detalle_post.html", {"post": post})


class CrearPost(LoginRequiredMixin, View):
    def get(self, request):
        form = PostForm()
        return render(request, "blog/formulario_post.html", {"form": form})

    def post(self, request):
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            nuevo_post = form.save(commit=False)
            nuevo_post.autor = request.user
            nuevo_post.save()
            messages.success(request, "Post creado exitosamente.")
            return redirect("lista_posts")
        return render(request, "blog/formulario_post.html", {"form": form})


# ── Editar / Eliminar se requiere login
@login_required
def editar_post(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post actualizado.")
            return redirect("lista_posts")
    else:
        form = PostForm(instance=post)
    return render(request, "blog/formulario_post.html", {"form": form, "editando": True})


@login_required
def eliminar_post(request, id):
    post = get_object_or_404(Post, id=id)
    post.delete()
    messages.success(request, f'Post "{post.titulo}" eliminado.')
    return redirect("lista_posts")


# ── Categorías (solo logueado) ──
@login_required
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, "blog/lista_categorias.html", {"categorias": categorias})


@login_required
def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría creada.")
            return redirect("lista_categorias")
    else:
        form = CategoriaForm()
    return render(request, "blog/formulario_categoria.html", {"form": form})


@login_required
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría actualizada.")
            return redirect("lista_categorias")
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, "blog/formulario_categoria.html", {"form": form, "editando": True})


@login_required
def eliminar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    categoria.delete()
    messages.success(request, f'Categoría "{categoria.nombre}" eliminada.')
    return redirect("lista_categorias")
