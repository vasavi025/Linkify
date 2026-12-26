"""
Views for the accounts app: register, login, logout.

Login/logout use Django's built-in class-based auth views (configured in
accounts/urls.py), so only registration needs a custom view here.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages

from .forms import RegisterForm


def register_view(request):
    """Handle new user registration."""
    # Already logged in? Send them straight to the dashboard.
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Log the user in immediately after successful registration
            login(request, user)
            messages.success(request, f'Welcome, {user.username}! Your account has been created.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})
