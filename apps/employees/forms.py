from django import forms
from .models import Attendance, LeaveRequest, Shift

class AttendanceForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    check_in = forms.TimeField(required=False, widget=forms.TimeInput(attrs={'type': 'time'}))
    check_out = forms.TimeField(required=False, widget=forms.TimeInput(attrs={'type': 'time'}))

    class Meta:
        model = Attendance
        fields = ['employee', 'date', 'check_in', 'check_out', 'notes']

class LeaveRequestForm(forms.ModelForm):
    start_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = LeaveRequest
        fields = ['start_date', 'end_date', 'reason']

class ShiftForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    start_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    end_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))

    class Meta:
        model = Shift
        fields = ['employee', 'date', 'start_time', 'end_time', 'branch', 'notes']
