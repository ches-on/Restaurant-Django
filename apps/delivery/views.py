from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Delivery, DeliveryZone
from .forms import DeliveryForm

@login_required
def delivery_list(request):
    deliveries = Delivery.objects.select_related('order', 'rider', 'zone').order_by('-order__created_at')
    status_filter = request.GET.get('status', '')
    if status_filter:
        deliveries = deliveries.filter(status=status_filter)
    return render(request, 'delivery/list.html', {
        'deliveries': deliveries, 'status_choices': Delivery.STATUS_CHOICES, 'status_filter': status_filter
    })

@login_required
def assign_rider(request, pk):
    delivery = get_object_or_404(Delivery, pk=pk)
    form = DeliveryForm(request.POST or None, instance=delivery)
    if request.method == 'POST' and form.is_valid():
        d = form.save(commit=False)
        if d.rider and delivery.status == 'PENDING':
            d.status = 'ASSIGNED'
            d.assigned_at = timezone.now()
        d.save()
        messages.success(request, 'Rider assigned.')
        return redirect('delivery:list')
    return render(request, 'delivery/assign.html', {'form': form, 'delivery': delivery})

@login_required
def update_status(request, pk):
    delivery = get_object_or_404(Delivery, pk=pk)
    status = request.POST.get('status')
    if status in dict(Delivery.STATUS_CHOICES):
        delivery.status = status
        if status == 'PICKED_UP':
            delivery.picked_up_at = timezone.now()
        elif status == 'DELIVERED':
            delivery.delivered_at = timezone.now()
        delivery.save()
        messages.success(request, f'Status updated to {delivery.get_status_display()}')
    return redirect('delivery:list')
