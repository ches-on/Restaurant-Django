from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta
import json

@login_required
def index(request):
    from apps.orders.models import Order, OrderItem
    from apps.reservations.models import Reservation
    from apps.inventory.models import InventoryItem
    from apps.customers.models import Customer
    from apps.employees.models import Employee

    today = timezone.now().date()
    week_start = today - timedelta(days=today.weekday())
    month_start = today.replace(day=1)

    daily_revenue = Order.objects.filter(
        created_at__date=today, payment_status='PAID'
    ).aggregate(total=Sum('total'))['total'] or 0

    weekly_revenue = Order.objects.filter(
        created_at__date__gte=week_start, payment_status='PAID'
    ).aggregate(total=Sum('total'))['total'] or 0

    monthly_revenue = Order.objects.filter(
        created_at__date__gte=month_start, payment_status='PAID'
    ).aggregate(total=Sum('total'))['total'] or 0

    active_orders = Order.objects.filter(
        status__in=['PENDING', 'CONFIRMED', 'PREPARING']
    ).count()

    today_reservations = Reservation.objects.filter(
        date=today, status__in=['CONFIRMED', 'PENDING']
    ).count()

    low_stock = sum(1 for i in InventoryItem.objects.all() if i.is_low_stock)

    total_customers = Customer.objects.count()
    total_employees = Employee.objects.filter(is_active=True).count() if hasattr(Employee, 'is_active') else 0

    # Revenue chart - last 7 days
    revenue_chart = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        rev = Order.objects.filter(
            created_at__date=day, payment_status='PAID'
        ).aggregate(total=Sum('total'))['total'] or 0
        revenue_chart.append({'date': day.strftime('%a'), 'revenue': float(rev)})

    # Top selling items
    top_items = OrderItem.objects.filter(
        order__payment_status='PAID',
        order__created_at__date__gte=month_start
    ).values('menu_item__name').annotate(
        total_qty=Sum('quantity')
    ).order_by('-total_qty')[:5]

    recent_orders = Order.objects.select_related('customer', 'branch').order_by('-created_at')[:10]

    context = {
        'daily_revenue': daily_revenue,
        'weekly_revenue': weekly_revenue,
        'monthly_revenue': monthly_revenue,
        'active_orders': active_orders,
        'today_reservations': today_reservations,
        'low_stock': low_stock,
        'total_customers': total_customers,
        'total_employees': total_employees,
        'revenue_chart': json.dumps(revenue_chart),
        'top_items': list(top_items),
        'recent_orders': recent_orders,
    }
    return render(request, 'dashboard/index.html', context)

