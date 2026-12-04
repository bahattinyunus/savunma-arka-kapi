#!/usr/bin/env python3
"""Savunma Arka Kapı veri doğrulama, katalog ve CSV dışa aktarım test paketi.

Yalnızca Python standart kütüphanesini kullanır ve depo dosyalarını
değiştirmeden hem gerçek veri setini hem de izole geçici senaryoları doğrular.
"""

from __future__ import annotations

import contextlib
import csv
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_catalog  # noqa: E402
import export_csv  # noqa: E402
import stats  # noqa: E402
import validate_data  # noqa: E402

EXPECTED_CSV_COLUMNS = (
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


def make_valid_company(
    company_id: str = "ornek-savunma",
    name: str = "Örnek Savunma",
    category: str = "ai-autonomy",
    website: str = "https://ornek-savunma.com.tr",
    **overrides: Any,
) -> dict[str, Any]:
    """Şemaya tam uyumlu geçerli bir şirket sözlüğü üretir."""
    company: dict[str, Any] = {
        "id": company_id,
        "name": name,
        "website": website,
        "city": "Ankara",
        "location_detail": "ODTÜ Teknokent",
        "category": category,
        "focus_areas": ["Otonom Sistemler", "Bilgisayarlı Görü"],
        "tech_stack": ["C++", "Python", "ROS 2"],
        "why_listed": "Özgün otonom yazılım ve gömülü yapay zeka geliştirir.",
        "culture": "Mühendislik odaklı, çevik ve Ar-Ge merkezli çalışma ortamı.",
        "size": "Startup (<50)",
        "remote_policy": "Hibrit",
    }
    company.update(overrides)
    return company


def write_temp_repo(
    root: Path,
    category_files: dict[str, Any],
    include_schema: bool = True,
) -> None:
    """Geçici bir depo iskeleti (data/schema.json ve data/companies/*.json) oluşturur."""
    data_dir = root / "data"
    companies_dir = data_dir / "companies"
    companies_dir.mkdir(parents=True, exist_ok=True)

    if include_schema:
        schema_src = REPO_ROOT / "data" / "schema.json"
        if schema_src.is_file():
            (data_dir / "schema.json").write_text(
                schema_src.read_text(encoding="utf-8"),
                encoding="utf-8",
            )
        else:
            (data_dir / "schema.json").write_text("{}", encoding="utf-8")

    for filename, payload in category_files.items():
        target = companies_dir / filename
        if isinstance(payload, str):
            target.write_text(payload, encoding="utf-8")
        else:
            target.write_text(
                json.dumps(payload, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )


def run_validate_silent(repo_root: Path) -> tuple[int, str]:
    """validate_repository fonksiyonunu çıktıyı yakalayarak çalıştırır."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        code = validate_data.validate_repository(repo_root)
    return code, buf.getvalue()


def normalize_domain(url: str) -> str:
    """Web sitesi URL'sinden normalize edilmiş alan adını (www. hariç, küçük harf) çıkarır."""
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host


class TestRealRepositoryIntegrity(unittest.TestCase):
    """Gerçek depo veri setinin ve derlenmiş katalog çıktılarının bütünlük testleri."""

    def _load_all_source_companies(self) -> tuple[list[Path], list[dict[str, Any]]]:
        companies_dir = REPO_ROOT / "data" / "companies"
        json_files = sorted(companies_dir.glob("*.json"))
        companies: list[dict[str, Any]] = []
        for path in json_files:
            with path.open("r", encoding="utf-8") as fh:
                payload = json.load(fh)
            self.assertIsInstance(payload, dict, f"{path.name} kök yapısı JSON nesnesi olmalı")
            self.assertIsInstance(payload.get("companies"), list)
            companies.extend(payload["companies"])
        return json_files, companies

    def test_eight_category_files_exist_and_validate_cleanly(self) -> None:
        json_files, companies = self._load_all_source_companies()
        self.assertEqual(
            len(json_files),
            8,
            f"Tam olarak 8 kategori JSON dosyası bekleniyor, bulunan: {len(json_files)}",
        )
        self.assertGreaterEqual(len(companies), 120)

        code, output = run_validate_silent(REPO_ROOT)
        self.assertEqual(code, 0, f"validate_repository başarısız oldu:\n{output}")

        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "validate_data.py")],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"validate_data.py CLI çıkışı 0 değil ({proc.returncode}):\n{proc.stdout}\n{proc.stderr}",
        )

    def test_unique_ids_names_and_normalized_domains(self) -> None:
        _, companies = self._load_all_source_companies()
        total = len(companies)
        self.assertGreaterEqual(total, 120, f"En az 120 şirket bekleniyor, bulunan: {total}")

        ids = [c["id"] for c in companies]
        names = [c["name"].strip().casefold() for c in companies]
        domains = [normalize_domain(c["website"]) for c in companies]

        self.assertEqual(len(set(ids)), total, "Şirket ID'leri benzersiz olmalıdır.")
        self.assertEqual(len(set(names)), total, "Şirket adları benzersiz olmalıdır.")
        self.assertTrue(all(domains), "Tüm şirketlerin geçerli bir alan adı olmalıdır.")
        self.assertEqual(
            len(set(domains)),
            total,
            "Normalize edilmiş web sitesi alan adları benzersiz olmalıdır.",
        )

    def test_unified_catalog_json_matches_source_count(self) -> None:
        _, source_companies = self._load_all_source_companies()
        catalog_path = REPO_ROOT / "docs" / "site" / "companies.json"
        self.assertTrue(catalog_path.is_file(), f"{catalog_path} bulunamadı.")

        with catalog_path.open("r", encoding="utf-8") as fh:
            catalog = json.load(fh)

        self.assertEqual(catalog.get("total_companies"), len(source_companies))
        self.assertEqual(len(catalog.get("companies", [])), len(source_companies))
        self.assertEqual(
            sum(cat["count"] for cat in catalog.get("categories", [])),
            len(source_companies),
        )

    def test_exported_csv_has_utf8_bom_expected_headers_and_count(self) -> None:
        _, source_companies = self._load_all_source_companies()
        csv_path = REPO_ROOT / "docs" / "site" / "companies.csv"
        self.assertTrue(csv_path.is_file(), f"{csv_path} bulunamadı.")

        raw_bytes = csv_path.read_bytes()
        self.assertTrue(
            raw_bytes.startswith(b"\xef\xbb\xbf"),
            "docs/site/companies.csv dosyası UTF-8 BOM (\\xef\\xbb\\xbf) ile başlamalıdır.",
        )

        with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.reader(fh))

        self.assertGreater(len(rows), 1, "CSV dosyası başlık ve veri satırları içermelidir.")
        self.assertEqual(tuple(rows[0]), EXPECTED_CSV_COLUMNS)
        self.assertEqual(len(rows[0]), 12)
        self.assertEqual(len(rows) - 1, len(source_companies))


