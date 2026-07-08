from __future__ import annotations

from datetime import datetime

import pandas as pd
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from kaoyan_scraper.models import ScrapeResult

console = Console()


import re

_UNI_SUFFIX = re.compile(r"[\u4e00-\u9fff]{2,}(?:大学|学院|研究院|学校)$")


def merge_results(results: list[ScrapeResult]) -> ScrapeResult:
    merged = ScrapeResult(source="汇总")
    for r in results:
        merged.universities.extend(u for u in r.universities if _UNI_SUFFIX.search(u.name))
        merged.programs.extend(r.programs)
        merged.enrollment_plans.extend(r.enrollment_plans)
        merged.admission_records.extend(r.admission_records)
        merged.announcements.extend(r.announcements)
    dedup_uni = {u.name: u for u in merged.universities}
    merged.universities = list(dedup_uni.values())
    return merged


def print_summary(result: ScrapeResult):
    console.print()
    console.print(
        Panel.fit(
            f"[bold cyan]考研招生数据汇总[/bold cyan]\n"
            f"采集来源: {result.source}  |  "
            f"采集时间: {result.scraped_at.strftime('%Y-%m-%d %H:%M:%S')}"
        )
    )

    if result.error:
        console.print(f"[red]错误信息: {result.error}[/red]")

    table = Table(title="数据统计", show_header=True, header_style="bold magenta")
    table.add_column("数据类别", style="cyan")
    table.add_column("数量", justify="right")

    table.add_row("院校数量", str(len(result.universities)))
    table.add_row("专业数量", str(len(result.programs)))
    table.add_row("招生计划", str(len(result.enrollment_plans)))
    table.add_row("录取记录", str(len(result.admission_records)))
    table.add_row("公告/资讯", str(len(result.announcements)))

    console.print(table)

    if result.universities:
        uni_table = Table(
            title="院校列表",
            show_header=True,
            header_style="bold green",
        )
        uni_table.add_column("序号", justify="right")
        uni_table.add_column("院校名称")
        for i, u in enumerate(result.universities[:20], 1):
            uni_table.add_row(str(i), u.name)
        console.print(uni_table)

    if result.announcements:
        ann_table = Table(
            title="最新公告/资讯",
            show_header=True,
            header_style="bold yellow",
        )
        ann_table.add_column("来源")
        ann_table.add_column("标题")
        ann_table.add_column("类别")
        for a in result.announcements[:15]:
            ann_table.add_row(a.source, a.title[:60], a.category)
        console.print(ann_table)

    if result.admission_records:
        rec_table = Table(title="录取分数线", show_header=True, header_style="bold blue")
        rec_table.add_column("院校")
        rec_table.add_column("年份", justify="right")
        rec_table.add_column("最低分", justify="right")
        for r in result.admission_records[:10]:
            rec_table.add_row(
                r.university.name,
                str(r.year),
                f"{r.min_score:.1f}" if r.min_score else "-",
            )
        console.print(rec_table)


def export_dataframes(result: ScrapeResult) -> dict[str, pd.DataFrame]:
    dfs: dict[str, pd.DataFrame] = {}

    if result.universities:
        dfs["universities"] = pd.DataFrame([u.model_dump() for u in result.universities])

    if result.programs:
        dfs["programs"] = pd.DataFrame([p.model_dump() for p in result.programs])

    if result.enrollment_plans:
        plans_data = []
        for ep in result.enrollment_plans:
            d = ep.model_dump()
            d["university"] = ep.university.name
            d["program"] = ep.program.name
            plans_data.append(d)
        dfs["enrollment_plans"] = pd.DataFrame(plans_data)

    if result.admission_records:
        rec_data = []
        for ar in result.admission_records:
            d = ar.model_dump()
            d["university"] = ar.university.name
            d["program"] = ar.program.name
            rec_data.append(d)
        dfs["admission_records"] = pd.DataFrame(rec_data)

    if result.announcements:
        dfs["announcements"] = pd.DataFrame([a.model_dump() for a in result.announcements])

    return dfs
