from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Branch
from .forms import BranchForm

@login_required
def branch_list(request):
    branches = Branch.objects.all()
    return render(request, 'branches/list.html', {'branches': branches})

@login_required
def branch_create(request):
    if not request.user.is_super_admin:
        messages.error(request, 'Permission denied.')
        return redirect('branches:list')
    form = BranchForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Branch created.')
        return redirect('branches:list')
    return render(request, 'branches/form.html', {'form': form, 'title': 'New Branch'})

@login_required
def branch_edit(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    if not request.user.is_manager:
        messages.error(request, 'Permission denied.')
        return redirect('branches:list')
    form = BranchForm(request.POST or None, instance=branch)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Branch updated.')
        return redirect('branches:list')
    return render(request, 'branches/form.html', {'form': form, 'title': 'Edit Branch', 'branch': branch})

@login_required
def branch_delete(request, pk):
    if not request.user.is_super_admin:
        messages.error(request, 'Permission denied.')
        return redirect('branches:list')
    branch = get_object_or_404(Branch, pk=pk)
    if request.method == 'POST':
        branch.delete()
        messages.success(request, 'Branch deleted.')
        return redirect('branches:list')
    return render(request, 'branches/confirm_delete.html', {'branch': branch})

@login_required
def branch_detail(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    staff = branch.staff.all()
    return render(request, 'branches/detail.html', {'branch': branch, 'staff': staff})
