from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from home.models import Agendamento


class BarberLoginTests(TestCase):
    def setUp(self):
        self.url = reverse("login_barber")
        get_user_model().objects.create_superuser(
            username="barbeiro",
            email="barbeiro@example.com",
            password="senha-segura-123",
        )

    def test_get_displays_login_form(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')
        self.assertContains(response, "PAINEL DO SUPERUSER")

    def test_valid_credentials_authenticate_and_redirect(self):
        response = self.client.post(
            self.url,
            {"username": "barbeiro", "password": "senha-segura-123"},
        )

        self.assertRedirects(
            response,
            reverse("superuser_dashboard"),
            fetch_redirect_response=False,
        )
        self.assertIn("_auth_user_id", self.client.session)

    def test_invalid_credentials_show_error_without_authenticating(self):
        response = self.client.post(
            self.url,
            {"username": "barbeiro", "password": "incorreta"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Não foi possível entrar. Verifique suas credenciais e permissões.",
        )
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_regular_staff_user_cannot_enter_superuser_panel(self):
        get_user_model().objects.create_user(
            username="funcionario",
            password="senha-segura-123",
            is_staff=True,
        )

        response = self.client.post(
            self.url,
            {"username": "funcionario", "password": "senha-segura-123"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Verifique suas credenciais e permissões.")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_dashboard_displays_saved_appointments(self):
        self.client.force_login(get_user_model().objects.get(username="barbeiro"))
        Agendamento.objects.create(
            nome="Ana Cliente",
            telefone="81999999999",
            servico="corte_masculino",
            horario="2027-01-15T10:30:00-03:00",
        )

        response = self.client.get(reverse("superuser_dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ana Cliente")
        self.assertContains(response, "Corte masculino")
        self.assertContains(response, "REALIZADO")
        self.assertContains(response, 'id="total-count">1</span>')

    def test_realizado_button_deletes_only_selected_appointment(self):
        self.client.force_login(get_user_model().objects.get(username="barbeiro"))
        realizado = Agendamento.objects.create(
            nome="Ana Cliente",
            telefone="81999999999",
            servico="corte_masculino",
            horario="2027-01-15T10:30:00-03:00",
        )
        pendente = Agendamento.objects.create(
            nome="Bruno Cliente",
            telefone="81888888888",
            servico="corte_degrade",
            horario="2027-01-15T11:30:00-03:00",
        )

        response = self.client.post(
            reverse("agendamento_realizado", args=[realizado.pk]),
        )

        self.assertRedirects(response, reverse("superuser_dashboard"))
        self.assertFalse(Agendamento.objects.filter(pk=realizado.pk).exists())
        self.assertTrue(Agendamento.objects.filter(pk=pendente.pk).exists())

    def test_realizado_action_rejects_get_requests(self):
        self.client.force_login(get_user_model().objects.get(username="barbeiro"))
        agendamento = Agendamento.objects.create(
            nome="Ana Cliente",
            telefone="81999999999",
            servico="corte_masculino",
            horario="2027-01-15T10:30:00-03:00",
        )

        response = self.client.get(
            reverse("agendamento_realizado", args=[agendamento.pk]),
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Agendamento.objects.filter(pk=agendamento.pk).exists())

    def test_regular_user_cannot_mark_appointment_as_realizado(self):
        user = get_user_model().objects.create_user(
            username="funcionario",
            password="senha-segura-123",
        )
        self.client.force_login(user)
        agendamento = Agendamento.objects.create(
            nome="Ana Cliente",
            telefone="81999999999",
            servico="corte_masculino",
            horario="2027-01-15T10:30:00-03:00",
        )

        response = self.client.post(
            reverse("agendamento_realizado", args=[agendamento.pk]),
        )

        self.assertRedirects(response, reverse("login_barber"))
        self.assertTrue(Agendamento.objects.filter(pk=agendamento.pk).exists())
