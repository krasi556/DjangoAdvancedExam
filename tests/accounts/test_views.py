from django.db.models import Sum
from django.test import TestCase

from django.contrib.auth import get_user_model, login, authenticate, logout
from django.urls import reverse

from accounts.forms import RegisterForm
from accounts.models import Profile
from employees.models import Employee
from members.models import Endorsement
from reviews.models import Review

UserModel = get_user_model()


class AccountsTests(TestCase):
    def setUp(self):
        self.register_url = reverse('accounts:register')

        self.form_data = {
            'username': 'test',
            'email': 'test@test.com',
            'password1': 'usertest123',
            'password2': 'usertest123'
        }


    def _client_post(self):
        return self.client.post(
            path=self.register_url,
            data=self.form_data
        )


    def test_if_logged_in_user__after_register(self):
        response = self._client_post()
        self.assertEqual(response.status_code, 302)

        user = response.wsgi_request.user.is_authenticated
        self.assertTrue(user)

    def test_user_must_be_logged_in_success(self):
        response = self._client_post().wsgi_request.user
        show_employees = self.client.get(
            path=reverse('employees:current-employees'),
        )
        self.assertEqual(200,show_employees.status_code)

    def test_user_not_logged_in__redirect_to_login(self):
        self.client.logout()
        show_employees = self.client.get(
            path=reverse('employees:current-employees'),
        )
        self.assertEqual(302,show_employees.status_code)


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
        self._client_post()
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

    def test_profile_created_when_registered(self):
        user_not_found = Profile.objects.filter(user__username=self.form_data['username']).first()
        self.assertIsNone(user_not_found)
        current_user = self._client_post().wsgi_request.user
        current_profile = Profile.objects.filter(user=current_user).first()
        self.assertIsNotNone(current_profile)

    def test_current_user_reviews(self):
        current_user = self._client_post().wsgi_request.user
        self.assertEqual(0, Review.objects.filter(author=current_user).all().count())
        random_employee = Employee.objects.create(
            first_name='employeetest',
            last_name='testemployee',
            profession='FULL_STACK_DEV',
            years_of_experience=11,
            hourly_rate=33,
            bio='this is a random bio for the employee',

        )
        create_review = Review.objects.create(
            employee=random_employee,
            author=current_user,
            text='random text message applied',
            rating=3
        )

        total_reviews = Review.objects.filter(author=current_user).all().count()
        self.assertEqual(1, total_reviews)

    def test_new_user_tier(self):
        current_user = self._client_post().wsgi_request.user
        self.assertEqual(Profile.VipStatus.PLEB, current_user.profile.tier)

    def test_user_that_has_donated__tier_change(self):
        current_user = self._client_post().wsgi_request.user
        random_employee = Employee.objects.create(
            first_name='employeetest',
            last_name='testemployee',
            profession='FULL_STACK_DEV',
            years_of_experience=11,
            hourly_rate=33,
            bio='this is a random bio for the employee',
        )
        donation = Endorsement.objects.create(
            sponsor=current_user,
            employee=random_employee,
            amount=100000
        )

        self.assertEqual(Profile.VipStatus.SUPER_SPONSOR, current_user.profile.tier)
