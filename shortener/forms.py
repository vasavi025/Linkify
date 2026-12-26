"""
Forms for the shortener app.
"""

from django import forms

from .models import ShortenedURL


class ShortenedURLForm(forms.ModelForm):
    """Form used to create a new shortened URL. Only asks for the original URL."""

    class Meta:
        model = ShortenedURL
        fields = ['original_url']
        widgets = {
            'original_url': forms.URLInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'https://example.com/a-very-long-url-to-shorten',
                'autofocus': True,
            }),
        }
        labels = {
            'original_url': 'Original URL',
        }

    def clean_original_url(self):
        """Extra validation: reject empty/whitespace-only values."""
        url = self.cleaned_data.get('original_url', '').strip()
        if not url:
            raise forms.ValidationError('Please enter a URL.')
        return url
