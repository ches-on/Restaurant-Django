from django.contrib import admin
from .models import Delivery, DeliveryZone

@admin.register(DeliveryZone)
class DeliveryZoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'branch', 'delivery_fee', 'estimated_minutes']

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['order', 'rider', 'status', 'delivery_fee', 'delivered_at']
    list_filter = ['status']
