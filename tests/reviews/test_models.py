from unittest.mock import patch
from django.contrib.auth import get_user_model
from django.test import TestCase

from employees.models import Employee
from reviews.additional import raiting_messages
from reviews.models import Review

UserModel = get_user_model()


class TestReviews(TestCase):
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
    def test_scam_message_after_review(self):
        user = UserModel.objects.create_user(**self.user_data)
        employee = Employee.objects.create(**self.random_employee_data)
        review = Review.objects.create(
            employee=employee,
            author=user,
            text='random text message',
            rating=Review.RatingChoices.TERRIBLE,

        )
        review_last_message = review.text.split('.', 1)[-1].lstrip(' ')
        self.assertIn(review_last_message, raiting_messages[review.rating])
