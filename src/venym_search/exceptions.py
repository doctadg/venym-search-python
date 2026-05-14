"""Custom exceptions for Venym Search SDK."""


class VenymSearchError(Exception):
    """Base exception for all Venym Search API errors."""

    def __init__(self, message: str, status_code: int | None = None):
        self.status_code = status_code
        super().__init__(message)


class AuthenticationError(VenymSearchError):
    """Raised when API key is invalid or missing (401)."""


class RateLimitError(VenymSearchError):
    """Raised when rate limit is exceeded (429)."""


# Backwards compat
SearchHiveError = VenymSearchError


def raise_for_status(status_code: int, body: str) -> None:
    """Raise appropriate exception based on HTTP status code."""
    if 200 <= status_code < 300:
        return
    if status_code == 401:
        raise AuthenticationError(body, status_code)
    if status_code == 429:
        raise RateLimitError(body, status_code)
    raise VenymSearchError(body, status_code)
