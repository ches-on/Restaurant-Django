from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_POST
from django.template.loader import render_to_string
from .models import Order, OrderItem
from .forms import OrderForm, OrderItemForm
from apps.menu.models import MenuItem, MenuCategory
from apps.tables.models import Table
import json

@login_required
def pos_view(request):
    categories = MenuCategory.objects.prefetch_related('items').filter(is_active=True)
    tables = Table.objects.filter(status='AVAILABLE')
    if request.user.branch:
        tables = tables.filter(branch=request.user.branch)
    return render(request, 'orders/pos.html', {'categories': categories, 'tables': tables})

@login_required
def order_list(request):
    orders = Order.objects.select_related('customer', 'table', 'branch', 'created_by').order_by('-created_at')
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    return render(request, 'orders/list.html', {
        'orders': orders, 'status_choices': Order.STATUS_CHOICES, 'status_filter': status_filter
    })

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    items = order.items.select_related('menu_item')
    return render(request, 'orders/detail.html', {'order': order, 'items': items})

@login_required
@require_POST
def create_order(request):
    data = json.loads(request.body)
    branch = request.user.branch or request.user.branch_id
    if not branch:
        from apps.branches.models import Branch
        branch = Branch.objects.first()
    order = Order.objects.create(
        order_type=data.get('order_type', 'DINE_IN'),
        branch=branch if hasattr(branch, 'id') else branch,
        created_by=request.user,
        table_id=data.get('table_id') or None,
        customer_id=data.get('customer_id') or None,
        notes=data.get('notes', ''),
    )
    for item_data in data.get('items', []):
        menu_item = MenuItem.objects.get(pk=item_data['menu_item_id'])
        OrderItem.objects.create(
            order=order,
            menu_item=menu_item,
            quantity=item_data['quantity'],
            unit_price=menu_item.price,
            notes=item_data.get('notes', ''),
        )
    order.recalculate()
    return JsonResponse({'success': True, 'order_id': order.id, 'order_number': order.order_number})

@login_required
@require_POST
def process_payment(request, pk):
    order = get_object_or_404(Order, pk=pk)
    payment_method = request.POST.get('payment_method', 'CASH')
    order.payment_method = payment_method
    order.payment_status = 'PAID'
    order.status = 'COMPLETED'
    order.save()
    if order.customer:
        points = int(order.total)
        order.customer.loyalty_points += points
        order.customer.total_spent += order.total
        order.customer.save()
    if order.table:
        order.table.status = 'CLEANING'
        order.table.save()
    messages.success(request, f'Payment processed — {order.order_number}')
    return redirect('orders:receipt', pk=order.pk)

@login_required
def order_receipt(request, pk):
    order = get_object_or_404(Order, pk=pk)
    items = order.items.select_related('menu_item')
    return render(request, 'orders/receipt.html', {'order': order, 'items': items})

@login_required
def update_order_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    status = request.POST.get('status')
    if status in dict(Order.STATUS_CHOICES):
        order.status = status
        order.save()
        messages.success(request, f'Order {order.order_number} — {order.get_status_display()}')
    return redirect('orders:list')
