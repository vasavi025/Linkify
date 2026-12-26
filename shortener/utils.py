"""
Utility functions for the shortener app.
"""

import random
import string


SHORT_CODE_LENGTH = 6
SHORT_CODE_CHARS = string.ascii_letters + string.digits  # A-Z, a-z, 0-9


def generate_short_code(length=SHORT_CODE_LENGTH):
    """
    Generate a random alphanumeric short code of the given length,
    e.g. 'Ab12Xy'. Uniqueness against existing records is checked
    by the caller (see ShortenedURL.generate_unique_short_code).
    """
    return ''.join(random.choices(SHORT_CODE_CHARS, k=length))
