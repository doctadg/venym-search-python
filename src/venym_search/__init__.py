"""Venym Search Python SDK - Search and Scrape APIs."""

from .client import VenymSearch, AsyncVenymSearch, SearchHive, AsyncSearchHive
from .exceptions import VenymSearchError, RateLimitError, AuthenticationError, SearchHiveError
from .models import (
    SearchRequest,
    SearchResponse,
    SearchResult,
    ScrapedContent,
    ContactInfo,
    SocialProfile,
    ScrapeRequest,
    ScrapeResponse,
    BatchScrapeRequest,
    HealthResponse,
    # Deprecated aliases
    SwiftSearchRequest,
    SwiftSearchResponse,
    ScrapeForgeRequest,
    ScrapeForgeResponse,
)

__all__ = [
    "VenymSearch",
    "AsyncVenymSearch",
    "VenymSearchError",
    "RateLimitError",
    "AuthenticationError",
    "SearchRequest",
    "SearchResponse",
    "SearchResult",
    "ScrapedContent",
    "ContactInfo",
    "SocialProfile",
    "ScrapeRequest",
    "ScrapeResponse",
    "BatchScrapeRequest",
    "HealthResponse",
    # Backwards compat
    "SearchHive",
    "AsyncSearchHive",
    "SearchHiveError",
    "SwiftSearchRequest",
    "SwiftSearchResponse",
    "ScrapeForgeRequest",
    "ScrapeForgeResponse",
]
__version__ = "1.0.0"
