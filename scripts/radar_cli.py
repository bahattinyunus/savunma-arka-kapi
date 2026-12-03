#!/usr/bin/env python3
"""Savunma Arka Kapı terminal tabanlı şirket radarı ve beceri eşleştirici.

Harici bağımlılık olmadan doğrudan data/companies/*.json dosyalarını okuyarak
arama, beceri eşleştirme, kişiselleştirilmiş soğuk mesaj üretimi ve rastgele
şirket keşfi sunar.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import unicodedata
from pathlib import Path
from typing import Any


def configure_stdio() -> None:
    """Windows terminallerinde UTF-8 çıktıyı garanti altına alır."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def normalize_text(value: str) -> str:
    """Türkçe büyük/küçük harf ve aksan duyarsız metin normalleştirme."""
    if not value:
        return ""
    lowered = value.replace("İ", "i").replace("I", "ı").lower()
    decomposed = unicodedata.normalize("NFKD", lowered)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return stripped.replace("ı", "i").strip()


def load_companies(repo_root: Path) -> list[dict[str, Any]]:
    """Tüm kategori JSON dosyalarından şirketleri yükler."""
    companies_dir = repo_root / "data" / "companies"
    if not companies_dir.is_dir():
        return []

    records: list[dict[str, Any]] = []
    for json_file in sorted(companies_dir.glob("*.json")):
        payload = json.loads(json_file.read_text(encoding="utf-8"))
        cat_name = payload.get("category_name", payload.get("category_id", ""))
        for item in payload.get("companies", []):
            enriched = dict(item)
            enriched["category_name"] = cat_name
            records.append(enriched)
    return records


def company_search_blob(company: dict[str, Any]) -> str:
    parts = [
        company.get("id", ""),
        company.get("name", ""),
        company.get("city", ""),
        company.get("location_detail", ""),
        company.get("category", ""),
        company.get("category_name", ""),
        company.get("why_listed", ""),
        company.get("culture", ""),
        *company.get("focus_areas", []),
        *company.get("tech_stack", []),
    ]
    return normalize_text(" ".join(str(p) for p in parts if p))


def filter_companies(
    companies: list[dict[str, Any]],
    *,
    query: str = "",
    category: str = "",
    city: str = "",
    remote: str = "",
    tech: str = "",
) -> list[dict[str, Any]]:
    q_tokens = [tok for tok in normalize_text(query).split() if tok]
    norm_cat = normalize_text(category)
    norm_city = normalize_text(city)
    norm_remote = normalize_text(remote)
    norm_tech = normalize_text(tech)

    matched: list[dict[str, Any]] = []
    for company in companies:
        if norm_cat and normalize_text(company.get("category", "")) != norm_cat:
            continue
        if norm_city and normalize_text(company.get("city", "")) != norm_city:
            continue
        if norm_remote and normalize_text(company.get("remote_policy", "")) != norm_remote:
            continue
        if norm_tech:
            stack_norm = normalize_text(" ".join(company.get("tech_stack", [])))
            if norm_tech not in stack_norm:
                continue
        if q_tokens:
            blob = company_search_blob(company)
            if not all(tok in blob for tok in q_tokens):
                continue
        matched.append(company)
    return matched


def truncate(text: str, width: int) -> str:
    if len(text) <= width:
        return text
    return text[: max(1, width - 1)] + "…"


def print_search_table(companies: list[dict[str, Any]]) -> None:
    if not companies:
        print("Eşleşen şirket bulunamadı.")
        return

    print(f"{'ŞİRKET':<28} {'ŞEHİR':<12} {'KATEGORİ':<26} {'TEKNOLOJİLER'}")
    print("-" * 100)
    for c in companies:
        name = truncate(c.get("name", ""), 27)
        city = truncate(c.get("city", ""), 11)
        cat = truncate(c.get("category", ""), 25)
        stack = truncate(", ".join(c.get("tech_stack", [])[:4]), 34)
        print(f"{name:<28} {city:<12} {cat:<26} {stack}")
    print("-" * 100)
    print(f"Toplam: {len(companies)} şirket")


