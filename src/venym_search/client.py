"""Venym Search API client - sync and async."""

from __future__ import annotations

from typing import Optional

import httpx

from .exceptions import raise_for_status
from .models import (
    BatchScrapeRequest,
    HealthResponse,
    ScrapeRequest,
    ScrapeResponse,
    SearchRequest,
    SearchResponse,
)

DEFAULT_BASE_URL = "https://search.venym.io/api/v1"
USER_AGENT = "venym-search/1.0.0"


class VenymSearch:
    """Synchronous Venym Search API client."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 60.0,
    ) -> None:
        self._client = httpx.Client(
            base_url=base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    # --- Methods ---

    def search(
        self,
        query: str,
        max_results: int = 10,
        auto_scrape_top: Optional[int] = None,
        include_contacts: bool = False,
        include_social: bool = False,
    ) -> SearchResponse:
        body = SearchRequest(
            query=query,
            max_results=max_results,
            auto_scrape_top=auto_scrape_top,
            include_contacts=include_contacts,
            include_social=include_social,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/search", json=body)
        raise_for_status(resp.status_code, resp.text)
        return SearchResponse.model_validate(resp.json())

    def scrape(
        self,
        url: str,
        extract: Optional[list[str]] = None,
        wait_for: Optional[str] = None,
        timeout: Optional[int] = None,
        use_browser: bool = False,
    ) -> ScrapeResponse:
        body = ScrapeRequest(
            url=url,
            extract=extract,
            wait_for=wait_for,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/scrape", json=body)
        raise_for_status(resp.status_code, resp.text)
        return ScrapeResponse.model_validate(resp.json())

    def batch_scrape(
        self,
        urls: list[str],
        extract: Optional[list[str]] = None,
        timeout: int = 15000,
        use_browser: bool = False,
    ) -> list[ScrapeResponse]:
        body = BatchScrapeRequest(
            urls=urls,
            extract=extract,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/scrape/batch", json=body)
        raise_for_status(resp.status_code, resp.text)
        return [ScrapeResponse.model_validate(r) for r in resp.json()]

    def health(self) -> HealthResponse:
        resp = self._client.get("/health")
        raise_for_status(resp.status_code, resp.text)
        return HealthResponse.model_validate(resp.json())

    # --- Deprecated aliases ---

    def swift_search(self, query: str, **kwargs) -> SearchResponse:
        """Deprecated: use search() instead."""
        return self.search(query, **kwargs)

    def scrape_forge(self, url: str, **kwargs) -> ScrapeResponse:
        """Deprecated: use scrape() instead."""
        return self.scrape(url, **kwargs)

    # --- Utils ---

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "VenymSearch":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncVenymSearch:
    """Asynchronous Venym Search API client."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 60.0,
    ) -> None:
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    # --- Methods ---

    async def search(
        self,
        query: str,
        max_results: int = 10,
        auto_scrape_top: Optional[int] = None,
        include_contacts: bool = False,
        include_social: bool = False,
    ) -> SearchResponse:
        body = SearchRequest(
            query=query,
            max_results=max_results,
            auto_scrape_top=auto_scrape_top,
            include_contacts=include_contacts,
            include_social=include_social,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/search", json=body)
        raise_for_status(resp.status_code, resp.text)
        return SearchResponse.model_validate(resp.json())

    async def scrape(
        self,
        url: str,
        extract: Optional[list[str]] = None,
        wait_for: Optional[str] = None,
        timeout: Optional[int] = None,
        use_browser: bool = False,
    ) -> ScrapeResponse:
        body = ScrapeRequest(
            url=url,
            extract=extract,
            wait_for=wait_for,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/scrape", json=body)
        raise_for_status(resp.status_code, resp.text)
        return ScrapeResponse.model_validate(resp.json())

    async def batch_scrape(
        self,
        urls: list[str],
        extract: Optional[list[str]] = None,
        timeout: int = 15000,
        use_browser: bool = False,
    ) -> list[ScrapeResponse]:
        body = BatchScrapeRequest(
            urls=urls,
            extract=extract,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/scrape/batch", json=body)
        raise_for_status(resp.status_code, resp.text)
        return [ScrapeResponse.model_validate(r) for r in resp.json()]

    async def health(self) -> HealthResponse:
        resp = await self._client.get("/health")
        raise_for_status(resp.status_code, resp.text)
        return HealthResponse.model_validate(resp.json())

    # --- Deprecated aliases ---

    async def swift_search(self, query: str, **kwargs) -> SearchResponse:
        """Deprecated: use search() instead."""
        return await self.search(query, **kwargs)

    async def scrape_forge(self, url: str, **kwargs) -> ScrapeResponse:
        """Deprecated: use scrape() instead."""
        return await self.scrape(url, **kwargs)

    # --- Utils ---

    async def close(self) -> None:
        await self._client.aclose()

    async def __aenter__(self) -> "AsyncVenymSearch":
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()


# Backwards compat: old class names
SearchHive = VenymSearch
AsyncSearchHive = AsyncVenymSearch
