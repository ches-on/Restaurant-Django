from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum
from .models import Customer, CustomerFeedback
from .forms import CustomerForm, FeedbackForm

@login_required
def customer_list(request):
    q = request.GET.get('q', '')
    customers = Customer.objects.all()
    if q:
        customers = customers.filter(Q(first_name__icontains=q) | Q(last_name__icontains=q) | Q(phone__icontains=q) | Q(email__icontains=q))
    return render(request, 'customers/list.html', {'customers': customers, 'q': q})

@login_required
def customer_create(request):
    form = CustomerForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Customer added.')
        return redirect('customers:list')
    return render(request, 'customers/form.html', {'form': form, 'title': 'New Customer'})

@login_required
def customer_edit(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST or None, instance=customer)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Customer updated.')
        return redirect('customers:detail', pk=pk)
    return render(request, 'customers/form.html', {'form': form, 'title': 'Edit Customer', 'customer': customer})

@login_required
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    orders = customer.orders.select_related('branch').order_by('-created_at')[:20]
    feedback = customer.feedback.order_by('-created_at')
    return render(request, 'customers/detail.html', {'customer': customer, 'orders': orders, 'feedback': feedback})

@login_required
def add_feedback(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = FeedbackForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        fb = form.save(commit=False)
        fb.customer = customer
        fb.save()
        messages.success(request, 'Feedback recorded.')
        return redirect('customers:detail', pk=pk)
    return render(request, 'customers/feedback_form.html', {'form': form, 'customer': customer})
