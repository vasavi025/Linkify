"""
Views for the shortener app: home, dashboard, create, delete, redirect.
"""

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import ShortenedURLForm
from .models import ShortenedURL


def home_view(request):
    """Public landing page. Redirect logged-in users to their dashboard."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


@login_required
def dashboard_view(request):
    """
    Show the logged-in user's stats (total URLs, total clicks) and a table
    of all URLs they own, plus the create-URL form.
    """
    user_urls = ShortenedURL.objects.filter(user=request.user)

    total_urls = user_urls.count()
    total_clicks = sum(url.clicks for url in user_urls)

    form = ShortenedURLForm()

    context = {
        'urls': user_urls,
        'total_urls': total_urls,
        'total_clicks': total_clicks,
        'form': form,
        'site_base_url': settings.SITE_BASE_URL,
    }
    return render(request, 'shortener/dashboard.html', context)


@login_required
def create_url_view(request):
    """Handle creation of a new shortened URL."""
    if request.method == 'POST':
        form = ShortenedURLForm(request.POST)
        if form.is_valid():
            new_url = form.save(commit=False)
            new_url.user = request.user
            new_url.short_code = ShortenedURL.generate_unique_short_code()
            new_url.save()
            messages.success(request, 'Your short URL was created successfully!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please enter a valid URL.')
            # Re-render the dashboard with the invalid form so errors show
            user_urls = ShortenedURL.objects.filter(user=request.user)
            context = {
                'urls': user_urls,
                'total_urls': user_urls.count(),
                'total_clicks': sum(url.clicks for url in user_urls),
                'form': form,
                'site_base_url': settings.SITE_BASE_URL,
            }
            return render(request, 'shortener/dashboard.html', context)

    # GET request: show a dedicated create page (also usable standalone)
    form = ShortenedURLForm()
    return render(request, 'shortener/create_url.html', {'form': form})


@login_required
@require_POST
def delete_url_view(request, pk):
    """Delete a shortened URL. Only the owner may delete it."""
    url_obj = get_object_or_404(ShortenedURL, pk=pk)

    if url_obj.user != request.user:
        messages.error(request, 'You do not have permission to delete this URL.')
        return redirect('dashboard')

    url_obj.delete()
    messages.success(request, 'Short URL deleted.')
    return redirect('dashboard')


def redirect_short_url_view(request, short_code):
    """
    Look up a short code, increment its click counter, and redirect the
    visitor to the original URL. Returns a 404 page if the code is unknown.
    """
    url_obj = get_object_or_404(ShortenedURL, short_code=short_code)
    url_obj.increment_clicks()
    return redirect(url_obj.original_url)
