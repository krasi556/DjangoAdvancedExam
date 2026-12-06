from django.contrib.auth import login, logout, get_user_model
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import Permission, User
from django.contrib.auth.views import redirect_to_login, logout_then_login, PasswordResetView, LoginView, LogoutView
from django.db.models import Avg, Count
from django.shortcuts import render, redirect
from django.template.context_processors import request
from django.urls import reverse_lazy
from django.views.generic import DeleteView, CreateView, ListView, TemplateView, UpdateView

from accounts.forms import RegisterForm, EditProfile
from accounts.models import Profile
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


# @user_passes_test(
#     lambda user: not user.is_authenticated,
#     login_url='core:load-main-page',
# )
# def login_user(request):
#     form = AuthenticationForm(request, request.POST or None)
#     if request.method == 'POST' and form.is_valid():
#         login(request, form.get_user())
#         if request.GET.get('next'):
#             return redirect(request.GET.get('next'))
#         return redirect('core:redirect-home')
#
#     context = {
#         'form': form
#     }
#     return render(request, 'account/login.html', context)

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
