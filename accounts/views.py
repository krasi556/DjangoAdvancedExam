from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Avg, Count
from django.urls import reverse_lazy
from django.views.generic import DeleteView, CreateView, ListView, TemplateView, UpdateView

from accounts.forms import RegisterForm, EditProfile
from accounts.models import Profile, EmailLog
from reviews.models import Review



# Create your views here.


class RegisterView(CreateView):
    success_url = reverse_lazy('core:load-main-page')
    template_name = 'account/register-account.html'
    form_class = RegisterForm

    def form_valid(self, form):
        outcome = super().form_valid(form)
        login(self.request, self.object)
        return outcome

class Login(LoginView):
    next_page = 'core:redirect-home'
    template_name = 'account/login.html'


class Logout(LogoutView):
    next_page = 'core:redirect-home'


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'account/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        reviews_count = (Review.objects
        .filter(author=self.request.user)
        .aggregate(
            avg_rating=Avg('rating'),
            reivew_count=Count('id'))
        )
        avg_rating = reviews_count['avg_rating']
        context['avg_rating'] = f"{avg_rating or 0:.2f}"
        return context


class UserReviews(LoginRequiredMixin, ListView):
    template_name = 'account/user-reviews.html'
    context_object_name = 'reviews'

    def get_queryset(self):
        return Review.objects.filter(author=self.request.user)

    def get_context_data(
            self, *, object_list=None, **kwargs
    ):
        context = super().get_context_data(**kwargs)
        context['reviews_count'] = Review.objects.filter(author=self.request.user).count()
        return context


class EditProfileView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = EditProfile
    template_name = 'account/edit-profile.html'
    success_url = reverse_lazy('accounts:profile')

    def get_object(self, queryset=None):
        return self.request.user.profile


class DeleteUserProfile(LoginRequiredMixin, DeleteView):
    success_url = reverse_lazy('core:redirect-home')
    template_name = 'account/delete-user.html'

    def get_object(self, queryset=None):
        return self.request.user


class EmailLogsView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = EmailLog
    template_name = 'account/email-logs.html'
    context_object_name = 'email_logs'

    def test_func(self):
        return self.request.user.is_superuser