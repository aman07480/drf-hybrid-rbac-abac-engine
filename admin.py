from django.contrib import admin
from .models import Policy

@admin.register(Policy)
class PolicyAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'actions', 'enabled', 'priority')
    list_filter = ('enabled', 'role')
    search_fields = ('name', 'condition')
