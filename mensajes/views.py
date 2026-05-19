from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from mensajes.models import Mensaje
from mensajes.forms import MensajeForm


@login_required
def bandeja_entrada(request):
    recibidos = Mensaje.objects.filter(destinatario=request.user)
    return render(request, "mensajes/bandeja.html", {
        "mensajes": recibidos, "tipo": "entrada"
    })


@login_required
def bandeja_enviados(request):
    enviados = Mensaje.objects.filter(remitente=request.user)
    return render(request, "mensajes/bandeja.html", {
        "mensajes": enviados, "tipo": "enviados"
    })


@login_required
def ver_mensaje(request, id):
    mensaje = get_object_or_404(Mensaje, id=id)
    if mensaje.destinatario == request.user and not mensaje.leido:
        mensaje.leido = True
        mensaje.save()
    return render(request, "mensajes/ver_mensaje.html", {"mensaje": mensaje})


@login_required
def nuevo_mensaje(request):
    if request.method == "POST":
        form = MensajeForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.remitente = request.user
            msg.save()
            messages.success(request, "Mensaje enviado.")
            return redirect("bandeja_entrada")
    else:
        form = MensajeForm()
    return render(request, "mensajes/formulario_mensaje.html", {"form": form})
