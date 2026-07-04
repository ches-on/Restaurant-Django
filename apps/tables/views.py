from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Table
from .forms import TableForm

@login_required
def table_list(request):
    branch = request.user.branch
    tables = Table.objects.filter(branch=branch) if branch else Table.objects.select_related('branch').all()
    floors = tables.values_list('floor', flat=True).distinct()
    return render(request, 'tables/list.html', {'tables': tables, 'floors': sorted(set(floors))})

@login_required
def table_create(request):
    form = TableForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Table added.')
        return redirect('tables:list')
    return render(request, 'tables/form.html', {'form': form, 'title': 'Add Table'})

@login_required
def table_edit(request, pk):
    table = get_object_or_404(Table, pk=pk)
    form = TableForm(request.POST or None, instance=table)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Table updated.')
        return redirect('tables:list')
    return render(request, 'tables/form.html', {'form': form, 'title': 'Edit Table', 'table': table})

@login_required
def table_delete(request, pk):
    table = get_object_or_404(Table, pk=pk)
    if request.method == 'POST':
        table.delete()
        messages.success(request, 'Table deleted.')
        return redirect('tables:list')
    return render(request, 'tables/confirm_delete.html', {'table': table})

@login_required
def table_update_status(request, pk):
    table = get_object_or_404(Table, pk=pk)
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(Table.STATUS_CHOICES):
            table.status = status
            table.save()
            return JsonResponse({'success': True, 'status': table.get_status_display()})
    return JsonResponse({'success': False})
