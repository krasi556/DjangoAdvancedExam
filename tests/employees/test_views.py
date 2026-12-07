from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from unittest.mock import patch

from employees.models import Employee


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

    def _create_employee(self, **kwargs):
        default_employee = {
            'first_name': 'employeetest',
            'last_name': 'testemployee',
            'profession': 'FULL_STACK_DEV',
            'years_of_experience': 11,
            'hourly_rate': 33,
            'bio': 'this is a random bio for the employee',
        }
        default_employee.update(kwargs)
        return Employee.objects.create(**default_employee)

    def test_show_all_employees(self):
        self.client.force_login(self.user)
        response = self.client.get(
            path=reverse('employees:current-employees')
        )
        self.assertEqual(0, response.context_data['employees'].paginator.count)
        self._create_employee()
        response = self.client.get(
            path=reverse('employees:current-employees')
        )
        self.assertEqual(1, response.context_data['employees'].paginator.count)

    def test_show_focused_employee(self):
        employee_to_find = self._create_employee()
        response = (self.client.get(
            path=reverse('employees:focused-employee', kwargs={'pk': employee_to_find.pk}),

        ))
        self.assertEqual(employee_to_find, response.context_data['employee'])

    def test_delete_own_created_employee__success(self):
        self.client.force_login(self.user)
        created_employee = self._create_employee(user=self.user)
        self.client.post(
            path=reverse('employees:delete', kwargs={'pk': created_employee.pk})
        )
        self.assertIsNone(Employee.objects.filter(pk=created_employee.id).first())

    def test_delete_not_own_created_employee(self):
        created_employee = self._create_employee()
        self.client.force_login(self.user)
        response = self.client.post(
            path=reverse('employees:delete', kwargs={'pk': created_employee.pk})
        )
        self.assertEqual(403, response.status_code)

    def test_edit_not_own_employee(self):
        created_employee = self._create_employee()
        self.client.force_login(self.user)
        response = self.client.post(
            path=reverse('employees:edit', kwargs={'pk': created_employee.pk})
        )
        self.assertEqual(403, response.status_code)

    def test_hire_employee_success(self):
        created_employee = self._create_employee()
        status = created_employee.is_available
        self.client.force_login(self.user)
        self.assertTrue(status)
        self.client.post(
            path=reverse('employees:hire-employee', kwargs={'pk': created_employee.pk})
        )
        created_employee.refresh_from_db()
        self.assertFalse(created_employee.is_available)
