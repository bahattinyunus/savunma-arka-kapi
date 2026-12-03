#!/usr/bin/env python3
"""Savunma Arka Kapı katalog oluşturma betiği.

data/companies/*.json dosyalarını okur, kategoriler içinde alfabetik olarak sıralar ve:
  1. docs/site/companies.json (birleştirilmiş web kataloğu JSON'u)
  2. docs/tum-sirketler.md (aranabilir tam Markdown tablosu)
  3. docs/site/companies.csv (Excel uyumlu UTF-8-BOM CSV dışa aktarımı)
dosyalarını üretir. Yalnızca Python standart kütüphanesini kullanır.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from export_csv import write_companies_csv

TURKISH_ALPHABET = "0123456789abcçdefgğhıijklmnoöpqrsştuüvwxyz"
TURKISH_ORDER = {ch: idx for idx, ch in enumerate(TURKISH_ALPHABET)}
TR_LOWER_MAP = str.maketrans({"I": "ı", "İ": "i"})


def configure_stdio() -> None:
    """Windows terminallerinde UTF-8 çıktıyı garanti altına alır."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def turkish_sort_key(text: str) -> tuple[tuple[int, str], ...]:
    """Türkçe karakterleri (Ç, Ğ, I/İ, Ö, Ş, Ü) doğru sırada sıralamak için anahtar üretir."""
    normalized = text.translate(TR_LOWER_MAP).lower()
    return tuple((TURKISH_ORDER.get(ch, 1000 + ord(ch)), ch) for ch in normalized)


def escape_md_cell(value: str) -> str:
    """Markdown tablo hücresini bozabilecek karakterleri kaçırır."""
    return value.replace("|", "\\|").replace("\r\n", " ").replace("\n", " ").strip()


def format_tags(items: list[str]) -> str:
    """Etiket listesini Markdown tablosu için temiz bir biçime dönüştürür."""
    return ", ".join(f"`{escape_md_cell(item)}`" for item in items)


def load_category_files(companies_dir: Path) -> list[dict[str, Any]]:
    """data/companies/*.json dosyalarını okur ve şirketleri alfabetik sıralar."""
    if not companies_dir.is_dir():
        raise FileNotFoundError(f"Veri dizini bulunamadı: {companies_dir}")

    json_files = sorted(companies_dir.glob("*.json"))
    if not json_files:
        raise FileNotFoundError(f"{companies_dir} içinde hiç .json dosyası bulunamadı.")

    loaded: list[dict[str, Any]] = []
    for json_file in json_files:
        with json_file.open("r", encoding="utf-8") as fh:
            data = json.load(fh)

        category_id = data["category_id"]
        category_name = data["category_name"]
        companies = sorted(
            data.get("companies", []),
            key=lambda item: turkish_sort_key(str(item.get("name", ""))),
        )
        loaded.append(
            {
                "category_id": category_id,
                "category_name": category_name,
                "companies": companies,
            }
        )

    return loaded


def build_unified_catalog(categories_data: list[dict[str, Any]]) -> dict[str, Any]:
    """docs/site/companies.json için birleştirilmiş JSON yapısını oluşturur."""
    categories_summary: list[dict[str, Any]] = []
    all_companies: list[dict[str, Any]] = []

    for cat in categories_data:
        cat_id = cat["category_id"]
        cat_name = cat["category_name"]
        cat_companies = cat["companies"]

        categories_summary.append(
            {
                "id": cat_id,
                "name": cat_name,
                "count": len(cat_companies),
            }
        )

        for company in cat_companies:
            enriched = dict(company)
            enriched["category_name"] = cat_name
            all_companies.append(enriched)

    generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    return {
        "generated_at": generated_at,
        "total_companies": len(all_companies),
        "categories": categories_summary,
        "companies": all_companies,
    }


