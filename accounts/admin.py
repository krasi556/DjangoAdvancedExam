from django.contrib import admin

from django.contrib.auth.admin import UserAdmin


from accounts.models import User, Profile


# Register your models here.

@admin.register(User)
class UserAdminAdmin(UserAdmin):
    model = User
    list_display = ['email', 'first_name', 'last_name', 'is_active', 'date_joined', 'is_staff']


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'tier', 'total_wasted']