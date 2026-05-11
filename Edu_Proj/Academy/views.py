from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages

# ── Guard: superuser or staff only ──────────────────────────
def is_admin(user):
    return user.is_active and (user.is_staff or user.is_superuser)

@login_required
def dashboard(request):
    return render(request, 'Academy/dashboard.html')

@permission_required('auth.view_user')
def worker_page(request):
    return render(request, 'Academy/worker.html')

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, f'Welcome to EduAcademy, {user.username}! Your account has been created.')
            return redirect('dashboard')
    else:
        form = RegistrationForm()
    return render(request, 'Academy/Registration.html', {'form': form})

@user_passes_test(is_admin, login_url='login')
def admin_panel(request):
    """Custom admin panel — staff/superuser only. Shows all registered users."""
    users = User.objects.all().order_by('-date_joined')
    total      = users.count()
    active     = users.filter(is_active=True).count()
    staff      = users.filter(is_staff=True).count()
    superusers = users.filter(is_superuser=True).count()

    context = {
        'users':      users,
        'total':      total,
        'active':     active,
        'staff':      staff,
        'superusers': superusers,
    }
    return render(request, 'Academy/admin_panel.html', context)
