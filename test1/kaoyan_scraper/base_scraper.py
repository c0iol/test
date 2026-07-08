from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from typing import Optional

import httpx
from httpx import Client, Limits, Timeout

from kaoyan_scraper.models import ScrapeResult

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    BASE_URL: str
    SOURCE_NAME: str

    def __init__(self, timeout_seconds: int = 30, max_retries: int = 3):
        self.client = Client(
            base_url=self.BASE_URL,
            timeout=Timeout(timeout_seconds),
            limits=Limits(max_keepalive_connections=5, max_connections=10),
            follow_redirects=True,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/125.0.0.0 Safari/537.36"
                ),
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            },
        )
        self.max_retries = max_retries

    @abstractmethod
    def scrape(self) -> ScrapeResult:
        ...

    def _fetch(self, url: str, **kwargs) -> Optional[str]:
        for attempt in range(self.max_retries):
            try:
                resp = self.client.get(url, **kwargs)
                resp.raise_for_status()
                resp.encoding = resp.charset_encoding or "utf-8"
                return resp.text
            except httpx.HTTPStatusError as e:
                logger.warning(
                    "HTTP %s on %s (attempt %d/%d)",
                    e.response.status_code, url, attempt + 1, self.max_retries,
                )
            except httpx.RequestError as e:
                logger.warning(
                    "Request failed for %s: %s (attempt %d/%d)",
                    url, e, attempt + 1, self.max_retries,
                )
            if attempt < self.max_retries - 1:
                import time

                time.sleep(1.5 ** attempt)
        return None

    def close(self):
        self.client.close()
