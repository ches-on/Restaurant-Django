from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Avg, Q
from django.utils import timezone
from datetime import timedelta, date
import json

@login_required
def sales_report(request):
    from apps.orders.models import Order, OrderItem
    period = request.GET.get('period', 'month')
    today = timezone.now().date()
    if period == 'week':
        start_date = today - timedelta(days=7)
    elif period == 'month':
        start_date = today.replace(day=1)
    elif period == 'year':
        start_date = today.replace(month=1, day=1)
    else:
        start_date = today

    orders = Order.objects.filter(created_at__date__gte=start_date, payment_status='PAID')
    total_revenue = orders.aggregate(total=Sum('total'))['total'] or 0
    total_orders = orders.count()
    avg_order = orders.aggregate(avg=Avg('total'))['avg'] or 0

    by_type = orders.values('order_type').annotate(count=Count('id'), revenue=Sum('total'))
    by_payment = orders.values('payment_method').annotate(count=Count('id'), revenue=Sum('total'))

    daily_data = []
    for i in range(30):
        day = today - timedelta(days=i)
        rev = Order.objects.filter(created_at__date=day, payment_status='PAID').aggregate(t=Sum('total'))['t'] or 0
        daily_data.append({'date': day.strftime('%b %d'), 'revenue': float(rev)})
    daily_data.reverse()

    top_items = OrderItem.objects.filter(
        order__in=orders
    ).values('menu_item__name').annotate(qty=Sum('quantity'), revenue=Sum('unit_price')).order_by('-revenue')[:10]

    return render(request, 'reports/sales.html', {
        'total_revenue': total_revenue, 'total_orders': total_orders,
        'avg_order': avg_order, 'by_type': list(by_type), 'by_payment': list(by_payment),
        'daily_data': json.dumps(daily_data), 'top_items': list(top_items), 'period': period,
    })

@login_required
def inventory_report(request):
    from apps.inventory.models import InventoryItem
    items = InventoryItem.objects.select_related('branch').all()
    low_stock = [i for i in items if i.is_low_stock]
    total_value = sum(i.quantity * i.cost_price for i in items)
    return render(request, 'reports/inventory.html', {
        'items': items, 'low_stock': low_stock, 'total_value': total_value
    })

@login_required
def customer_report(request):
    from apps.customers.models import Customer
    customers = Customer.objects.annotate(order_count=Count('orders')).order_by('-total_spent')
    total = customers.count()
    return render(request, 'reports/customers.html', {'customers': customers[:50], 'total': total})

@login_required
def employee_report(request):
    from apps.employees.models import Employee, Attendance
    employees = Employee.objects.select_related('user').filter(is_active=True)
    return render(request, 'reports/employees.html', {'employees': employees})

@login_required
def reservation_report(request):
    from apps.reservations.models import Reservation
    today = timezone.now().date()
    month_start = today.replace(day=1)
    reservations = Reservation.objects.filter(date__gte=month_start).select_related('customer', 'branch')
    by_status = reservations.values('status').annotate(count=Count('id'))
    return render(request, 'reports/reservations.html', {
        'reservations': reservations, 'by_status': list(by_status)
    })

from django.db.models import Count
