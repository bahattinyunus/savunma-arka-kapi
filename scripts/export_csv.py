#!/usr/bin/env python3
"""Savunma Arka Kapı CSV dışa aktarım betiği.

docs/site/companies.json (veya mevcut değilse data/companies/*.json) verilerini
okuyarak Microsoft Excel ile Türkçe karakter uyumlu (UTF-8-BOM)
docs/site/companies.csv dosyasını üretir. Yalnızca Python standart
kütüphanesini kullanır.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

CSV_COLUMNS = (
    "id",
    "name",
    "category_name",
    "city",
    "location_detail",
    "size",
    "remote_policy",
    "focus_areas",
    "tech_stack",
    "website",
    "why_listed",
    "culture",
)


def configure_stdio() -> None:
    """Windows terminallerinde UTF-8 çıktıyı garanti altına alır."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def _format_cell(value: Any) -> str:
    """CSV hücresi için liste veya metin değerini temiz bir string'e dönüştürür."""
    if value is None:
        return ""
    if isinstance(value, list):
        return "; ".join(str(item).strip() for item in value if str(item).strip())
    return str(value).replace("\r\n", " ").replace("\n", " ").strip()


def load_companies_for_csv(repo_root: Path) -> list[dict[str, Any]]:
    """docs/site/companies.json varsa oradan, yoksa data/companies/*.json'dan şirketleri okur."""
    catalog_json = repo_root / "docs" / "site" / "companies.json"
    if catalog_json.is_file():
        with catalog_json.open("r", encoding="utf-8") as fh:
            payload = json.load(fh)
        companies = payload.get("companies")
        if isinstance(companies, list):
            return companies

    companies_dir = repo_root / "data" / "companies"
    if not companies_dir.is_dir():
        raise FileNotFoundError(
            f"Ne {catalog_json} ne de {companies_dir} bulunamadı."
        )

    json_files = sorted(companies_dir.glob("*.json"))
    if not json_files:
        raise FileNotFoundError(f"{companies_dir} içinde hiç .json dosyası bulunamadı.")

    all_companies: list[dict[str, Any]] = []
    for json_file in json_files:
        with json_file.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
        category_name = str(data.get("category_name", ""))
        for company in data.get("companies", []):
            enriched = dict(company)
            enriched.setdefault("category_name", category_name)
            all_companies.append(enriched)

    return all_companies


def write_companies_csv(companies: list[dict[str, Any]], output_csv_path: Path) -> int:
    """Verilen şirket listesini UTF-8-BOM kodlamasıyla CSV olarak yazar."""
    output_csv_path.parent.mkdir(parents=True, exist_ok=True)
    with output_csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(CSV_COLUMNS)
        for company in companies:
            row = [_format_cell(company.get(col, "")) for col in CSV_COLUMNS]
            writer.writerow(row)
    return len(companies)


def export_csv(repo_root: Path) -> int:
    """Katalog verisini docs/site/companies.csv olarak dışa aktarır."""
    output_csv_path = repo_root / "docs" / "site" / "companies.csv"
    companies = load_companies_for_csv(repo_root)
    count = write_companies_csv(companies, output_csv_path)

    print("Savunma Arka Kapı - CSV Dışa Aktarım Tamamlandı")
    print(f"  Toplam şirket : {count}")
    print(f"  CSV çıktısı   : {output_csv_path.relative_to(repo_root).as_posix()}")
    return 0


def main() -> int:
    configure_stdio()
    repo_root = Path(__file__).resolve().parent.parent
    try:
        return export_csv(repo_root)
    except (FileNotFoundError, KeyError, json.JSONDecodeError, OSError) as exc:
        print(f"[HATA] CSV dışa aktarılamadı: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
