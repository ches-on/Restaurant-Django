from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['customer', 'date', 'time', 'guests', 'table', 'status']
    list_filter = ['status', 'branch', 'date']
    date_hierarchy = 'date'
