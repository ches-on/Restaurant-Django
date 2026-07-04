from django.contrib import admin
from .models import InventoryItem, InventoryTransaction

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'quantity', 'unit', 'reorder_level', 'branch']
    list_filter = ['branch', 'unit']
    search_fields = ['name', 'sku']

@admin.register(InventoryTransaction)
class InventoryTransactionAdmin(admin.ModelAdmin):
    list_display = ['item', 'transaction_type', 'quantity', 'created_by', 'created_at']
    list_filter = ['transaction_type']
