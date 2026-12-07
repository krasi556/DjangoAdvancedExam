from django.contrib import admin

from employees.models import Employee, Skill


# Register your models here.

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'profession', 'years_of_experience', 'hourly_rate', 'is_available']
    list_filter = ['profession', 'is_available']
    search_fields = ['first_name', 'last_name', 'bio']
    readonly_fields = ['current_task']
    filter_horizontal = ['skills']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    readonly_fields = ['created_at']