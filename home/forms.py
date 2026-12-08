from django import forms
from django.utils import timezone

from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ["nome", "telefone", "servico", "horario"]
        error_messages = {
            "nome": {"required": "Informe seu nome."},
            "telefone": {"required": "Informe seu telefone."},
            "servico": {
                "required": "Selecione um serviço.",
                "invalid_choice": "Selecione um serviço válido.",
            },
        }

    def clean_horario(self):
        horario = self.cleaned_data["horario"]
        if timezone.is_naive(horario):
            return timezone.make_aware(horario, timezone.get_current_timezone())
        return horario
