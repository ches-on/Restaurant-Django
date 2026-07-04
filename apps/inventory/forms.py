from django import forms
from .models import InventoryItem, InventoryTransaction

class InventoryItemForm(forms.ModelForm):
    expiry_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = InventoryItem
        fields = ['sku', 'name', 'quantity', 'unit', 'reorder_level', 'cost_price', 'expiry_date', 'branch']

class TransactionForm(forms.ModelForm):
    class Meta:
        model = InventoryTransaction
        fields = ['transaction_type', 'quantity', 'unit_cost', 'notes']
