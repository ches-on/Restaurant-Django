from django.contrib import admin
from .models import Table

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['number', 'branch', 'capacity', 'status', 'floor']
    list_filter = ['branch', 'status', 'floor']
