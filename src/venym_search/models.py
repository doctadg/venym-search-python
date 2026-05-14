"""Pydantic models for Venym Search API request/response types."""

from __future__ import annotations

from typing import Any, Optional
from pydantic import BaseModel, Field


# --- Search ---

class SearchRequest(BaseModel):
    query: str
    max_results: int = Field(default=10, ge=1, le=100)
    auto_scrape_top: Optional[int] = None
    include_contacts: bool = False
    include_social: bool = False


class SearchResult(BaseModel):
    title: str
    link: str
    snippet: str
    position: int
    date: Optional[str] = None


class ScrapedContent(BaseModel):
    url: str
    title: Optional[str] = None
    text: Optional[str] = None
    links: list[Any] = Field(default_factory=list)
    images: list[Any] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    error: Optional[str] = None


class ContactInfo(BaseModel):
    type: str
    value: str
    source_url: Optional[str] = None
    source_title: Optional[str] = None


class SocialProfile(BaseModel):
    platform: str
    url: Optional[str] = None
    username: Optional[str] = None
    source_url: Optional[str] = None
    source_title: Optional[str] = None


class SearchResponse(BaseModel):
    query: str
    search_results: list[SearchResult] = Field(default_factory=list)
    scraped_content: list[ScrapedContent] = Field(default_factory=list)
    contacts: list[ContactInfo] = Field(default_factory=list)
    social_profiles: list[SocialProfile] = Field(default_factory=list)
    credits_used: int = 0
    remaining_credits: int = 0
    results_count: int = 0
    scraped_count: int = 0


# --- Scrape ---

class ScrapeRequest(BaseModel):
    url: str
    extract: Optional[list[str]] = None
    wait_for: Optional[str] = None
    timeout: Optional[int] = None
    use_browser: bool = False


class ScrapeResponse(BaseModel):
    url: str
    title: Optional[str] = None
    text: Optional[str] = None
    links: list[Any] = Field(default_factory=list)
    images: list[Any] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    error: Optional[str] = None
    credits_used: int = 0
    remaining_credits: int = 0


# --- Batch Scrape ---

class BatchScrapeRequest(BaseModel):
    urls: list[str]
    extract: Optional[list[str]] = None
    timeout: int = 15000
    use_browser: bool = False


# --- Health ---

class HealthResponse(BaseModel):
    status: Optional[str] = None
    message: Optional[str] = None
    model_config = {"extra": "allow"}


# --- Deprecated aliases (old SearchHive branded names) ---

SwiftSearchRequest = SearchRequest
SwiftSearchResponse = SearchResponse
ScrapeForgeRequest = ScrapeRequest
ScrapeForgeResponse = ScrapeResponse
