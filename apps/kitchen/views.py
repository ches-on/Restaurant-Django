from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import KitchenTicket

@login_required
def kds_view(request):
    station = request.GET.get('station', '')
    tickets = KitchenTicket.objects.select_related('order', 'order_item__menu_item').exclude(status='SERVED')
    if station:
        tickets = tickets.filter(station=station)
    return render(request, 'kitchen/kds.html', {
        'tickets': tickets,
        'stations': KitchenTicket.STATION_CHOICES,
        'current_station': station,
    })

@login_required
@require_POST
def update_ticket(request, pk):
    ticket = get_object_or_404(KitchenTicket, pk=pk)
    action = request.POST.get('action')
    if action == 'accept':
        ticket.accept()
    elif action == 'ready':
        ticket.mark_ready()
    elif action == 'serve':
        ticket.status = 'SERVED'
        ticket.save()
    return JsonResponse({'success': True, 'status': ticket.get_status_display(), 'elapsed': ticket.elapsed_minutes})

@login_required
def ticket_list(request):
    tickets = KitchenTicket.objects.select_related('order', 'order_item__menu_item').order_by('-created_at')[:50]
    return render(request, 'kitchen/list.html', {'tickets': tickets})
