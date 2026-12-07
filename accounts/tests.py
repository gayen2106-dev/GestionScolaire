from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AuthTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User.objects.create_user("enseignant", password="mot-de-passe-de-test-123")

    def test_wrong_password_shows_error(self):
        response = self.client.post(
            reverse("accounts:login"), {"username": "enseignant", "password": "faux"}
        )
        self.assertContains(response, "Identifiants incorrects.")

    def test_login_then_logout(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "enseignant", "password": "mot-de-passe-de-test-123"},
        )
        self.assertRedirects(response, reverse("pages:home"), fetch_redirect_response=False)
        self.assertEqual(self.client.post(reverse("accounts:logout")).status_code, 302)
        self.assertEqual(self.client.get(reverse("pages:home")).status_code, 302)

    def test_logout_with_get_is_refused(self):
        self.assertEqual(self.client.get(reverse("accounts:logout")).status_code, 405)
