from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import MenuCategory, MenuItem
from .forms import MenuCategoryForm, MenuItemForm

@login_required
def menu_list(request):
    categories = MenuCategory.objects.prefetch_related('items').filter(is_active=True)
    all_categories = MenuCategory.objects.all()
    return render(request, 'menu/list.html', {'categories': categories, 'all_categories': all_categories})

@login_required
def category_create(request):
    form = MenuCategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category created.')
        return redirect('menu:list')
    return render(request, 'menu/category_form.html', {'form': form, 'title': 'New Category'})

@login_required
def item_create(request):
    form = MenuItemForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Menu item added.')
        return redirect('menu:list')
    return render(request, 'menu/item_form.html', {'form': form, 'title': 'Add Menu Item'})

@login_required
def item_edit(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    form = MenuItemForm(request.POST or None, request.FILES or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Menu item updated.')
        return redirect('menu:list')
    return render(request, 'menu/item_form.html', {'form': form, 'title': 'Edit Menu Item', 'item': item})

@login_required
def item_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Menu item deleted.')
        return redirect('menu:list')
    return render(request, 'menu/confirm_delete.html', {'item': item})

@login_required
def item_toggle(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    item.is_available = not item.is_available
    item.save()
    messages.success(request, f"{'Available' if item.is_available else 'Unavailable'}: {item.name}")
    return redirect('menu:list')