def score_company_skills(
    company: dict[str, Any], skills: list[str]
) -> tuple[int, list[str]]:
    stack_blob = normalize_text(" ".join(company.get("tech_stack", [])))
    focus_blob = normalize_text(" ".join(company.get("focus_areas", [])))
    why_blob = normalize_text(company.get("why_listed", ""))

    matched: list[str] = []
    weighted_hits = 0.0
    for raw_skill in skills:
        norm = normalize_text(raw_skill)
        if not norm:
            continue
        if norm in stack_blob:
            matched.append(raw_skill.strip())
            weighted_hits += 1.0
        elif norm in focus_blob:
            matched.append(raw_skill.strip())
            weighted_hits += 0.85
        elif norm in why_blob:
            matched.append(raw_skill.strip())
            weighted_hits += 0.65

    if not skills or weighted_hits == 0:
        return 0, []
    pct = min(100, round((weighted_hits / len(skills)) * 100))
    return pct, matched


def cmd_search(args: argparse.Namespace, companies: list[dict[str, Any]]) -> int:
    results = filter_companies(
        companies,
        query=args.q or "",
        category=args.category or "",
        city=args.city or "",
        remote=args.remote or "",
        tech=args.tech or "",
    )
    if args.limit and args.limit > 0:
        results = results[: args.limit]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print_search_table(results)
    return 0


def cmd_match(args: argparse.Namespace, companies: list[dict[str, Any]]) -> int:
    skills = [s.strip() for s in args.skills.split(",") if s.strip()]
    if not skills:
        print("Hata: En az bir yetenek girin (örn. --skills \"C++,ROS2,FPGA\").", file=sys.stderr)
        return 1

    pool = filter_companies(companies, city=args.city or "")
    scored: list[tuple[int, list[str], dict[str, Any]]] = []
    for c in pool:
        pct, matched = score_company_skills(c, skills)
        if pct > 0:
            scored.append((pct, matched, c))

    scored.sort(key=lambda item: (-item[0], -len(item[1]), item[2].get("name", "")))
    top_n = scored[: max(1, args.top)]

    if not top_n:
        print(f"'{args.skills}' yetenekleriyle eşleşen şirket bulunamadı.")
        return 0

    print(f"🎯 Beceri Eşleştirme Sonuçları ({', '.join(skills)}) — İlk {len(top_n)}:")
    print("=" * 96)
    for idx, (pct, matched, c) in enumerate(top_n, start=1):
        print(
            f"{idx:>2}. [{pct:>3}%] {c['name']} ({c['city']}) — {c.get('website', '')}"
        )
        print(f"    Eşleşen: {', '.join(matched)} | Odak: {', '.join(c.get('focus_areas', [])[:3])}")
    return 0


def find_company(companies: list[dict[str, Any]], target: str) -> dict[str, Any] | None:
    norm_target = normalize_text(target)
    for c in companies:
        if normalize_text(c.get("id", "")) == norm_target or normalize_text(c.get("name", "")) == norm_target:
            return c
    for c in companies:
        if norm_target in normalize_text(c.get("id", "")) or norm_target in normalize_text(c.get("name", "")):
            return c
    return None


def build_outreach_message(company: dict[str, Any]) -> str:
    focus = " ve ".join(company.get("focus_areas", [])[:2]) or "savunma teknolojileri"
    stack = ", ".join(company.get("tech_stack", [])[:3]) or "C++ / Python"
    return "\n".join(
        [
            f"=== ⚡ {company['name']} — Arka Kapı Soğuk Mesaj Taslağı ===",
            f"Konum: {company.get('city', '')} ({company.get('location_detail', '')})",
            f"Web  : {company.get('website', '')}",
            "",
            "Merhaba [Teknik Lider / Takım Lideri Adı] Bey/Hanım,",
            "",
            f"{company['name']} ekibinin {focus} alanındaki çalışmalarını yakından takip ediyorum.",
            "",
            f"CV ve klasik İK filtresi yerine doğrudan çalışan işlerimle ulaşmak istedim: "
            f"{stack} ekseninde geliştirdiğim açık kaynak projemi ve test sonuçlarını şurada paylaştım -> "
            "[GitHub Repo veya 60 sn Demo Video Linki]",
            "",
            f"Eğer {company['name']} bünyesinde {focus} tarafında elini taşın altına koyacak bir mühendis "
            "arayışınız varsa 10 dakikalık kısa bir teknik tanışma yapmak isterim.",
            "",
            "İyi çalışmalar,",
            "[Adınız Soyadınız] | [GitHub Profil Linkiniz]",
        ]
    )


