#!/usr/bin/env python3
"""Savunma Arka Kapı veri doğrulama betiği.

data/companies/*.json dosyalarını yalnızca Python standart kütüphanesi
kullanarak şema, tip, URL, benzersizlik ve tutarlılık kurallarına göre doğrular.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

VALID_CATEGORIES = frozenset(
    {
        "ai-autonomy",
        "ew-rf-comms",
        "embedded-avionics",
        "naval-space-aerospace",
        "robotics-mechatronics-power",
        "cyber-simulation-software",
        "optics-laser-sensors",
        "land-systems-testing",
    }
)
VALID_SIZES = frozenset({"Startup (<50)", "Orta Ölçekli (50-250)", "Büyüyen (250+)"})
VALID_REMOTE_POLICIES = frozenset({"Ofis", "Hibrit", "Uzaktan", "Belirsiz"})

REQUIRED_TOP_LEVEL_FIELDS = ("category_id", "category_name", "companies")
REQUIRED_COMPANY_FIELDS = (
    "id",
    "name",
    "website",
    "city",
    "location_detail",
    "category",
    "focus_areas",
    "tech_stack",
    "why_listed",
    "culture",
    "size",
    "remote_policy",
)
NON_EMPTY_STRING_FIELDS = (
    "id",
    "name",
    "website",
    "city",
    "category",
    "why_listed",
    "culture",
    "size",
    "remote_policy",
)
STRING_LIST_FIELDS = ("focus_areas", "tech_stack")

KEBAB_CASE_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def configure_stdio() -> None:
    """Windows terminallerinde UTF-8 çıktıyı garanti altına alır."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def is_valid_url(url: str) -> bool:
    """URL'nin geçerli http:// veya https:// biçiminde olup olmadığını kontrol eder."""
    if not url or any(ch.isspace() for ch in url):
        return False
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc) and "." in parsed.netloc


def validate_string_list(
    value: Any, field_name: str, context: str, errors: list[str]
) -> None:
    """focus_areas ve tech_stack gibi boş olmayan string listelerini doğrular."""
    if not isinstance(value, list):
        errors.append(f"{context}: '{field_name}' alanı liste (array) olmalıdır.")
        return
    if len(value) == 0:
        errors.append(f"{context}: '{field_name}' alanı boş olamaz.")
        return

    seen: set[str] = set()
    for idx, item in enumerate(value):
        if not isinstance(item, str) or not item.strip():
            errors.append(
                f"{context}: '{field_name}[{idx}]' boş olmayan bir metin (string) olmalıdır."
            )
            continue
        normalized = item.strip().casefold()
        if normalized in seen:
            errors.append(f"{context}: '{field_name}' içinde tekrarlanan değer: '{item}'.")
        seen.add(normalized)


