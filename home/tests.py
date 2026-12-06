from datetime import datetime

from django.contrib.auth import get_user_model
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


class SuperuserDashboardTests(TestCase):
    def setUp(self):
        self.url = reverse("superuser_dashboard")
        self.superuser = get_user_model().objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="test-password",
        )

    def test_dashboard_requires_superuser_access(self):
        response = self.client.get(self.url)
        self.assertRedirects(
            response,
            f"{reverse('admin:login')}?next={self.url}",
        )

        user = get_user_model().objects.create_user(
            username="cliente",
            password="test-password",
        )
        self.client.force_login(user)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 403)

    def test_dashboard_groups_services_by_service_date_and_shows_details(self):
        self.client.force_login(self.superuser)
        Agendamento.objects.create(
            nome="Ana Cliente",
            telefone="(81) 99999-0001",
            servico="corte_barba",
            horario=timezone.make_aware(datetime(2030, 1, 16, 11, 0)),
        )
        Agendamento.objects.create(
            nome="Bruno Cliente",
            telefone="(81) 99999-0002",
            servico="corte_masculino",
            horario=timezone.make_aware(datetime(2030, 1, 15, 9, 30)),
        )
        Agendamento.objects.create(
            nome="Caio Cliente",
            telefone="(81) 99999-0003",
            servico="corte_degrade",
            horario=timezone.make_aware(datetime(2030, 1, 15, 10, 0)),
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "15/01/2030")
        self.assertContains(response, "16/01/2030")
        self.assertContains(response, "Bruno Cliente")
        self.assertContains(response, "(81) 99999-0002")
        self.assertContains(response, "Corte masculino")
        self.assertContains(response, "Corte Degradê")
        self.assertContains(response, "Corte + Barba")
        self.assertEqual(response.context["total_agendamentos"], 3)
        dias = response.context["dias"]
        self.assertEqual([dia["data"].day for dia in dias], [15, 16])
        self.assertEqual(
            [agendamento.nome for agendamento in dias[0]["agendamentos"]],
            ["Bruno Cliente", "Caio Cliente"],
        )

    def test_dashboard_shows_empty_state(self):
        self.client.force_login(self.superuser)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Nenhum serviço agendado")
