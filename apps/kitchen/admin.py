from django.contrib import admin
from .models import KitchenTicket

@admin.register(KitchenTicket)
class KitchenTicketAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'station', 'status', 'priority', 'created_at']
    list_filter = ['station', 'status', 'priority']
