from django import forms
from .models import Reservation

class ReservationForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))

    class Meta:
        model = Reservation
        fields = ['customer', 'table', 'branch', 'date', 'time', 'guests', 'notes', 'status']
