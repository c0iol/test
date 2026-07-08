from __future__ import annotations

import logging
import re

from lxml import etree

from kaoyan_scraper.base_scraper import BaseScraper
from kaoyan_scraper.models import (
    AdmissionRecord,
    Announcement,
    ProgramInfo,
    ScrapeResult,
    UniversityInfo,
)

logger = logging.getLogger(__name__)

EOL_KEYWORDS = [
    "考研", "硕士", "研究生", "招生", "分数线", "调剂",
    "复试", "国家线", "院校", "专业", "学位",
]


class EolScraper(BaseScraper):
    """中国教育在线考研频道 https://kaoyan.eol.cn"""

    BASE_URL = "https://kaoyan.eol.cn"
    SOURCE_NAME = "中国教育在线"

    def scrape(self) -> ScrapeResult:
        result = ScrapeResult(source=self.SOURCE_NAME)

        try:
            self._scrape_news(result)
        except Exception as e:
            result.error = str(e)
            logger.exception("Error scraping 中国教育在线: %s", e)

        return result

    def _scrape_news(self, result: ScrapeResult):
        html = self._fetch("/")
        if not html:
            return
        tree = etree.HTML(html)
        links = tree.cssselect("a")
        seen_hrefs: set[str] = set()
        for a in links:
            href = a.get("href") or ""
            title = "".join(a.itertext()).strip()
            if not title:
                continue
            is_relevant = any(kw in title for kw in EOL_KEYWORDS)
            if not is_relevant:
                continue
            if href in seen_hrefs:
                continue
            seen_hrefs.add(href)
            url = href if href.startswith("http") else f"{self.BASE_URL}{href.rstrip('/')}"
            result.announcements.append(
                Announcement(
                    title=title.strip(),
                    url=url,
                    source=self.SOURCE_NAME,
                    category="考研资讯",
                )
            )
        result.announcements = result.announcements[:20]

        uni_match = re.search(r"([\u4e00-\u9fff]{2,}(?:大学|学院))", " ".join(ann.title for ann in result.announcements))
        if uni_match:
            result.universities.append(UniversityInfo(name=uni_match.group(1)))