def cmd_outreach(args: argparse.Namespace, companies: list[dict[str, Any]]) -> int:
    company = find_company(companies, args.company)
    if not company:
        print(f"Hata: '{args.company}' ile eşleşen şirket bulunamadı.", file=sys.stderr)
        print("İpucu: Şirket listesi için `python scripts/radar_cli.py search` çalıştırın.", file=sys.stderr)
        return 1
    print(build_outreach_message(company))
    return 0


def cmd_random(args: argparse.Namespace, companies: list[dict[str, Any]]) -> int:
    pool = filter_companies(
        companies,
        category=args.category or "",
        city=args.city or "",
    )
    if not pool:
        print("Seçilen filtrelere uygun şirket bulunamadı.", file=sys.stderr)
        return 1
    pick = random.choice(pool)
    print(f"🎲 Günün Savunma Arka Kapı Hedefi: {pick['name']}")
    print(f"   Kategori : {pick.get('category_name', pick.get('category', ''))}")
    print(f"   Konum    : {pick.get('city', '')} — {pick.get('location_detail', '')}")
    print(f"   Ölçek    : {pick.get('size', '')} · {pick.get('remote_policy', '')}")
    print(f"   Odak     : {', '.join(pick.get('focus_areas', []))}")
    print(f"   Teknoloji: {', '.join(pick.get('tech_stack', []))}")
    print(f"   Neden?   : {pick.get('why_listed', '')}")
    print(f"   Web      : {pick.get('website', '')}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="radar_cli.py",
        description="Savunma Arka Kapı — Terminal Şirket Radarı & Beceri Eşleştirici",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Şirket veritabanında filtreli arama yap")
    p_search.add_argument("--q", help="Serbest arama metni")
    p_search.add_argument("--category", help="Kategori ID (örn. ai-autonomy)")
    p_search.add_argument("--city", help="Şehir adı (örn. Ankara)")
    p_search.add_argument("--remote", help="Çalışma modeli (Ofis, Hibrit, Uzaktan)")
    p_search.add_argument("--tech", help="Teknoloji etiketi (örn. ROS2, FPGA)")
    p_search.add_argument("--limit", type=int, default=0, help="Maksimum sonuç sayısı")
    p_search.add_argument("--json", action="store_true", help="JSON formatında yazdır")

    p_match = sub.add_parser("match", help="Yeteneklerine göre en uyumlu şirketleri sırala")
    p_match.add_argument("--skills", required=True, help="Virgülle ayrılmış yetenekler (örn. C++,ROS2,CUDA)")
    p_match.add_argument("--city", help="İsteğe bağlı şehir filtresi")
    p_match.add_argument("--top", type=int, default=10, help="Gösterilecek şirket sayısı (varsayılan: 10)")

    p_outreach = sub.add_parser("outreach", help="Bir şirket için kişiselleştirilmiş soğuk mesaj taslağı üret")
    p_outreach.add_argument("company", help="Şirket ID'si veya adı (örn. kuartis)")

    p_random = sub.add_parser("random", help="Bugün araştırmak için rastgele bir şirket öner")
    p_random.add_argument("--category", help="İsteğe bağlı kategori ID filtresi")
    p_random.add_argument("--city", help="İsteğe bağlı şehir filtresi")

    return parser


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    companies = load_companies(repo_root)
    if not companies:
        print("Hata: data/companies altında şirket verisi bulunamadı.", file=sys.stderr)
        return 1

    if args.command == "search":
        return cmd_search(args, companies)
    if args.command == "match":
        return cmd_match(args, companies)
    if args.command == "outreach":
        return cmd_outreach(args, companies)
    if args.command == "random":
        return cmd_random(args, companies)
    return 1


if __name__ == "__main__":
    sys.exit(main())
