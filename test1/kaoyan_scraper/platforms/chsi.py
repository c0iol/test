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

KYZX_KEYWORDS = [
    "硕士", "研究生", "招生", "考研", "复试", "调剂", "录取",
    "分数线", "专业", "学位", "考试", "报名", "笔试", "面试",
]


class ChsiScraper(BaseScraper):
    """研招网 (中国研究生招生信息网) https://yz.chsi.com.cn"""

    BASE_URL = "https://yz.chsi.com.cn"
    SOURCE_NAME = "研招网"

    def scrape(self) -> ScrapeResult:
        result = ScrapeResult(source=self.SOURCE_NAME)

        try:
            self._scrape_zxgk(result)
            self._scrape_announcements(result)
        except Exception as e:
            result.error = str(e)
            logger.exception("Error scraping 研招网: %s", e)

        return result

    def _scrape_zxgk(self, result: ScrapeResult):
        """采集招生概要信息"""
        html = self._fetch("/zsgs/")
        if not html:
            return
        tree = etree.HTML(html)
        links = tree.cssselect("a")
        seen = set()
        for a in links:
            href = a.get("href") or ""
            title = "".join(a.itertext()).strip()
            if not title:
                continue
            is_ky = any(kw in title for kw in KYZX_KEYWORDS)
            if not is_ky:
                continue
            if title in seen:
                continue
            seen.add(title)
            url = href if href.startswith("http") else f"{self.BASE_URL}{href}"
            result.announcements.append(
                Announcement(
                    title=title,
                    url=url,
                    source=self.SOURCE_NAME,
                    category="招生动态",
                )
            )

    def _scrape_announcements(self, result: ScrapeResult):
        html = self._fetch("/kyzx/jybzc/")
        if not html:
            return
        tree = etree.HTML(html)
        links = tree.cssselect("a")
        seen_urls = {a.url for a in result.announcements}
        for a in links:
            href = a.get("href") or ""
            title = "".join(a.itertext()).strip()
            if not title:
                continue
            is_ky = any(kw in title for kw in KYZX_KEYWORDS)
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
                    category="教育部通知",
                )
            )
        result.announcements = result.announcements[:30]
