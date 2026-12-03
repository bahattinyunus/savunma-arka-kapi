# Yardımcı Betikler (`scripts/`)

Bu dizin, **Savunma Arka Kapı** veri setini doğrulamak ve web/Markdown katalog çıktıları üretmek için kullanılan Python betiklerini içerir.

## Gereksinimler

- **Python 3.10+** (harici `pip` bağımlılığı yoktur; yalnızca Python standart kütüphanesi kullanılır).
- Yerel geliştirme ortamlarında ve GitHub Actions iş akışlarında ek kurulum gerektirmeden doğrudan çalışır.

## 1. Veri Doğrulama (`validate_data.py`)

`data/companies/*.json` altındaki tüm kategori dosyalarını `data/schema.json` sözleşmesine göre kontrol eder:

- JSON sözdizimi ve zorunlu alanlar
- Alan tipleri ve geçerli `enum` değerleri (`category`, `size`, `remote_policy`)
- `id` için `kebab-case` biçimi ve tüm dosyalar genelinde `id` / `name` benzersizliği
- `website` için geçerli `http://` veya `https://` URL kontrolü
- `focus_areas` ve `tech_stack` listelerinin boş olmaması ve tekrar içermemesi
- Her şirketin `category` alanının bulunduğu dosyanın `category_id` değeriyle eşleşmesi

**Çalıştırma:**

```bash
python scripts/validate_data.py
```

- Doğrulama başarılıysa `0`, en az bir hata varsa `1` çıkış koduyla sonlanır.

## 2. Katalog Derleme (`build_catalog.py`)

`data/companies/*.json` dosyalarını okur, şirketleri her kategori içinde Türkçe alfabetik sıraya dizer ve iki çıktı üretir:

1. `docs/site/companies.json` — Web arayüzü için birleştirilmiş JSON kataloğu (`generated_at`, `total_companies`, `categories`, `companies`).
2. `docs/tum-sirketler.md` — Tüm şirketleri kategorilere göre gruplayan, bağlantılı ve aranabilir Markdown tablosu.

**Çalıştırma:**

```bash
python scripts/build_catalog.py
```

## Önerilen Akış (PR Öncesi)

Veri dosyalarında değişiklik yaptıktan sonra sırasıyla çalıştırın:

```bash
python scripts/validate_data.py
python scripts/build_catalog.py
```
