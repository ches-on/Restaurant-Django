from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Reservation
from .forms import ReservationForm

@login_required
def reservation_list(request):
    reservations = Reservation.objects.select_related('customer', 'table', 'branch').order_by('-date', '-time')
    status_filter = request.GET.get('status', '')
    date_filter = request.GET.get('date', '')
    if status_filter:
        reservations = reservations.filter(status=status_filter)
    if date_filter:
        reservations = reservations.filter(date=date_filter)
    return render(request, 'reservations/list.html', {
        'reservations': reservations,
        'status_choices': Reservation.STATUS_CHOICES,
        'status_filter': status_filter,
    })

@login_required
def reservation_create(request):
    form = ReservationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        r = form.save(commit=False)
        r.created_by = request.user
        try:
            r.full_clean()
            r.save()
            messages.success(request, 'Reservation created.')
            return redirect('reservations:list')
        except Exception as e:
            messages.error(request, str(e))
    return render(request, 'reservations/form.html', {'form': form, 'title': 'New Reservation'})

@login_required
def reservation_edit(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    form = ReservationForm(request.POST or None, instance=reservation)
    if request.method == 'POST' and form.is_valid():
        try:
            r = form.save(commit=False)
            r.full_clean()
            r.save()
            messages.success(request, 'Reservation updated.')
            return redirect('reservations:list')
        except Exception as e:
            messages.error(request, str(e))
    return render(request, 'reservations/form.html', {'form': form, 'title': 'Edit Reservation', 'reservation': reservation})

@login_required
def reservation_cancel(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        reservation.status = 'CANCELLED'
        reservation.save()
        messages.success(request, 'Reservation cancelled.')
    return redirect('reservations:list')

@login_required
def today_view(request):
    today = timezone.now().date()
    reservations = Reservation.objects.filter(date=today).select_related('customer', 'table').order_by('time')
    return render(request, 'reservations/today.html', {'reservations': reservations, 'today': today})
