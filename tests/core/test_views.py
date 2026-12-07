from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

UserModel = get_user_model()


class EmployeesTests(TestCase):
    def setUp(self):
        self.email_patcher = patch('accounts.signals.send_email.delay')
        self.email_patcher.start()
        self.addCleanup(self.email_patcher.stop)

        self.user = UserModel.objects.create_user(
            username='test',
            email='test@test.com',
            password='usertest123',
        )
    def test_error_404(self):
        response = self.client.get(
            path=reverse('employees:focused-employee', kwargs={'pk': 1000000})
        )
        self.assertEqual(404, response.status_code)
