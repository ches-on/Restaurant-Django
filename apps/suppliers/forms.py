from django import forms
from .models import Supplier, PurchaseOrder

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['company_name', 'contact_person', 'phone', 'email', 'address', 'is_active']

class PurchaseOrderForm(forms.ModelForm):
    expected_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = PurchaseOrder
        fields = ['supplier', 'branch', 'notes', 'expected_date']
