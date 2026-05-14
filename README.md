# venym-search-python

Python SDK for the [Venym Search](https://search.venym.io) REST API — search and scrape.

## Install

```bash
pip install venym-search
```

## Quick Start

```python
from venym_search import VenymSearch

client = VenymSearch(api_key="sk_live_xxx")

# Search — search + optional auto-scrape
results = client.search("latest AI news", max_results=5, auto_scrape_top=3)
print(f"Credits used: {results.credits_used}, Remaining: {results.remaining_credits}")
for r in results.search_results:
    print(r.title, r.link)
for s in results.scraped_content:
    print(f"  Scraped: {s.url} — {s.title}")

# Scrape — scrape any URL
page = client.scrape("https://example.com")
print(page.title, page.text[:200])
print(f"Credits used: {page.credits_used}")

# Batch scrape
pages = client.batch_scrape(["https://a.com", "https://b.com"])
for p in pages:
    print(p.url, p.title)

# Search with contacts & social profiles
results = client.search(
    "Acme Corp contact info",
    include_contacts=True,
    include_social=True,
)
for c in results.contacts:
    print(f"{c.type}: {c.value} (from {c.source_url})")
for s in results.social_profiles:
    print(f"{s.platform}: @{s.username}")
```

## Async Usage

```python
import asyncio
from venym_search import AsyncVenymSearch

async def main():
    async with AsyncVenymSearch(api_key="sk_live_xxx") as client:
        results = await client.search("python async await")
        print(results.search_results[0].title)

asyncio.run(main())
```

## Backwards Compatibility

Old SearchHive imports still work:

```python
from venym_search import SearchHive  # deprecated alias for VenymSearch
```

Old branded method names still work as deprecated aliases:

| Deprecated | Use Instead |
|------------|-------------|
| `client.swift_search()` | `client.search()` |
| `client.scrape_forge()` | `client.scrape()` |
| `client.batch_scrape()` | *(unchanged)* |

Old model names are also aliased: `SwiftSearchRequest` → `SearchRequest`, `ScrapeForgeResponse` → `ScrapeResponse`, etc.

## Error Handling

```python
from venym_search import VenymSearch, VenymSearchError, AuthenticationError, RateLimitError

try:
    client.search("test")
except AuthenticationError as e:
    print(f"Bad key: {e}")
except RateLimitError as e:
    print(f"Slow down: {e}")
except VenymSearchError as e:
    print(f"API error ({e.status_code}): {e}")
```

## Configuration

```python
client = VenymSearch(
    api_key="sk_live_xxx",
    base_url="https://search.venym.io/api/v1",  # default
    timeout=30.0,
)
```

## License

MIT
