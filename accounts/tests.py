from django.contrib.auth.models import User
from django.test import TestCase, Client
from django.urls import reverse

from accounts.models import UserProfile


class AccountAuthTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.username = "testfintech"
        self.password = "Secur3P@ssw0rd123"
        self.user = User.objects.create_user(
            username=self.username,
            email="testfintech@example.com",
            password=self.password,
            first_name="Rohan",
            last_name="Sharma",
        )

    def test_signup_page_renders(self):
        resp = self.client.get(reverse("signup"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "REGISTER")

    def test_login_page_renders(self):
        resp = self.client.get(reverse("login"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "LOGIN")

    def test_login_successful(self):
        resp = self.client.post(
            reverse("login"),
            {"username": self.username, "password": self.password},
            follow=True,
        )
        self.assertTrue(resp.context["user"].is_authenticated)

    def test_login_invalid_credentials(self):
        resp = self.client.post(
            reverse("login"),
            {"username": self.username, "password": "WrongPassword!"},
        )
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(resp.context["user"].is_authenticated)

    def test_logout(self):
        self.client.login(username=self.username, password=self.password)
        resp = self.client.post(reverse("logout"), follow=True)
        self.assertFalse(resp.context["user"].is_authenticated)

    def test_update_profile(self):
        self.client.login(username=self.username, password=self.password)
        resp = self.client.post(
            reverse("update_profile"),
            {
                "first_name": "RohanVikram",
                "last_name": "SharmaRoy",
                "email": "rohan.roy@example.com",
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, "RohanVikram")
        self.assertEqual(self.user.email, "rohan.roy@example.com")
        self.assertTrue(UserProfile.objects.filter(user=self.user).exists())

    def test_delete_account_requires_confirmation(self):
        self.client.login(username=self.username, password=self.password)
        resp = self.client.post(
            reverse("delete_account"),
            {"confirm_delete": "NO"},
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(User.objects.filter(username=self.username).exists())

    def test_delete_account_success(self):
        self.client.login(username=self.username, password=self.password)
        resp = self.client.post(
            reverse("delete_account"),
            {"confirm_delete": "DELETE"},
            follow=True,
        )
        self.assertFalse(User.objects.filter(username=self.username).exists())
