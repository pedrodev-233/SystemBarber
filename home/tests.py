from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Agendamento


class AgendamentoTests(TestCase):
    def test_valid_booking_is_saved(self):
        response = self.client.post(
            reverse("agendar"),
            {
                "nome": "Ana Cliente",
                "telefone": "81999999999",
                "servico": "corte_masculino",
                "horario": "2027-01-15T10:30",
            },
        )

        self.assertRedirects(response, reverse("agendar"))
        agendamento = Agendamento.objects.get()
        self.assertEqual(agendamento.nome, "Ana Cliente")
        self.assertEqual(agendamento.servico, "corte_masculino")
        self.assertEqual(
            timezone.localtime(agendamento.horario).strftime("%Y-%m-%d %H:%M"),
            "2027-01-15 10:30",
        )

    def test_invalid_booking_is_not_saved(self):
        response = self.client.post(
            reverse("agendar"),
            {
                "nome": "Ana Cliente",
                "telefone": "81999999999",
                "servico": "servico-inexistente",
                "horario": "data-invalida",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Agendamento.objects.count(), 0)
        self.assertContains(response, "Selecione um serviço válido.")
        self.assertContains(response, "Informe uma data e horário válidos.")