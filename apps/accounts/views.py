from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import User
from .forms import LoginForm, UserProfileForm, ChangePasswordForm, UserCreateForm, UserPermissionForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = authenticate(request, username=form.cleaned_data['username'], password=form.cleaned_data['password'])
        if user:
            login(request, user)
            return redirect(request.GET.get('next', 'dashboard:index'))
        messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('accounts:login')

@login_required
def profile_view(request):
    form = UserProfileForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('accounts:profile')
    return render(request, 'accounts/profile.html', {'form': form})

@login_required
def change_password_view(request):
    form = ChangePasswordForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, 'Password changed successfully.')
        return redirect('accounts:profile')
    return render(request, 'accounts/change_password.html', {'form': form})

@login_required
def user_list_view(request):
    if not request.user.is_manager:
        messages.error(request, 'Permission denied.')
        return redirect('dashboard:index')
    users = User.objects.select_related('branch').order_by('username')
    return render(request, 'accounts/user_list.html', {'users': users})

@login_required
def user_create_view(request):
    if not request.user.is_manager:
        messages.error(request, 'Permission denied.')
        return redirect('dashboard:index')
    form = UserCreateForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'User created successfully.')
        return redirect('accounts:user_list')
    return render(request, 'accounts/user_form.html', {'form': form, 'title': 'Add User'})

@login_required
def user_edit_view(request, pk):
    if not request.user.is_manager:
        messages.error(request, 'Permission denied.')
        return redirect('dashboard:index')
    user = User.objects.get(pk=pk)
    form = UserProfileForm(request.POST or None, request.FILES or None, instance=user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'User updated successfully.')
        return redirect('accounts:user_list')
    return render(request, 'accounts/user_form.html', {'form': form, 'title': 'Edit User', 'edit_user': user})

@login_required
def manage_user_permissions(request):
    if not request.user.is_super_admin:
        messages.error(request, 'Permission denied. Super admin only.')
        return redirect('dashboard:index')
    users = User.objects.all()
    return render(request, 'accounts/manage_permissions.html', {'users': users})

@login_required
def edit_user_permissions(request, pk):
    if not request.user.is_super_admin:
        messages.error(request, 'Permission denied. Super admin only.')
        return redirect('dashboard:index')
    user = User.objects.get(pk=pk)
    if request.method == 'POST':
        form = UserPermissionForm(request.POST, instance=user, request_user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, f'Permissions for {user.username} updated.')
            return redirect('accounts:manage_user_permissions')
    else:
        form = UserPermissionForm(instance=user, request_user=request.user)
    return render(request, 'accounts/user_permission_form.html', {'form': form, 'user': user})
