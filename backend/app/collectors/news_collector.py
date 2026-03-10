"""
FinSight India — News collector.

Collects financial news from multiple Indian sources:
- Moneycontrol RSS
- Economic Times RSS
- LiveMint RSS
- NSE corporate filings
"""

from typing import Any
from datetime import datetime, timezone

import httpx

from app.collectors import BaseCollector
from app.core import NewsCollectionError
from app.core.logging import get_logger

logger = get_logger(__name__)

# Indian financial news RSS feeds
NEWS_FEEDS: dict[str, str] = {
    "moneycontrol": "https://www.moneycontrol.com/rss/latestnews.xml",
    "moneycontrol_markets": "https://www.moneycontrol.com/rss/marketreports.xml",
    "economic_times": "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
    "livemint_markets": "https://www.livemint.com/rss/markets",
}


class NewsCollector(BaseCollector):
    """Collects financial news from Indian sources."""

    def __init__(self) -> None:
        super().__init__(
            base_url="",
            rate_limit=5,
            rate_period=1.0,
            timeout=20.0,
        )

    async def _parse_rss(self, feed_url: str, source: str) -> list[dict[str, Any]]:
        """Parse RSS feed and return articles. Uses simple XML parsing."""
        try:
            client = await self.get_client()
            await self.rate_limiter.acquire()
            response = await client.get(
                feed_url,
                headers={
                    "User-Agent": "Mozilla/5.0 (compatible; FinSight/1.0)",
                    "Accept": "application/rss+xml, application/xml, text/xml",
                },
            )
            response.raise_for_status()

            content = response.text
            articles: list[dict[str, Any]] = []

            # Simple XML parsing for RSS items
            items = content.split("<item>")[1:]  # Skip header
            for item in items[:30]:
                title = _extract_tag(item, "title")
                link = _extract_tag(item, "link")
                description = _extract_tag(item, "description")
                pub_date = _extract_tag(item, "pubDate")

                if title and link:
                    articles.append(
                        {
                            "title": _clean_html(title),
                            "url": link.strip(),
                            "description": _clean_html(description or ""),
                            "published_at": pub_date,
                            "source": source,
                            "collected_at": datetime.now(timezone.utc).isoformat(),
                        }
                    )

            return articles
        except httpx.HTTPStatusError as e:
            logger.warning(
                "news_rss_http_error",
                source=source,
                status_code=e.response.status_code,
            )
            return []
        except Exception as e:
            logger.warning("news_rss_parse_error", source=source, error=str(e))
            return []

    async def fetch_all_news(self) -> list[dict[str, Any]]:
        """Fetch news from all configured RSS feeds."""
        all_articles: list[dict[str, Any]] = []

        for source, url in NEWS_FEEDS.items():
            try:
                articles = await self._parse_rss(url, source)
                all_articles.extend(articles)
                logger.info("news_feed_fetched", source=source, count=len(articles))
            except Exception as e:
                logger.warning("news_feed_failed", source=source, error=str(e))

        # Sort by collected timestamp, deduplicate by URL
        seen_urls: set[str] = set()
        unique_articles: list[dict[str, Any]] = []
        for article in all_articles:
            url = article.get("url", "")
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_articles.append(article)

        return unique_articles

    async def search_news(self, query: str) -> list[dict[str, Any]]:
        """Search for news articles matching a query string."""
        all_articles = await self.fetch_all_news()
        query_lower = query.lower()
        return [
            a
            for a in all_articles
            if query_lower in a.get("title", "").lower()
            or query_lower in a.get("description", "").lower()
        ]

    async def collect(self) -> dict[str, Any]:
        """Full news collection cycle."""
        logger.info("news_collection_started")
        articles = await self.fetch_all_news()
        logger.info("news_collection_completed", total_articles=len(articles))
        return {"articles": articles, "total": len(articles)}


def _extract_tag(xml: str, tag: str) -> str | None:
    """Extract content from an XML tag."""
    start_tag = f"<{tag}>"
    end_tag = f"</{tag}>"

    # Handle CDATA
    cdata_start = f"<{tag}><![CDATA["
    cdata_end = f"]]></{tag}>"

    if cdata_start in xml:
        start = xml.find(cdata_start)
        if start == -1:
            return None
        start += len(cdata_start)
        end = xml.find(cdata_end, start)
        if end == -1:
            return None
        return xml[start:end]

    start = xml.find(start_tag)
    if start == -1:
        return None
    start += len(start_tag)
    end = xml.find(end_tag, start)
    if end == -1:
        return None
    return xml[start:end]


def _clean_html(text: str) -> str:
    """Remove HTML tags from text."""
    import re
    clean = re.sub(r"<[^>]+>", "", text)
    clean = clean.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    clean = clean.replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " ")
    return clean.strip()
