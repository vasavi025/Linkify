"""
URL routes for the shortener app.

IMPORTANT: '<str:short_code>/' is a catch-all pattern and MUST stay last,
so it doesn't accidentally swallow requests meant for other named routes.
"""

from django.urls import path

from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('create/', views.create_url_view, name='create_url'),
    path('delete/<int:pk>/', views.delete_url_view, name='delete_url'),

    # Catch-all redirect route — must be LAST.
    path('<str:short_code>/', views.redirect_short_url_view, name='redirect_short_url'),
]