def normalize_domain(url: str) -> str:
    """URL'den karşılaştırma için normalize alan adını çıkarır."""
    host = urlparse(url).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def validate_company(
    company: Any,
    idx: int,
    file_label: str,
    expected_category_id: str | None,
    seen_ids: dict[str, str],
    seen_names: dict[str, str],
    errors: list[str],
    seen_domains: dict[str, str] | None = None,
) -> None:
    """Tek bir şirket nesnesini tüm kurallara göre doğrular."""
    if not isinstance(company, dict):
        errors.append(f"{file_label} [kayıt #{idx}]: Şirket kaydı JSON nesnesi (object) olmalıdır.")
        return

    company_id = company.get("id")
    company_label = company_id if isinstance(company_id, str) and company_id else f"kayıt #{idx}"
    context = f"{file_label} ({company_label})"

    # Zorunlu alan kontrolü
    for field in REQUIRED_COMPANY_FIELDS:
        if field not in company:
            errors.append(f"{context}: Eksik zorunlu alan '{field}'.")

    # Beklenmeyen fazla alan kontrolü
    extra_fields = sorted(set(company.keys()) - set(REQUIRED_COMPANY_FIELDS))
    if extra_fields:
        errors.append(f"{context}: Şemada tanımlı olmayan alan(lar): {', '.join(extra_fields)}.")

    # Boş olmaması gereken string alanlar
    for field in NON_EMPTY_STRING_FIELDS:
        if field in company:
            val = company[field]
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{context}: '{field}' boş olmayan bir metin (string) olmalıdır.")

    # location_detail string olmalı (boş olabilir ama tip olarak string)
    if "location_detail" in company and not isinstance(company["location_detail"], str):
        errors.append(f"{context}: 'location_detail' metin (string) olmalıdır.")

    # id formatı ve global benzersizlik
    if isinstance(company_id, str) and company_id.strip():
        if not KEBAB_CASE_RE.match(company_id):
            errors.append(
                f"{context}: 'id' alanı kebab-case formatında olmalıdır (örn. 'ornek-sirket')."
            )
        if company_id in seen_ids:
            errors.append(
                f"{context}: Yinelenen şirket id'si '{company_id}' (ilk görüldüğü yer: {seen_ids[company_id]})."
            )
        else:
            seen_ids[company_id] = file_label

    # name global benzersizlik
    name = company.get("name")
    if isinstance(name, str) and name.strip():
        norm_name = name.strip().casefold()
        if norm_name in seen_names:
            errors.append(
                f"{context}: Yinelenen şirket adı '{name}' (ilk görüldüğü yer: {seen_names[norm_name]})."
            )
        else:
            seen_names[norm_name] = file_label

    # website URL ve global alan adı benzersizlik kontrolü
    website = company.get("website")
    if isinstance(website, str) and website.strip():
        if not is_valid_url(website):
            errors.append(
                f"{context}: 'website' geçerli bir http:// veya https:// URL'si olmalıdır ('{website}')."
            )
        elif seen_domains is not None:
            domain = normalize_domain(website)
            if domain in seen_domains:
                errors.append(
                    f"{context}: Yinelenen şirket alan adı '{domain}' "
                    f"(ilk görüldüğü yer: {seen_domains[domain]})."
                )
            else:
                seen_domains[domain] = file_label

    # category kontrolü ve category_id eşleşmesi
    category = company.get("category")
    if isinstance(category, str) and category.strip():
        if category not in VALID_CATEGORIES:
            errors.append(
                f"{context}: Geçersiz 'category' değeri '{category}'. "
                f"Geçerli değerler: {', '.join(sorted(VALID_CATEGORIES))}."
            )
        elif expected_category_id is not None and category != expected_category_id:
            errors.append(
                f"{context}: 'category' ('{category}') dosyanın 'category_id' değeriyle "
                f"('{expected_category_id}') eşleşmiyor."
            )

    # size ve remote_policy enum kontrolleri
    size = company.get("size")
    if isinstance(size, str) and size.strip() and size not in VALID_SIZES:
        errors.append(
            f"{context}: Geçersiz 'size' değeri '{size}'. "
            f"Geçerli değerler: {', '.join(sorted(VALID_SIZES))}."
        )

    remote_policy = company.get("remote_policy")
    if (
        isinstance(remote_policy, str)
        and remote_policy.strip()
        and remote_policy not in VALID_REMOTE_POLICIES
    ):
        errors.append(
            f"{context}: Geçersiz 'remote_policy' değeri '{remote_policy}'. "
            f"Geçerli değerler: {', '.join(sorted(VALID_REMOTE_POLICIES))}."
        )

    # Liste alanları
    for list_field in STRING_LIST_FIELDS:
        if list_field in company:
            validate_string_list(company[list_field], list_field, context, errors)


