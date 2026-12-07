from members.models import Endorsement

from django.contrib import admin

# Register your models here.


@admin.register(Endorsement)
class EndorsementAdmin(admin.ModelAdmin):
    list_display = ('sponsor', 'employee', 'amount', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('sponsor__username', 'employee__first_name', 'employee__last_name')
    readonly_fields = ('created_at',)