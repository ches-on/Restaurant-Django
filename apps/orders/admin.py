from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'order_type', 'status', 'total', 'payment_status', 'created_at']
    list_filter = ['order_type', 'status', 'payment_status', 'branch']
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
