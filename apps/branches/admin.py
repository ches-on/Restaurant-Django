from django.contrib import admin
from .models import Branch

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'country', 'phone', 'is_active']
    list_filter = ['is_active', 'country']
    search_fields = ['name', 'city']
