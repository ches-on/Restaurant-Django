from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Supplier, PurchaseOrder
from .forms import SupplierForm, PurchaseOrderForm

@login_required
def supplier_list(request):
    suppliers = Supplier.objects.filter(is_active=True)
    return render(request, 'suppliers/list.html', {'suppliers': suppliers})

@login_required
def supplier_create(request):
    form = SupplierForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Supplier added.')
        return redirect('suppliers:list')
    return render(request, 'suppliers/form.html', {'form': form, 'title': 'New Supplier'})

@login_required
def supplier_edit(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    form = SupplierForm(request.POST or None, instance=supplier)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Supplier updated.')
        return redirect('suppliers:list')
    return render(request, 'suppliers/form.html', {'form': form, 'title': 'Edit Supplier', 'supplier': supplier})

@login_required
def po_list(request):
    orders = PurchaseOrder.objects.select_related('supplier', 'branch').order_by('-created_at')
    return render(request, 'suppliers/po_list.html', {'orders': orders})

@login_required
def po_create(request):
    form = PurchaseOrderForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        po = form.save(commit=False)
        po.created_by = request.user
        po.save()
        messages.success(request, 'Purchase order created.')
        return redirect('suppliers:po_list')
    return render(request, 'suppliers/po_form.html', {'form': form, 'title': 'New Purchase Order'})

@login_required
def po_approve(request, pk):
    po = get_object_or_404(PurchaseOrder, pk=pk)
    if request.user.is_manager and po.status == 'PENDING':
        po.status = 'APPROVED'
        po.approved_by = request.user
        po.save()
        messages.success(request, f'PO {po.po_number} approved.')
    return redirect('suppliers:po_list')
