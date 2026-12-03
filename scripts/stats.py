#!/usr/bin/env python3
"""Savunma Arka Kapı canlı veri analitiği ve istatistik üreteci.

data/companies/*.json dosyalarını okuyarak kategori, şehir, ölçek, çalışma modeli
ve en çok aranan teknolojiler dağılımını hesaplar; CLI özeti yazdırır ve
docs/istatistikler.md raporunu üretir.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def make_bar(count: int, maximum: int, width: int = 20) -> str:
    if maximum <= 0:
        return ""
    filled = max(1, round((count / maximum) * width)) if count > 0 else 0
    return "█" * filled + "░" * (width - filled)


def load_all_companies(repo_root: Path) -> tuple[list[dict[str, Any]], list[tuple[str, str, int]]]:
    companies_dir = repo_root / "data" / "companies"
    all_companies: list[dict[str, Any]] = []
    categories: list[tuple[str, str, int]] = []

    for json_file in sorted(companies_dir.glob("*.json")):
        payload = json.loads(json_file.read_text(encoding="utf-8"))
        cat_id = payload["category_id"]
        cat_name = payload["category_name"]
        items = payload["companies"]
        categories.append((cat_id, cat_name, len(items)))
        for item in items:
            enriched = dict(item)
            enriched["category_name"] = cat_name
            all_companies.append(enriched)

    return all_companies, categories


def render_stats_markdown(
    companies: list[dict[str, Any]],
    categories: list[tuple[str, str, int]],
) -> str:
    total = len(companies)
    city_counts = Counter(c["city"] for c in companies)
    size_counts = Counter(c["size"] for c in companies)
    remote_counts = Counter(c["remote_policy"] for c in companies)
    tech_counts = Counter(
        tech.strip() for c in companies for tech in c.get("tech_stack", []) if tech.strip()
    )
    focus_counts = Counter(
        area.strip() for c in companies for area in c.get("focus_areas", []) if area.strip()
    )

    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    max_city = max(city_counts.values()) if city_counts else 1
    max_tech = max(tech_counts.values()) if tech_counts else 1

    lines: list[str] = [
        "# 📊 Savunma Arka Kapı — Ekosistem İstatistikleri",
        "",
        "> Bu rapor [`scripts/stats.py`](../scripts/stats.py) tarafından [`data/companies/`](../data/companies/) verilerinden otomatik üretilmiştir.",
        f"> Son güncelleme: `{generated_at}`",
        "",
        "## 🧭 Genel Özet",
        "",
        "| Metrik | Değer |",
        "| :--- | :---: |",
        f"| **Toplam Doğrulanmış Şirket** | **{total}** |",
        f"| **Ana Teknik Kategori** | **{len(categories)}** |",
        f"| **Kapsanan Şehir Sayısı** | **{len(city_counts)}** |",
        f"| **Benzersiz Teknoloji Etiketi** | **{len(tech_counts)}** |",
        f"| **Benzersiz Odak Alanı** | **{len(focus_counts)}** |",
        "",
        "---",
        "",
        "## 🗂️ Kategori Dağılımı",
        "",
        "| Kategori | Şirket | Oran | Grafik |",
        "| :--- | :---: | :---: | :--- |",
    ]

    max_cat = max((cnt for _, _, cnt in categories), default=1)
    for _, cat_name, cnt in sorted(categories, key=lambda x: (-x[2], x[1])):
        pct = (cnt / total * 100) if total else 0
        lines.append(f"| {cat_name} | **{cnt}** | %{pct:.1f} | `{make_bar(cnt, max_cat, 16)}` |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 🏙️ Şehir Dağılımı",
            "",
            "| Şehir | Şirket | Oran | Grafik |",
            "| :--- | :---: | :---: | :--- |",
        ]
    )

    for city, cnt in city_counts.most_common():
        pct = (cnt / total * 100) if total else 0
        lines.append(f"| {city} | **{cnt}** | %{pct:.1f} | `{make_bar(cnt, max_city, 18)}` |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 📏 Şirket Ölçeği & Çalışma Modeli",
            "",
            "### Şirket Ölçeği",
            "",
            "| Ölçek | Şirket | Oran |",
            "| :--- | :---: | :---: |",
        ]
    )

    for size_label, cnt in size_counts.most_common():
        pct = (cnt / total * 100) if total else 0
        lines.append(f"| {size_label} | **{cnt}** | %{pct:.1f} |")

    lines.extend(
        [
            "",
            "### Çalışma Modeli",
            "",
            "| Model | Şirket | Oran |",
            "| :--- | :---: | :---: |",
        ]
    )

    for policy, cnt in remote_counts.most_common():
        pct = (cnt / total * 100) if total else 0
        lines.append(f"| {policy} | **{cnt}** | %{pct:.1f} |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 🔥 En Çok Aranan İlk 20 Teknoloji",
            "",
            "| # | Teknoloji | Şirket Sayısı | Grafik |",
            "| :---: | :--- | :---: | :--- |",
        ]
    )

    for idx, (tech, cnt) in enumerate(tech_counts.most_common(20), start=1):
        lines.append(f"| {idx} | `{tech}` | **{cnt}** | `{make_bar(cnt, max_tech, 18)}` |")

    lines.extend(
        [
            "",
            "---",
            "",
            "🔗 [📋 Tüm Şirketler Kataloğu](tum-sirketler.md) · [📡 İnteraktif Web Radarı](site/index.html) · [📥 Excel CSV İndir](site/companies.csv) · [🏠 Ana Sayfa](../README.md)",
            "",
        ]
    )

    return "\n".join(lines)


def build_stats(repo_root: Path) -> Path:
    companies, categories = load_all_companies(repo_root)
    md = render_stats_markdown(companies, categories)
    out_path = repo_root / "docs" / "istatistikler.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf-8", newline="\n")
    print(f"Savunma Arka Kapı - İstatistik Raporu Oluşturuldu: {out_path.relative_to(repo_root).as_posix()} ({len(companies)} şirket)")
    return out_path


def main() -> int:
    configure_stdio()
    repo_root = Path(__file__).resolve().parent.parent
    build_stats(repo_root)
    return 0


if __name__ == "__main__":
    sys.exit(main())
