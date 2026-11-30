from django.test import TestCase

from django.contrib.auth import get_user_model, login, authenticate
from django.urls import reverse

from accounts.forms import RegisterForm

UserModel = get_user_model()


class UserRegisterTests(TestCase):
    def setUp(self):
        self.register_url = reverse('accounts:register')

        self.form_data = {
            'username': 'test',
            'email': 'test@test.com',
            'password1': 'usertest123',
            'password2': 'usertest123'
        }

    def test_if_logged_in_user__after_register(self):
        response = self.client.post(
            path=self.register_url,
            data=self.form_data
        )
        self.assertEqual(response.status_code, 302)

        user = response.wsgi_request.user.is_authenticated
        self.assertTrue(user)

    def test_missing_field_when_register(self):
        invalid_fields = {
            'email': 'test@test.com',
            'password2': 'usertest123'
        }
        response = self.client.post(
            path=self.register_url,
            data=invalid_fields
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('password1', response.context['form'].errors)

    def test_email_not_unique(self):
        self.client.post(
            path=self.register_url,
            data=self.form_data
        )
        second_user_data = {**self.form_data, 'username': 'testing'}
        response = self.client.post(
            path=self.register_url,
            data=second_user_data
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('email', response.context['form'].errors)
        self.assertEqual(
            UserModel.objects.filter(email='test@test.com').count(),
            1
        )
