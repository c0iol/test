from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import datetime
from pathlib import Path

from rich.console import Console
from rich.logging import RichHandler

from kaoyan_scraper.platforms.bang import BangScraper
from kaoyan_scraper.platforms.chsi import ChsiScraper
from kaoyan_scraper.platforms.eol import EolScraper
from kaoyan_scraper.summary import export_dataframes, merge_results, print_summary

console = Console()

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    datefmt="[%H:%M:%S]",
    handlers=[RichHandler(rich_tracebacks=True, console=console)],
)
logger = logging.getLogger("kaoyan-scraper")

SCRAPERS = {
    "chsi": ChsiScraper,
    "eol": EolScraper,
    "bang": BangScraper,
}


def run_scrapers(sources: list[str] | None = None) -> list:
    if sources:
        names = [s for s in sources if s in SCRAPERS]
        not_found = [s for s in sources if s not in SCRAPERS]
        if not_found:
            console.print(f"[yellow]未知来源: {', '.join(not_found)}[/yellow]")
    else:
        names = list(SCRAPERS)

    results = []
    for name in names:
        scraper_cls = SCRAPERS[name]
        scraper = scraper_cls()
        try:
            console.print(f"\n[bold]正在采集 [cyan]{scraper.SOURCE_NAME}[/cyan] ...[/bold]")
            result = scraper.scrape()
            results.append(result)
            status = "[red]失败" if result.error else "[green]完成"
            console.print(f"{status}[/] - 院校: {len(result.universities)}, "
                          f"公告: {len(result.announcements)}, "
                          f"录取记录: {len(result.admission_records)}")
        finally:
            scraper.close()

    return results


def save_results(results: list, output_dir: str = "data"):
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    merged = merge_results(results)

    json_path = out_path / f"kaoyan_data_{timestamp}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            merged.model_dump(mode="json"),
            f,
            ensure_ascii=False,
            indent=2,
        )
    console.print(f"\n[green]JSON 数据已保存: {json_path}[/green]")

    dfs = export_dataframes(merged)
    for name, df in dfs.items():
        csv_path = out_path / f"{name}_{timestamp}.csv"
        df.to_csv(csv_path, index=False, encoding="utf-8-sig")
        console.print(f"[green]CSV 已保存: {csv_path}[/green]")

    return merged


def main():
    parser = argparse.ArgumentParser(
        description="考研招生数据爬虫 - 多平台数据采集与汇总",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "示例:\n"
            "  kaoyan-scraper                        采集所有平台\n"
            "  kaoyan-scraper --sources chsi eol     采集指定平台\n"
            "  kaoyan-scraper --no-export            仅展示不导出\n"
            "  kaoyan-scraper --output ./my_data     指定输出目录\n"
        ),
    )
    parser.add_argument(
        "--sources",
        nargs="+",
        choices=list(SCRAPERS) + ["all"],
        default=["all"],
        help="要采集的数据源 (默认: all)",
    )
    parser.add_argument(
        "--output",
        default="data",
        help="数据导出目录 (默认: ./data)",
    )
    parser.add_argument(
        "--no-export",
        action="store_true",
        help="仅展示结果，不导出文件",
    )

    args = parser.parse_args()

    sources = None if "all" in args.sources else args.sources

    console.print("[bold cyan]考研招生数据爬虫[/bold cyan] v0.1.0\n")

    raw_results = run_scrapers(sources)

    if not raw_results:
        console.print("[yellow]未采集到任何数据[/yellow]")
        sys.exit(1)

    merged = merge_results(raw_results)
    print_summary(merged)

    if not args.no_export:
        save_results(raw_results, args.output)

    console.print("\n[bold green]采集完成![/bold green]")


if __name__ == "__main__":
    main()
