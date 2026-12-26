"""
Models for the shortener app.
"""

from django.conf import settings
from django.db import models

from .utils import generate_short_code, SHORT_CODE_LENGTH


class ShortenedURL(models.Model):
    """Represents a single shortened URL owned by a user."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='urls',
        help_text='The user who created this short URL.',
    )
    original_url = models.URLField(
        max_length=2000,
        help_text='The full original URL that this short link redirects to.',
    )
    short_code = models.CharField(
        max_length=SHORT_CODE_LENGTH,
        unique=True,
        db_index=True,
        help_text='Randomly generated unique short code, e.g. "Ab12Xy".',
    )
    clicks = models.PositiveIntegerField(
        default=0,
        help_text='Number of times this short link has been visited.',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Shortened URL'
        verbose_name_plural = 'Shortened URLs'

    def __str__(self):
        return f'{self.short_code} -> {self.original_url}'

    @staticmethod
    def generate_unique_short_code():
        """
        Generate a short code that does not already exist in the database.
        Retries until a unique code is found (collisions are extremely rare
        with 62^6 possible combinations, so this loop finishes almost instantly).
        """
        while True:
            code = generate_short_code()
            if not ShortenedURL.objects.filter(short_code=code).exists():
                return code

    def increment_clicks(self):
        """Atomically increase the click counter by one."""
        self.clicks = models.F('clicks') + 1
        self.save(update_fields=['clicks'])
        self.refresh_from_db(fields=['clicks'])
