from django.contrib import admin

from .models import Agendamento


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ("nome", "telefone", "servico", "horario")
    list_filter = ("servico", "horario")
    search_fields = ("nome", "telefone")
