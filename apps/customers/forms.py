from django import forms
from .models import Customer, CustomerFeedback

class CustomerForm(forms.ModelForm):
    birthday = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = Customer
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'birthday', 'notes']

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = CustomerFeedback
        fields = ['rating', 'comment']