class TestNegativeValidation(unittest.TestCase):
    """Geçici dizinlerde çalışan olumsuz veri doğrulama testleri."""

    def test_rejects_invalid_json_syntax(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_temp_repo(root, {"broken.json": '{"category_id": "ai-autonomy", '})
            code, output = run_validate_silent(root)
            self.assertEqual(code, 1)
            self.assertIn("Geçersiz JSON sözdizimi", output)

    def test_rejects_missing_required_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            incomplete_company = make_valid_company()
            del incomplete_company["website"]
            del incomplete_company["tech_stack"]

            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka ve Otonomi",
                        "companies": [incomplete_company],
                    }
                },
            )
            code, output = run_validate_silent(root)
            self.assertEqual(code, 1)
            self.assertIn("Eksik zorunlu alan 'website'", output)
            self.assertIn("Eksik zorunlu alan 'tech_stack'", output)

    def test_rejects_invalid_category_value(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bad_company = make_valid_company(category="invalid-sector")
            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka ve Otonomi",
                        "companies": [bad_company],
                    }
                },
            )
            code, output = run_validate_silent(root)
            self.assertEqual(code, 1)
            self.assertIn("Geçersiz 'category' değeri 'invalid-sector'", output)

    def test_rejects_category_and_category_id_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mismatched_company = make_valid_company(category="ew-rf-comms")
            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka ve Otonomi",
                        "companies": [mismatched_company],
                    }
                },
            )
            code, output = run_validate_silent(root)
            self.assertEqual(code, 1)
            self.assertIn("eşleşmiyor", output)

    def test_rejects_duplicate_id_across_two_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            comp_a = make_valid_company(
                company_id="ortak-id",
                name="Birinci Şirket",
                category="ai-autonomy",
                website="https://birinci.com.tr",
            )
            comp_b = make_valid_company(
                company_id="ortak-id",
                name="İkinci Şirket",
                category="ew-rf-comms",
                website="https://ikinci.com.tr",
            )
            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka ve Otonomi",
                        "companies": [comp_a],
                    },
                    "ew-rf-comms.json": {
                        "category_id": "ew-rf-comms",
                        "category_name": "Elektronik Harp ve RF",
                        "companies": [comp_b],
                    },
                },
            )
            code, output = run_validate_silent(root)
            self.assertEqual(code, 1)
            self.assertIn("Yinelenen şirket id'si 'ortak-id'", output)

    def test_rejects_non_http_urls(self) -> None:
        invalid_urls = [
            "ftp://savunma.example.com",
            "javascript:alert(1)",
            "savunma.example.com",
            "mailto:info@savunma.example.com",
            "https://bad url.com",
        ]
        for bad_url in invalid_urls:
            with self.subTest(website=bad_url):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    comp = make_valid_company(website=bad_url)
                    write_temp_repo(
                        root,
                        {
                            "ai-autonomy.json": {
                                "category_id": "ai-autonomy",
                                "category_name": "Yapay Zeka ve Otonomi",
                                "companies": [comp],
                            }
                        },
                    )
                    code, output = run_validate_silent(root)
                    self.assertEqual(code, 1)
                    self.assertIn("geçerli bir http:// veya https:// URL'si olmalıdır", output)

    def test_rejects_duplicate_domain_across_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            comp_a = make_valid_company(
                company_id="sirket-alfa",
                name="Şirket Alfa",
                category="ai-autonomy",
                website="https://example.com",
            )
            comp_b = make_valid_company(
                company_id="sirket-beta",
                name="Şirket Beta",
                category="ew-rf-comms",
                website="https://www.example.com/kariyer",
            )
            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka ve Otonomi",
                        "companies": [comp_a],
                    },
                    "ew-rf-comms.json": {
                        "category_id": "ew-rf-comms",
                        "category_name": "Elektronik Harp ve RF",
                        "companies": [comp_b],
                    },
                },
            )
            code, output = run_validate_silent(root)
            self.assertEqual(code, 1)
            self.assertIn("Yinelenen şirket alan adı 'example.com'", output)


