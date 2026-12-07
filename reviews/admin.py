from django.contrib import admin

from reviews.models import Review


# Register your models here.

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['employee', 'author', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['employee__first_name', 'employee__last_name', 'author__username', 'text']
    readonly_fields = ['created_at']
    ordering = ['-created_at']