from unittest.mock import patch
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.reverse import reverse

from employees.models import Employee

UserModel = get_user_model()



class TestMembersAPI(TestCase):
    def setUp(self):
        self.email_patcher = patch('accounts.signals.send_email.delay')
        self.email_patcher.start()
        self.addCleanup(self.email_patcher.stop)

        self.random_employee_data = {
            'first_name': 'employeetest',
            'last_name': 'testemployee',
            'profession': 'FULL_STACK_DEV',
            'years_of_experience': 11,
            'hourly_rate': 33,
            'bio': 'this is a random bio for the employee',
        }
        self.user_data = {
            'username': 'test',
            'email': 'test@test.com',
            'password': 'usertest123',
        }
    def test_list_employees_api(self):
        user = UserModel.objects.create_user(**self.user_data)
        self.client.force_login(user)
        Employee.objects.create(**self.random_employee_data)
        self.assertEqual('Pleb', user.profile.get_tier_display())
        response = self.client.get(
            path=reverse('members-list')
        )
        self.assertEqual(200, response.status_code)
        self.assertEqual(len(response.json()), 1)