def build_markdown_catalog(
    categories_data: list[dict[str, Any]], total_companies: int, generated_at: str
) -> str:
    """docs/tum-sirketler.md için tam ve aranabilir Markdown tablosu oluşturur."""
    lines: list[str] = [
        "# Savunma Arka Kapı — Tüm Şirketler Kataloğu",
        "",
        f"Toplam **{total_companies}** şirket, **{len(categories_data)}** kategori altında listelenmektedir.",
        "",
        "> Bu dosya `scripts/build_catalog.py` tarafından `data/companies/*.json` kaynaklarından otomatik olarak üretilmiştir. Değişiklik yapmak için ilgili JSON dosyasını düzenleyip betiği yeniden çalıştırın.",
        "",
        "## Kategoriler",
        "",
    ]

    for cat in categories_data:
        cat_id = cat["category_id"]
        cat_name = cat["category_name"]
        count = len(cat["companies"])
        lines.append(f"- [{cat_name}](#{cat_id}) ({count} şirket)")

    lines.append("")

    for cat in categories_data:
        cat_id = cat["category_id"]
        cat_name = cat["category_name"]
        companies = cat["companies"]

        lines.extend(
            [
                f'<a id="{cat_id}"></a>',
                f"## {cat_name} ({len(companies)})",
                "",
                "| Şirket | Şehir / Konum | Ölçek & Çalışma | Odak Alanları | Teknoloji Yığını | Neden Listede? |",
                "| --- | --- | --- | --- | --- | --- |",
            ]
        )

        for company in companies:
            name = escape_md_cell(str(company["name"]))
            website = str(company["website"]).strip()
            company_link = f"[**{name}**]({website})"

            city = escape_md_cell(str(company["city"]))
            location_detail = escape_md_cell(str(company.get("location_detail", "")))
            location = f"{city} — {location_detail}" if location_detail else city

            size = escape_md_cell(str(company["size"]))
            remote_policy = escape_md_cell(str(company["remote_policy"]))
            work_info = f"{size} · {remote_policy}"

            focus_areas = format_tags(list(company.get("focus_areas", [])))
            tech_stack = format_tags(list(company.get("tech_stack", [])))
            why_listed = escape_md_cell(str(company["why_listed"]))

            lines.append(
                f"| {company_link} | {location} | {work_info} | {focus_areas} | {tech_stack} | {why_listed} |"
            )

        lines.append("")

    lines.extend(
        [
            "---",
            "",
            f"_Son derleme (UTC): `{generated_at}`_",
            "",
        ]
    )
    return "\n".join(lines)


def build_all(repo_root: Path) -> int:
    """Katalog dosyalarını üretir ve diske yazar."""
    companies_dir = repo_root / "data" / "companies"
    output_json_path = repo_root / "docs" / "site" / "companies.json"
    output_md_path = repo_root / "docs" / "tum-sirketler.md"
    output_csv_path = repo_root / "docs" / "site" / "companies.csv"

    categories_data = load_category_files(companies_dir)
    catalog = build_unified_catalog(categories_data)
    markdown_content = build_markdown_catalog(
        categories_data=categories_data,
        total_companies=catalog["total_companies"],
        generated_at=catalog["generated_at"],
    )

    output_json_path.parent.mkdir(parents=True, exist_ok=True)
    with output_json_path.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(catalog, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    output_md_path.parent.mkdir(parents=True, exist_ok=True)
    with output_md_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(markdown_content)

    write_companies_csv(catalog["companies"], output_csv_path)

    print("Savunma Arka Kapı - Katalog Derleme Tamamlandı")
    print(f"  Toplam şirket : {catalog['total_companies']}")
    print(f"  JSON çıktısı  : {output_json_path.relative_to(repo_root).as_posix()}")
    print(f"  Markdown      : {output_md_path.relative_to(repo_root).as_posix()}")
    print(f"  CSV çıktısı   : {output_csv_path.relative_to(repo_root).as_posix()}")
    return 0


def main() -> int:
    configure_stdio()
    repo_root = Path(__file__).resolve().parent.parent
    try:
        return build_all(repo_root)
    except (FileNotFoundError, KeyError, json.JSONDecodeError) as exc:
        print(f"[HATA] Katalog oluşturulamadı: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
