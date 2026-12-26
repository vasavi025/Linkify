"""
Root URL configuration for the Django URL Shortener project.

- '' (home, dashboard, create, delete, redirect-by-shortcode) -> shortener app
- 'accounts/' (register, login, logout) -> accounts app
- 'admin/' -> Django admin panel

NOTE: The shortener app's urls.py must be included LAST, because it
contains a catch-all pattern (<str:short_code>/) used to redirect
short links. If it were included first, it could shadow other routes.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('shortener.urls')),
]

# Serve media files during local development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
