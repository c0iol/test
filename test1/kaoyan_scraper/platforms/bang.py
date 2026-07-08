from __future__ import annotations

import logging
import re

from lxml import etree

from kaoyan_scraper.base_scraper import BaseScraper
from kaoyan_scraper.models import (
    Announcement,
    ScrapeResult,
    UniversityInfo,
)

logger = logging.getLogger(__name__)

BANG_KEYWORDS = [
    "考研", "硕士", "招生", "简章", "分数线", "院校",
    "专业", "复试", "调剂", "录取", "报名",
]


class BangScraper(BaseScraper):
    """考研帮 https://bang.kaoyan.com"""

    BASE_URL = "https://bang.kaoyan.com"
    SOURCE_NAME = "考研帮"

    def scrape(self) -> ScrapeResult:
        result = ScrapeResult(source=self.SOURCE_NAME)

        try:
            self._scrape_news(result)
        except Exception as e:
            result.error = str(e)
            logger.exception("Error scraping 考研帮: %s", e)

        return result

    def _scrape_news(self, result: ScrapeResult):
        html = self._fetch("/")
        if not html:
            return
        tree = etree.HTML(html)
        links = tree.cssselect("a")
        seen_urls: set[str] = set()
        for a in links:
            href = a.get("href") or ""
            title = "".join(a.itertext()).strip()
            if not title:
                continue
            is_ky = any(kw in title for kw in BANG_KEYWORDS)
            if not is_ky:
                continue
            url = href if href.startswith("http") else f"{self.BASE_URL}{href}"
            if url in seen_urls:
                continue
            seen_urls.add(url)
            result.announcements.append(
                Announcement(
                    title=title,
                    url=url,
                    source=self.SOURCE_NAME,
                    category="考研资讯",
                )
            )
            uni_match = re.search(r"([\u4e00-\u9fff]{2,}(?:大学|学院))", title)
            if uni_match:
                result.universities.append(
                    UniversityInfo(name=uni_match.group(1))
                )
        result.announcements = result.announcements[:20]
