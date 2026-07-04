from django.contrib import admin
from .models import Supplier, PurchaseOrder, PurchaseOrderItem

class POItemInline(admin.TabularInline):
    model = PurchaseOrderItem
    extra = 0

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'contact_person', 'phone', 'is_active']

@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ['po_number', 'supplier', 'status', 'total', 'created_at']
    list_filter = ['status']
    inlines = [POItemInline]
