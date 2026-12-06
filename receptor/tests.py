from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class BarberLoginTests(TestCase):
    def setUp(self):
        self.url = reverse("login_barber")
        get_user_model().objects.create_user(
            username="barbeiro",
            password="senha-segura-123",
            is_staff=True,
        )

    def test_get_displays_login_form(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')
        self.assertContains(response, "ÁREA DO BARBEIRO")

    def test_valid_credentials_authenticate_and_redirect(self):
        response = self.client.post(
            self.url,
            {"username": "barbeiro", "password": "senha-segura-123"},
        )

        self.assertRedirects(
            response,
            reverse("admin:index"),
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
            "Não foi possível entrar. Confira seu usuário e sua senha.",
        )
        self.assertNotIn("_auth_user_id", self.client.session)