def validate_repository(repo_root: Path) -> int:
    """Tüm veri dosyalarını doğrular ve özet rapor yazdırır."""
    schema_path = repo_root / "data" / "schema.json"
    companies_dir = repo_root / "data" / "companies"

    errors: list[str] = []
    seen_ids: dict[str, str] = {}
    seen_names: dict[str, str] = {}
    seen_domains: dict[str, str] = {}
    seen_category_ids: dict[str, str] = {}
    category_counts: list[tuple[str, str, int]] = []

    # schema.json sözdizimi kontrolü
    if schema_path.exists():
        try:
            with schema_path.open("r", encoding="utf-8") as fh:
                json.load(fh)
        except json.JSONDecodeError as exc:
            errors.append(f"data/schema.json: Geçersiz JSON sözdizimi ({exc}).")
    else:
        errors.append("data/schema.json dosyası bulunamadı.")

    if not companies_dir.is_dir():
        errors.append("data/companies dizini bulunamadı.")
        json_files: list[Path] = []
    else:
        json_files = sorted(companies_dir.glob("*.json"))
        if not json_files:
            errors.append("data/companies altında doğrulanacak .json dosyası bulunamadı.")

    total_companies = 0

    for json_file in json_files:
        file_label = json_file.relative_to(repo_root).as_posix()
        try:
            with json_file.open("r", encoding="utf-8") as fh:
                payload = json.load(fh)
        except json.JSONDecodeError as exc:
            errors.append(f"{file_label}: Geçersiz JSON sözdizimi ({exc}).")
            continue
        except OSError as exc:
            errors.append(f"{file_label}: Dosya okunamadı ({exc}).")
            continue

        if not isinstance(payload, dict):
            errors.append(f"{file_label}: Kök yapı bir JSON nesnesi (object) olmalıdır.")
            continue

        for field in REQUIRED_TOP_LEVEL_FIELDS:
            if field not in payload:
                errors.append(f"{file_label}: Eksik zorunlu üst düzey alan '{field}'.")

        extra_top = sorted(set(payload.keys()) - set(REQUIRED_TOP_LEVEL_FIELDS))
        if extra_top:
            errors.append(
                f"{file_label}: Tanımlı olmayan üst düzey alan(lar): {', '.join(extra_top)}."
            )

        category_id = payload.get("category_id")
        valid_cat_id: str | None = None
        if not isinstance(category_id, str) or not category_id.strip():
            errors.append(f"{file_label}: 'category_id' boş olmayan bir metin (string) olmalıdır.")
        elif category_id not in VALID_CATEGORIES:
            errors.append(
                f"{file_label}: Geçersiz 'category_id' değeri '{category_id}'. "
                f"Geçerli değerler: {', '.join(sorted(VALID_CATEGORIES))}."
            )
        else:
            valid_cat_id = category_id
            if category_id in seen_category_ids:
                errors.append(
                    f"{file_label}: Yinelenen 'category_id' değeri '{category_id}' "
                    f"(ilk görüldüğü yer: {seen_category_ids[category_id]})."
                )
            else:
                seen_category_ids[category_id] = file_label

        category_name = payload.get("category_name")
        if not isinstance(category_name, str) or not category_name.strip():
            errors.append(f"{file_label}: 'category_name' boş olmayan bir metin (string) olmalıdır.")

        companies = payload.get("companies")
        if not isinstance(companies, list):
            errors.append(f"{file_label}: 'companies' alanı liste (array) olmalıdır.")
            continue

        for idx, company in enumerate(companies):
            validate_company(
                company=company,
                idx=idx,
                file_label=file_label,
                expected_category_id=valid_cat_id,
                seen_ids=seen_ids,
                seen_names=seen_names,
                errors=errors,
                seen_domains=seen_domains,
            )

        total_companies += len(companies)
        category_counts.append(
            (
                str(category_id or "?"),
                str(category_name or file_label),
                len(companies),
            )
        )

    # Özet rapor
    print("=" * 60)
    print("Savunma Arka Kapı - Veri Doğrulama Raporu")
    print("=" * 60)
    print(f"Taranan dosya sayısı : {len(json_files)}")
    print(f"Toplam şirket sayısı : {total_companies}")
    if category_counts:
        print("\nKategori Dağılımı:")
        for cat_id, cat_name, count in category_counts:
            print(f"  - {cat_name} ({cat_id}): {count} şirket")

    if errors:
        print(f"\n[HATA] {len(errors)} doğrulama hatası bulundu:")
        for err in errors:
            print(f"  * {err}")
        print("=" * 60)
        return 1

    print("\n[OK] Tüm veri dosyaları başarıyla doğrulandı.")
    print("=" * 60)
    return 0


def main() -> int:
    configure_stdio()
    repo_root = Path(__file__).resolve().parent.parent
    return validate_repository(repo_root)


if __name__ == "__main__":
    sys.exit(main())
