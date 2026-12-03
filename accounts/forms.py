from django.contrib.auth.forms import UserCreationForm
from django import forms

from accounts.models import User, Profile


class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class EditProfile(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['first_name', 'last_name', 'bio']
#
# UserModel = get_user_model()
#
#
# class NewUserForm(UserCreationForm):
#     class Meta:
#         model = NewUser
#         fields = ['email']
#
#
# class NewUserChangeForm(UserChangeForm):
#     class Meta(UserChangeForm.Meta):
#         model = NewUser