class TestCatalogAndCsvBuilders(unittest.TestCase):
    """Katalog derleyici (Türkçe sıralama) ve CSV dışa aktarım (UTF-8-BOM) testleri."""

    def test_turkish_alphabetical_sorting_key(self) -> None:
        unsorted_names = [
            "Şahin Teknoloji",
            "Ceylan Sistem",
            "Üstün Savunma",
            "Çelik Havacılık",
            "Öncü Otonomi",
            "Işık Elektronik",
            "İleri Yazılım",
            "Gökçe RF",
            "Ğüçlü Sensör",
            "Sarp Mühendislik",
            "Oğuz Radar",
            "Uçak Sistemleri",
        ]
        expected_order = [
            "Ceylan Sistem",
            "Çelik Havacılık",
            "Gökçe RF",
            "Ğüçlü Sensör",
            "Işık Elektronik",
            "İleri Yazılım",
            "Oğuz Radar",
            "Öncü Otonomi",
            "Sarp Mühendislik",
            "Şahin Teknoloji",
            "Uçak Sistemleri",
            "Üstün Savunma",
        ]
        actual_order = sorted(unsorted_names, key=build_catalog.turkish_sort_key)
        self.assertEqual(actual_order, expected_order)

    def test_build_all_sorts_turkish_and_writes_all_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            companies = [
                make_valid_company(
                    company_id="sahin-tek",
                    name="Şahin Teknoloji",
                    website="https://sahin.example.com",
                ),
                make_valid_company(
                    company_id="celik-havacilik",
                    name="Çelik Havacılık",
                    website="https://celik.example.com",
                ),
                make_valid_company(
                    company_id="ceylan-sistem",
                    name="Ceylan Sistem",
                    website="https://ceylan.example.com",
                ),
                make_valid_company(
                    company_id="ustun-savunma",
                    name="Üstün Savunma",
                    website="https://ustun.example.com",
                ),
                make_valid_company(
                    company_id="oncu-otonomi",
                    name="Öncü Otonomi",
                    website="https://oncu.example.com",
                ),
                make_valid_company(
                    company_id="ileri-yazilim",
                    name="İleri Yazılım",
                    website="https://ileri.example.com",
                ),
                make_valid_company(
                    company_id="isik-elektronik",
                    name="Işık Elektronik",
                    website="https://isik.example.com",
                ),
            ]
            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka & Otonomi",
                        "companies": companies,
                    }
                },
            )

            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                rc = build_catalog.build_all(root)
            self.assertEqual(rc, 0)

            json_out = root / "docs" / "site" / "companies.json"
            md_out = root / "docs" / "tum-sirketler.md"
            csv_out = root / "docs" / "site" / "companies.csv"

            self.assertTrue(json_out.is_file())
            self.assertTrue(md_out.is_file())
            self.assertTrue(csv_out.is_file())

            catalog = json.loads(json_out.read_text(encoding="utf-8"))
            sorted_names = [c["name"] for c in catalog["companies"]]
            self.assertEqual(
                sorted_names,
                [
                    "Ceylan Sistem",
                    "Çelik Havacılık",
                    "Işık Elektronik",
                    "İleri Yazılım",
                    "Öncü Otonomi",
                    "Şahin Teknoloji",
                    "Üstün Savunma",
                ],
            )
            self.assertEqual(catalog["total_companies"], len(companies))

    def test_csv_export_round_trip_with_turkish_characters(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "out" / "companies.csv"
            turkish_company = {
                "id": "sguoci-savunma",
                "name": "ŞĞÜÖÇİ Savunma Teknolojileri A.Ş.",
                "category_name": "Gömülü Sistemler & Aviyonik",
                "city": "İstanbul",
                "location_detail": "Teknopark İstanbul — Pendik",
                "size": "Orta Ölçekli (50-250)",
                "remote_policy": "Hibrit",
                "focus_areas": ["Görüntü İşleme", "Çağrı İşaretleri", "Özgün Aviyonik"],
                "tech_stack": ["C++", "Gömülü Linux", "FPGA"],
                "website": "https://sguoci.com.tr",
                "why_listed": "Şehir içi ve sınır güvenliği için\nözgün sensör füzyonu geliştirir.",
                "culture": "Güçlü mühendislik kültürü, şeffaf iletişim ve sürekli öğrenme.",
            }

            written_count = export_csv.write_companies_csv([turkish_company], csv_path)
            self.assertEqual(written_count, 1)

            raw = csv_path.read_bytes()
            self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))

            with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
                reader = csv.DictReader(fh)
                self.assertEqual(tuple(reader.fieldnames or ()), EXPECTED_CSV_COLUMNS)
                rows = list(reader)

            self.assertEqual(len(rows), 1)
            row = rows[0]
            self.assertEqual(row["id"], "sguoci-savunma")
            self.assertEqual(row["name"], "ŞĞÜÖÇİ Savunma Teknolojileri A.Ş.")
            self.assertEqual(row["category_name"], "Gömülü Sistemler & Aviyonik")
            self.assertEqual(row["city"], "İstanbul")
            self.assertEqual(row["location_detail"], "Teknopark İstanbul — Pendik")
            self.assertEqual(row["size"], "Orta Ölçekli (50-250)")
            self.assertEqual(row["remote_policy"], "Hibrit")
            self.assertEqual(
                row["focus_areas"],
                "Görüntü İşleme; Çağrı İşaretleri; Özgün Aviyonik",
            )
            self.assertEqual(row["tech_stack"], "C++; Gömülü Linux; FPGA")
            self.assertEqual(row["website"], "https://sguoci.com.tr")
            self.assertEqual(
                row["why_listed"],
                "Şehir içi ve sınır güvenliği için özgün sensör füzyonu geliştirir.",
            )
            self.assertEqual(
                row["culture"],
                "Güçlü mühendislik kültürü, şeffaf iletişim ve sürekli öğrenme.",
            )


