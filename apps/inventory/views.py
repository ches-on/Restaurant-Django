from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import InventoryItem, InventoryTransaction
from .forms import InventoryItemForm, TransactionForm

@login_required
def inventory_list(request):
    q = request.GET.get('q', '')
    items = list(InventoryItem.objects.select_related('branch'))
    if request.user.branch:
        items = [i for i in items if i.branch_id == request.user.branch_id]
    if q:
        items = [i for i in items if q.lower() in i.name.lower() or q.lower() in i.sku.lower()]
    low_stock_count = sum(1 for i in items if i.is_low_stock)
    return render(request, 'inventory/list.html', {'items': items, 'q': q, 'low_stock_count': low_stock_count})

@login_required
def item_create(request):
    form = InventoryItemForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Inventory item added.')
        return redirect('inventory:list')
    return render(request, 'inventory/form.html', {'form': form, 'title': 'Add Item'})

@login_required
def item_edit(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    form = InventoryItemForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Item updated.')
        return redirect('inventory:list')
    return render(request, 'inventory/form.html', {'form': form, 'title': 'Edit Item', 'item': item})

@login_required
def transaction_create(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    form = TransactionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        t = form.save(commit=False)
        t.item = item
        t.created_by = request.user
        t.save()
        messages.success(request, 'Transaction recorded.')
        return redirect('inventory:list')
    return render(request, 'inventory/transaction.html', {'form': form, 'item': item})

@login_required
def transaction_history(request, pk):
    item = get_object_or_404(InventoryItem, pk=pk)
    transactions = item.transactions.select_related('created_by').order_by('-created_at')
    return render(request, 'inventory/history.html', {'item': item, 'transactions': transactions})

