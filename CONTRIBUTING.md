# 🤝 Savunma Arka Kapı — Katkı Rehberi (Contributing)

**Savunma Arka Kapı** projesine katkıda bulunmak istediğiniz için teşekkürler! Bu depo, Türkiye savunma sanayii ekosisteminde diploma veya sınav sıralaması bariyerlerinden ziyade **teknik yetkinliğe, portfolyoya, açık kaynak kodlara ve çevik Ar-Ge kültürüne** değer veren şirketleri haritalandırmayı amaçlar.

Veri kalitesini, güvenilirliği ve bilgi güvenliğini korumak için lütfen aşağıdaki kuralları ve adımları takip edin.

---

## ⚠️ OPSEC (Operasyonel Güvenlik) ve Bilgi Güvenliği Kuralı

Savunma sanayii hassas bir alandır. Bu repoya yapılan **tüm katkılar yalnızca kamuya açık (OSINT) bilgilere** dayanmalıdır:

- **Gizli, tasnifli, "Hizmete Özel" veya NDA (Gizlilik Sözleşmesi)** kapsamındaki proje adları, sözleşme detayları, tesis bilgileri, personel isimleri veya teknik mimari bilgileri **kesinlikle paylaşılmamalıdır**.
- Şirketlerin kendi resmi web sitelerinde, basın bültenlerinde, kariyer sayfalarında veya kamuya açık etkinliklerde paylaştığı bilgiler dışındaki iç bilgiler reddedilir.
- Şirketler veya kişiler hakkında doğrulanamayan iddialar, karalama veya kişisel veri (PII) paylaşımı kabul edilmez.

---

## ✅ Şirket Ekleme Kriterleri

Listeye önerilen her şirketin aşağıdaki kriterleri karşılaması gerekir:

1. **Yetenek / Portfolyo Odaklılık veya Çevik Teknoloji Kültürü:** Şirket; GitHub projeleri, TEKNOFEST/yarışma takımları, gömülü/yapay zeka/RF/otonomi alanlarındaki somut mühendislik becerileri veya çevik Ar-Ge yaklaşımıyla öne çıkmalıdır.
2. **Gerçek ve Doğrulanabilir Bağlantı:** Şirketin aktif, çalışan ve resmi bir web sitesi (HTTPS) bulunmalıdır.
3. **Savunma / Havacılık / Çift Kullanımlı (Dual-Use) İlgisi:** Savunma sanayii ana yüklenicilerine alt sistem, yazılım, donanım veya Ar-Ge çözümü sağlayan ya da çift kullanımlı (dual-use) ileri teknoloji geliştiren bir firma olmalıdır.
4. **Spam ve Reklam Yasağı:** Yalnızca tanıtım/reklam amaçlı, teknik derinliği veya savunma ekosistemi bağlantısı doğrulanamayan girdiler kabul edilmez.

---

## 🛠️ Pull Request (PR) ile Şirket Ekleme Adımları

Yeni bir şirket eklemek veya mevcut bir kaydı güncellemek için şu adımları izleyin:

### 1. Depoyu Fork'layın ve Klonlayın

```bash
git clone https://github.com/<kullanici-adiniz>/savunma-arka-kapi.git
cd savunma-arka-kapi
git checkout -b sirket/<sirket-adi>
```

### 2. İlgili Kategori JSON Dosyasını Düzenleyin

Şirket verileri `data/companies/` dizini altında kategori bazlı JSON dosyalarında tutulur (`data/companies/<kategori>.json`).

- Eklemek istediğiniz şirkete en uygun kategori dosyasını açın.
- Mevcut kayıtların şemasını (alan adları, veri tipleri, etiket formatı) birebir takip ederek yeni şirketi ekleyin.
- Türkçe karakterlerin düzgün kodlandığından (UTF-8) ve geçerli JSON sözdizimi kullandığınızdan emin olun.

### 3. Doğrulama, Katalog ve İstatistik Betiklerini Çalıştırın

PR göndermeden önce verilerin şemaya uygun olduğunu doğrulamak, katalog/CSV/istatistik çıktılarını güncellemek ve birim testlerini çalıştırmak için aşağıdaki komutları çalıştırın:

```bash
python scripts/validate_data.py
python scripts/build_catalog.py
python scripts/stats.py
python -m unittest discover -s tests -v
```

- `validate_data.py`: Tüm 8 kategori JSON dosyasını (`ai-autonomy`, `ew-rf-comms`, `embedded-avionics`, `naval-space-aerospace`, `robotics-mechatronics-power`, `cyber-simulation-software`, `optics-laser-sensors`, `land-systems-testing`) şema, URL ve benzersiz ID/ad/alan adı kurallarına göre kontrol eder.
- `build_catalog.py`: Web arayüzü ve dokümantasyon için `docs/site/companies.json`, `docs/site/companies.csv` ve `docs/tum-sirketler.md` dosyalarını derler.
- `stats.py`: `docs/istatistikler.md` ekosistem analiz raporunu günceller.
- `tests/test_pipeline.py`: Tüm veri ve derleme hattı için birim testlerini çalıştırır.

> **Not:** Python 3.10+ kullanmanız önerilir. Tüm komutlar harici paket gerektirmeden hatasız (`exit code 0`) tamamlanmalıdır.

### 4. Değişiklikleri Commit Edin ve PR Açın

```bash
git add data/companies/ docs/site/companies.json docs/site/companies.csv docs/tum-sirketler.md docs/istatistikler.md
git commit -m "feat: <Şirket Adı> eklendi"
git push origin sirket/<sirket-adi>
```

Ardından GitHub üzerinden `main` dalına bir **Pull Request** açın ve PR şablonundaki kontrol listesini eksiksiz doldurun. GitHub Actions CI iş akışı (`validate.yml`) verilerinizi otomatik olarak test edecektir.

---

## 📝 Kod Yazmadan Öneri Göndermek İsterseniz

JSON düzenlemek veya PR açmak için vaktiniz yoksa, GitHub Issues üzerinden hazır formlarımızı kullanabilirsiniz:

- **Yeni Şirket Önerisi:** `Issues` → `New Issue` → **Şirket Ekleme Önerisi**
- **Bilgi Güncelleme / Düzeltme:** `Issues` → `New Issue` → **Şirket Bilgisi Güncelleme**

---

## 📜 Davranış Kuralları

Bu depoya katkıda bulunan herkes [Davranış Kuralları (CODE_OF_CONDUCT.md)](CODE_OF_CONDUCT.md) belgesine uymayı kabul eder.
