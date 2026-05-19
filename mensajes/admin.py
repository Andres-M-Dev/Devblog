from django.contrib import admin

from mensajes.models import Mensaje


@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ["remitente", "destinatario", "asunto", "fecha", "leido"]
    list_filter = ["leido"]
    search_fields = ["asunto", "remitente__username", "destinatario__username"]
