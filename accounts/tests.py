from django.test import TestCase
from django.urls import reverse

from .models import User

PASSWORD = "StrongPass!2026"

class AuthFlowTests(TestCase):
    def setUp(self):
        # Runs before every test: a fresh user in a temporary database
        self.user = User.objects.create_user(
            username="ana", email="ana@example.com", password=PASSWORD
        )

    def test_register_creates_user(self):
        response = self.client.post(reverse("register"), {
            "username": "luis",
            "email": "luis@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        })
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(User.objects.filter(username="luis").exists())

    def test_register_rejects_duplicate_email_ignoring_case(self):
        response = self.client.post(reverse("register"), {
            "username": "other",
            "email": "ANA@example.com",
            "password1": PASSWORD,
            "password2": PASSWORD,
        })
        # 200 means the form was shown again with errors
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="other").exists())

    def test_login_with_username(self):
        response = self.client.post(
            reverse("login"), {"username": "ana", "password": PASSWORD}
        )
        self.assertRedirects(response, reverse("home"))

    def test_home_requires_login(self):
        response = self.client.get(reverse("home"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('home')}")