from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm

from accounts.models import Perfil
from accounts.forms import RegistroForm, EditarUsuarioForm, EditarPerfilForm


def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            Perfil.objects.create(user=user)
            login(request, user)
            messages.success(request, f"Bienvenido, {user.username}!")
            return redirect("inicio")
    else:
        form = RegistroForm()
    return render(request, "accounts/registro.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenido de nuevo, {user.username}!")
            return redirect("inicio")
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.success(request, "Sesión cerrada.")
    return redirect("inicio")


@login_required
def perfil(request):
    perfil_obj, _ = Perfil.objects.get_or_create(user=request.user)
    return render(request, "accounts/perfil.html", {"perfil": perfil_obj})


@login_required
def editar_perfil(request):
    perfil_obj, _ = Perfil.objects.get_or_create(user=request.user)
    if request.method == "POST":
        user_form = EditarUsuarioForm(request.POST, instance=request.user)
        perfil_form = EditarPerfilForm(request.POST, request.FILES, instance=perfil_obj)
        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            messages.success(request, "Perfil actualizado.")
            return redirect("perfil")
    else:
        user_form = EditarUsuarioForm(instance=request.user)
        perfil_form = EditarPerfilForm(instance=perfil_obj)
    return render(request, "accounts/editar_perfil.html", {
        "user_form": user_form,
        "perfil_form": perfil_form,
    })


@login_required
def cambiar_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)
            messages.success(request, "Contraseña cambiada correctamente.")
            return redirect("perfil")
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, "accounts/cambiar_password.html", {"form": form})
