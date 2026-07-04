from django.contrib import admin
from .models import Employee, Attendance, LeaveRequest, Shift

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'salary', 'hire_date', 'is_active']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['employee', 'date', 'check_in', 'check_out']
    date_hierarchy = 'date'

@admin.register(LeaveRequest)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ['employee', 'start_date', 'end_date', 'status']
    list_filter = ['status']

@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ['employee', 'date', 'start_time', 'end_time', 'branch']
    date_hierarchy = 'date'
