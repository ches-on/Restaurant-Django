from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Employee, Attendance, LeaveRequest, Shift
from .forms import AttendanceForm, LeaveRequestForm, ShiftForm

@login_required
def employee_list(request):
    employees = Employee.objects.select_related('user', 'user__branch').filter(is_active=True)
    return render(request, 'employees/list.html', {'employees': employees})

@login_required
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    attendance = employee.attendance.order_by('-date')[:30]
    leaves = employee.leave_requests.order_by('-created_at')[:10]
    shifts = employee.shifts.filter(date__gte=timezone.now().date()).order_by('date')
    return render(request, 'employees/detail.html', {
        'employee': employee, 'attendance': attendance, 'leaves': leaves, 'shifts': shifts
    })

@login_required
def record_attendance(request):
    form = AttendanceForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Attendance recorded.')
        return redirect('employees:list')
    return render(request, 'employees/attendance_form.html', {'form': form})

@login_required
def leave_request(request):
    try:
        employee = request.user.employee_profile
    except Employee.DoesNotExist:
        messages.error(request, 'Employee profile not found.')
        return redirect('dashboard:index')
    form = LeaveRequestForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        leave = form.save(commit=False)
        leave.employee = employee
        leave.save()
        messages.success(request, 'Leave request submitted.')
        return redirect('employees:my_leaves')
    return render(request, 'employees/leave_form.html', {'form': form})

@login_required
def my_leaves(request):
    try:
        employee = request.user.employee_profile
        leaves = employee.leave_requests.order_by('-created_at')
    except Employee.DoesNotExist:
        leaves = []
    return render(request, 'employees/my_leaves.html', {'leaves': leaves})

@login_required
def approve_leave(request, pk):
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if request.user.is_manager:
        leave.status = 'APPROVED'
        leave.reviewed_by = request.user
        leave.save()
        messages.success(request, 'Leave approved.')
    return redirect('employees:list')

@login_required
def schedule_view(request):
    shifts = Shift.objects.select_related('employee__user', 'branch').filter(
        date__gte=timezone.now().date()
    ).order_by('date', 'start_time')
    return render(request, 'employees/schedule.html', {'shifts': shifts})
