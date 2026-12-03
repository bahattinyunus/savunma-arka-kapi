# Yardımcı Betikler (`scripts/`)

Bu dizin, **Savunma Arka Kapı** veri setini doğrulamak, terminalden sorgulamak, web/Markdown/CSV katalog çıktıları üretmek ve ekosistem istatistiklerini hesaplamak için kullanılan sıfır dış bağımlılıklı Python betiklerini içerir.

## Gereksinimler

- **Python 3.10+** (harici `pip` bağımlılığı yoktur; yalnızca Python standart kütüphanesi kullanılır).
- Yerel geliştirme ortamlarında ve GitHub Actions iş akışlarında ek kurulum gerektirmeden doğrudan çalışır.

## 1. Veri Doğrulama (`validate_data.py`)

`data/companies/*.json` altındaki tüm 6 kategori dosyasını `data/schema.json` sözleşmesine göre kontrol eder:

- JSON sözdizimi ve zorunlu alanlar
- Alan tipleri ve geçerli `enum` değerleri (`category`, `size`, `remote_policy`)
- `id` için `kebab-case` biçimi ve tüm dosyalar genelinde `id`, `name` ve normalize edilmiş alan adı (`website` domain) benzersizliği
- `website` için geçerli `http://` veya `https://` URL kontrolü
- `focus_areas` ve `tech_stack` listelerinin boş olmaması ve tekrar içermemesi
- Her şirketin `category` alanının bulunduğu dosyanın `category_id` değeriyle eşleşmesi

```bash
python scripts/validate_data.py
```

## 2. Katalog ve CSV Derleme (`build_catalog.py` & `export_csv.py`)

`data/companies/*.json` dosyalarını okur, şirketleri her kategori içinde Türkçe alfabetik sıraya dizer ve üç çıktı üretir:

1. `docs/site/companies.json` — İnteraktif Web Radarı için birleştirilmiş JSON kataloğu.
2. `docs/tum-sirketler.md` — Tüm 90 şirketi kategorilere göre gruplayan birleşik Markdown tablosu.
3. `docs/site/companies.csv` — Microsoft Excel uyumlu (UTF-8 BOM) CSV tablosu (`export_csv.py` üzerinden).

```bash
python scripts/build_catalog.py
# Yalnızca CSV çıktısını yenilemek için:
python scripts/export_csv.py
```

## 3. Ekosistem İstatistikleri (`stats.py`)

Kategori, şehir, ölçek, çalışma modeli ve en çok aranan ilk 20 teknoloji dağılımını hesaplayarak `docs/istatistikler.md` raporunu üretir:

```bash
python scripts/stats.py
```

## 4. Terminal Radarı (`radar_cli.py`)

Tarayıcı açmadan doğrudan terminalden şirket arama, beceri eşleştirme, kişiselleştirilmiş soğuk mesaj taslağı üretme ve rastgele hedef keşfi sağlar:

```bash
# Şehir ve teknoloji filtresiyle arama
python scripts/radar_cli.py search --city Ankara --tech ROS2

# Kendi yeteneklerine göre en uyumlu şirketleri sıralama
python scripts/radar_cli.py match --skills "C++,ROS2,TensorRT,CUDA" --top 10

# Seçilen şirket için kişiselleştirilmiş Arka Kapı soğuk mesajı üretme
python scripts/radar_cli.py outreach kuartis

# Bugün araştırmak için rastgele şirket seçme
python scripts/radar_cli.py random
```

## 5. Önerilen PR Öncesi Kontrol Akışı & Birim Testleri

```bash
python scripts/validate_data.py
python scripts/build_catalog.py
python scripts/stats.py
python -m unittest discover -s tests -v
```
