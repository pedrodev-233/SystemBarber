from django import forms
from django.utils import timezone

from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    horario = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        error_messages={
            "required": "Informe a data e o horário.",
            "invalid": "Informe uma data e horário válidos.",
        },
    )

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
