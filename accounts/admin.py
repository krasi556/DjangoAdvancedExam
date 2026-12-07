from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from accounts.models import User, Profile

# Register your models here.

@admin.register(User)
class UserAdminAdmin(UserAdmin):
    model = User
    list_display = ['email', 'first_name', 'last_name', 'is_active', 'date_joined', 'is_staff']
    search_fields = ['email', 'username', 'first_name', 'last_name']


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'tier', 'total_wasted', 'rating', 'created_at']
    list_filter = ['tier']
    search_fields = ['user__username', 'user__email', 'first_name', 'last_name']
    readonly_fields = ['created_at']