from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Agendamento


class AgendamentoTests(TestCase):
    def test_get_displays_booking_form(self):
        response = self.client.get(reverse("agendar"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="nome"')
        self.assertContains(response, 'name="telefone"')
        self.assertContains(response, 'name="servico"')
        self.assertContains(response, 'name="horario"')

    def test_valid_submission_is_saved(self):
        response = self.client.post(
            reverse("agendar"),
            {
                "nome": "João da Silva",
                "telefone": "(81) 99999-0000",
                "servico": "corte_masculino",
                "horario": "2030-01-15T10:30",
            },
        )

        self.assertRedirects(response, reverse("agendar"))
        self.assertEqual(Agendamento.objects.count(), 1)
        agendamento = Agendamento.objects.get()
        self.assertEqual(agendamento.nome, "João da Silva")
        self.assertEqual(agendamento.servico, "corte_masculino")
        horario_local = timezone.localtime(agendamento.horario)
        self.assertEqual(horario_local.hour, 10)
        self.assertEqual(horario_local.minute, 30)

    def test_invalid_service_is_not_saved(self):
        response = self.client.post(
            reverse("agendar"),
            {
                "nome": "João da Silva",
                "telefone": "(81) 99999-0000",
                "servico": "servico-inexistente",
                "horario": "2030-01-15T10:30",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Agendamento.objects.count(), 0)
        self.assertIn("servico", response.context["erros"])

    def test_invalid_datetime_is_not_saved(self):
        response = self.client.post(
            reverse("agendar"),
            {
                "nome": "João da Silva",
                "telefone": "(81) 99999-0000",
                "servico": "corte_masculino",
                "horario": "data-invalida",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Agendamento.objects.count(), 0)
        self.assertIn("horario", response.context["erros"])