class TestStatsAndCli(unittest.TestCase):
    """İstatistik üreteci ve terminal radarı (radar_cli.py) testleri."""

    def test_stats_build_generates_markdown_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            companies = [
                make_valid_company(
                    company_id="alfa-ai",
                    name="Alfa AI",
                    city="Ankara",
                    tech_stack=["C++", "ROS2", "TensorRT"],
                    website="https://alfa.example.com",
                ),
                make_valid_company(
                    company_id="beta-ai",
                    name="Beta AI",
                    city="İstanbul",
                    tech_stack=["C++", "Python", "CUDA"],
                    website="https://beta.example.com",
                ),
            ]
            write_temp_repo(
                root,
                {
                    "ai-autonomy.json": {
                        "category_id": "ai-autonomy",
                        "category_name": "Yapay Zeka ve Otonomi",
                        "companies": companies,
                    }
                },
            )

            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                out_path = stats.build_stats(root)
            self.assertTrue(out_path.is_file())
            content = out_path.read_text(encoding="utf-8")
            self.assertIn("Toplam Doğrulanmış Şirket", content)
            self.assertIn("| **2** |", content)
            self.assertIn("`C++`", content)

    def test_radar_cli_subcommands(self) -> None:
        cli_path = SCRIPTS_DIR / "radar_cli.py"

        res_search = subprocess.run(
            [sys.executable, str(cli_path), "search", "--city", "Ankara", "--json"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res_search.returncode, 0, msg=res_search.stderr)
        parsed = json.loads(res_search.stdout)
        self.assertGreater(len(parsed), 10)
        self.assertTrue(all(item["city"] == "Ankara" for item in parsed))

        res_match = subprocess.run(
            [sys.executable, str(cli_path), "match", "--skills", "C++,ROS2", "--top", "5"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res_match.returncode, 0, msg=res_match.stderr)
        self.assertIn("Beceri Eşleştirme Sonuçları", res_match.stdout)

        res_outreach = subprocess.run(
            [sys.executable, str(cli_path), "outreach", "kuartis"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res_outreach.returncode, 0, msg=res_outreach.stderr)
        self.assertIn("Kuartis", res_outreach.stdout)

        res_random = subprocess.run(
            [sys.executable, str(cli_path), "random"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res_random.returncode, 0, msg=res_random.stderr)
        self.assertIn("Günün Savunma Arka Kapı Hedefi", res_random.stdout)


if __name__ == "__main__":
    unittest.main()
