from django import forms
from .models import Delivery

class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ['rider', 'zone', 'delivery_address', 'delivery_fee', 'notes']
