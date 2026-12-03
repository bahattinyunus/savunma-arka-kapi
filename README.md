<p align="center">
  <img src="assets/hero-banner.jpg" alt="Savunma Arka Kapı — Yetenek Odaklı Şirketler Radarı" width="100%" />
</p>

<h1 align="center">🛡️ Savunma Arka Kapı</h1>

<p align="center">
  <strong>Savunma Sanayii: Yetenek Odaklı Şirketler Radarı & Açık Mühendislik Ekosistemi</strong><br />
  <em>Diploma veya YKS sıralaması değil; GitHub profili, çalışan kod, donanım prototipi ve saha tecrübesi.</em>
</p>

<p align="center">
  <a href="docs/tum-sirketler.md"><img src="https://img.shields.io/badge/Şirket_Radarı-90_Doğrulanmış_Şirket-10b981?style=for-the-badge" alt="90 Doğrulanmış Şirket" /></a>
  <a href="docs/site/index.html"><img src="https://img.shields.io/badge/İnteraktif_Radar-Web_+_CSV-06b6d4?style=for-the-badge" alt="İnteraktif Web Radarı" /></a>
  <a href="docs/mulakat/teknik-mulakat-soru-bankasi.md"><img src="https://img.shields.io/badge/Mülakat_Bankası-27_Kıdemli_Soru-8b5cf6?style=for-the-badge" alt="27 Kıdemli Mülakat Sorusu" /></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/Katkıya_Açık-PR_Gönder-f59e0b?style=for-the-badge" alt="PR Gönder" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Lisans-MIT-64748b?style=for-the-badge" alt="MIT Lisans" /></a>
</p>

<p align="center">
  <a href="#-vizyon-ve-motivasyon">Vizyon</a> •
  <a href="#-şirket-kategorileri-90-şirket">90 Şirket</a> •
  <a href="#-interaktif-şirket-radarı-ve-csv">Web Radarı</a> •
  <a href="#-ekosistem-mülakat-ve-açık-kaynak-araçlar">Ekosistem & Mülakat</a> •
  <a href="#-mühendislik-ve-kariyer-rehberleri">Rehberler</a> •
  <a href="#-nasıl-katkı-sağlanır">Katkı Sağla</a>
</p>

---

Bu depo (**Savunma Arka Kapı**), ASELSAN, HAVELSAN, ROKETSAN, TUSAŞ ve BAYKAR gibi ana yüklenici devlerin katı akademik filtrelerine (ilk 15.000 üniversite sıralaması, 3.0+ not ortalaması) takılan ancak **sahada, hackathonlarda ve laboratuvarlarda gerçek işi üreten yetenekli mühendisler ve alaylı geliştiriciler** için hazırlanmıştır.

Amacımız; diplomaya veya YKS sıralamasına değil, **GitHub profiline, yazılan C++ / Python / VHDL koduna, Edge-AI optimizasyonlarına, ROS2 mimarilerine, RF/SDR deneyimine, CAD/FEA analizlerine ve TEKNOFEST/takım tecrübelerine** değer veren savunma sanayii alt yüklenicilerini (*sub-contractors*) ve niş teknoloji firmalarını haritalandırmaktır.

---

## 🎯 Vizyon ve Motivasyon

<p align="center">
  <img src="assets/ecosystem-radar.jpg" alt="Savunma Sanayii Ekosistem Radarı — Ana Yükleniciler ve Çevik Alt Yüklenici Ağı" width="100%" />
</p>

Savunma sanayiinin görünmeyen kahramanları **alt yükleniciler ve teknokent teknoloji firmalarıdır**. Bir otonom su üstü aracının (İDA), bir elektronik harp podunun, bir küp uydunun veya bir sürü İHA'nın beyni, genellikle ana devlerin etrafında kümelenmiş 30–250 kişilik çevik mühendislik şirketlerinde geliştirilir.

Eğer;

- Üniversite sınavında ilk 15.000'e girmemiş ama **NVIDIA Jetson üzerinde CUDA / TensorRT** ile harikalar yaratıyorsanız,
- Not ortalamanız 2.50 ama **otonom sistemler, gömülü RTOS, FPGA, RF/SDR veya Siber Güvenlik** üzerine çalışan kodlarınız GitHub'da yıldız alıyorsa,
- Kurumsal hiyerarşiden ziyade **ürün sahiplenen, doğrudan sahaya kod/donanım çıkaran** çevik ekiplerde inisiyatif almayı seviyorsanız,

**Bu radar sizin için.**

---

## 🏢 Şirket Kategorileri (90 Şirket)

<p align="center">
  <img src="assets/domains-grid.jpg" alt="Savunma Teknolojileri Teknik Kulvarları" width="100%" />
</p>

Veritabanı **6 ana teknik kulvarda 90 benzersiz, doğrulanmış şirket** içerir ve tek kaynak (*single source of truth*) olarak [`data/companies/`](data/companies/) altındaki JSON dosyalarından beslenir. Tüm şirketlerin tek tabloda birleştirilmiş listesi için: **[📋 Tüm Şirketler Kataloğu (`docs/tum-sirketler.md`)](docs/tum-sirketler.md)** · **[📊 Ekosistem İstatistikleri (`docs/istatistikler.md`)](docs/istatistikler.md)** · **[📥 Excel/CSV İndir (`docs/site/companies.csv`)](docs/site/companies.csv)**

| Kategori | Şirket | Öne Çıkan Şirketler | Katalog & Veri |
| :--- | :---: | :--- | :--- |
| **🧠 Yapay Zeka, Uç Bilişim (Edge-AI) ve Otonomi** | **15** | Kuartis, OpenZeka, Büyütech, Titra, DASAL, ASİSGUARD, ESEN Sistem, Milvus Robotics, Desistek | [Katalog](docs/kategoriler/yapay-zeka-ve-otonomi.md) · [JSON](data/companies/ai-autonomy.json) |
| **⚡ Elektronik Harp, Haberleşme, RF ve Siber** | **15** | Pavotek, CTech, SDT, Tualcom, EHSİM, Meteksan, ULAK, RFTR, Harp Arge, Procenne, Labris | [Katalog](docs/kategoriler/elektronik-harp-ve-haberlesme.md) · [JSON](data/companies/ew-rf-comms.json) |
| **💻 Gömülü Sistemler, Aviyonik ve FPGA** | **15** | MilSOFT, YALTES, ElectraIC, Yongatek, Mikro-Tasarım, Simsoft, BİTES, AYESAŞ, KoçSavunma, Savronik | [Katalog](docs/kategoriler/gomulu-sistemler-ve-aviyonik.md) · [JSON](data/companies/embedded-avionics.json) |
| **🚀 Deniz, Uzay ve Havacılık Sistemleri** | **15** | Plan-S, Fergani Uzay, DeltaV, Hello Space, GUMUSH, ARES, Sefine, Yonca, Kale Arge, TRMotor, Lentatek | [Katalog](docs/kategoriler/deniz-uzay-ve-havacilik.md) · [JSON](data/companies/naval-space-aerospace.json) |
| **🦾 Robotik, Mekatronik, Malzeme ve Güç** | **15** | FİGES, BİAS, ASPİLSAN, Pomega, Repkon, Nurol Teknoloji, MİLMAST, Best Grup, Robonik, AKINROBOTICS | [Katalog](docs/kategoriler/robotik-mekatronik-ve-enerji.md) · [JSON](data/companies/robotics-mechatronics-power.json) |
| **🔐 Siber Güvenlik, Simülasyon ve Kritik Yazılım** | **15** | Picus Security, SOCRadar, Brandefense, BGA, Privia, Malwation, Berqnet, SimBT, Simularge, Numesys, OBSS | [Katalog](docs/kategoriler/siber-guvenlik-ve-simulasyon.md) · [JSON](data/companies/cyber-simulation-software.json) |

---

## 📡 İnteraktif Şirket Radarı ve CSV

[`docs/site/`](docs/site/) klasöründe dış bağımlılığı olmayan, **GitHub Pages** uyumlu karanlık tema bir **İnteraktif Şirket Radarı** yer alır:

- **90 şirket** içinde anlık Türkçe arama (şirket adı, şehir, teknokent, odak alanı, teknoloji yığını) ve **canlı kategori telemetri çubuğu**
- **🎯 Beceri Eşleştirici:** Kendi yeteneklerini (`C++, ROS2, TensorRT, FPGA, STM32`) girerek şirketlerle yüzdelik (`%`) uyum skorunu gör
- **⚖️ Yan Yana Karşılaştırma:** En fazla 3 şirketi seçip odak alanları, teknoloji yığını ve çalışma kültürünü tek tabloda kıyasla
- **6 kategori**, şehir, çalışma modeli (Ofis / Hibrit), çoklu teknoloji etiketi ve **paylaşılabilir URL filtreleri** (`?cat=...&city=...&skills=...`)
- **🎯 Hedef Listem** (`localStorage`) + **📋 Markdown Kopyala** + **⚡ Kişiselleştirilmiş Arka Kapı Mesaj Taslağı** + **📥 Excel CSV İndir**

Yerel web radarı veya terminal radarı için:

```bash
# Web radarı (http://localhost:8000)
python -m http.server 8000 --directory docs/site

# 💻 Terminal Radarı (tarayıcı açmadan arama, beceri eşleştirme, soğuk mesaj)
python scripts/radar_cli.py search --city Ankara --tech ROS2
python scripts/radar_cli.py match --skills "C++,ROS2,CUDA" --top 5
python scripts/radar_cli.py outreach kuartis
```

> **GitHub Pages ile otomatik yayın:** [`.github/workflows/pages.yml`](.github/workflows/pages.yml) iş akışı, `data/`, `docs/site/` veya `scripts/` güncellendiğinde `docs/site` içeriğini **GitHub Pages** üzerine otomatik dağıtır.

---

## 🌐 Ekosistem, Mülakat ve Açık Kaynak Araçlar

| Modül | İçerik Özeti |
| :--- | :--- |
| **[⚔️ Teknik Mülakat Soru Bankası](docs/mulakat/teknik-mulakat-soru-bankasi.md)** | C/C++/RTOS, Edge-AI/ROS2, RF/DSP/FPGA ve Saha Sistem Tasarımı kulvarlarında **27 kıdemli seviye soru-cevap** (kod örnekli ve açılır/kapanır cevaplı). |
| **[🏙️ Teknokentler ve Savunma Kümelenmeleri](docs/ekosistem/teknokentler-ve-kumelenmeler.md)** | ODTÜ Teknokent, Bilkent, Hacettepe, Teknopark İstanbul, İTÜ ARI, Bilişim Vadisi, SAHA İstanbul, OSSA, HAB ve ESAC için **"Arka Kapı Taktikleri"**. |
| **[🏆 Yarışmalar ve Hibeler Köprüsü](docs/ekosistem/yarismalar-ve-hibeler.md)** | TEKNOFEST, **TÜBİTAK 2209-B (sanayi danışmanıyla kapı açma)**, 1512 BİGG, SSB Savunma Kariyer ve CTF yarışmalarından işe geçiş takvimi. |
| **[🧰 Açık Kaynak Araçlar ve Donanım Kartları](docs/kaynaklar/acik-kaynak-araclar.md)** | 7 teknik alanda **51 doğrulanmış açık kaynak araç** (ROS2, PX4, TensorRT, Zephyr, Verilator, GNU Radio, Ghidra) ve bütçe dostu donanım kartları. |
| **[📊 Ekosistem İstatistikleri](docs/istatistikler.md)** | 90 şirketin şehir, ölçek, çalışma modeli ve en çok aranan ilk 20 teknoloji dağılımı (otomatik üretilen canlı analiz). |

---

## 🚀 Mühendislik ve Kariyer Rehberleri

<p align="center">
  <img src="assets/portfolio-blueprint.jpg" alt="Portfolyo ve Mühendislik Yol Haritası" width="100%" />
</p>

Sadece şirket listesi değil, **o kapıdan içeri nasıl gireceğinize** dair 6 somut rehber ve şablon paketi:

| Rehber | İçerik Özeti |
| :--- | :--- |
| **[📂 Portfolyo ve GitHub Rehberi](docs/rehber/portfolyo-ve-github-rehberi.md)** | 30 saniyede teknik lideri etkileyen GitHub profili, donanım/AI/ROS2 projeleri için "Altın Standart" README şablonu ve TEKNOFEST kanıt stratejisi. |
| **[🎯 Teknik Lidere Ulaşma & Mülakat](docs/rehber/teknik-lidere-ulasma.md)** | İK/ATS filtrelerini etik biçimde aşma, LinkedIn & GitHub üzerinden CTO/Team Lead bulma ve **3 hazır Türkçe soğuk mesaj şablonu**. |
| **[📄 CV, LinkedIn & Başvuru Takip Şablonları](docs/sablonlar/cv-ve-basvuru-sablonlari.md)** | GNO/okul filtresine takılmayan 1 sayfalık kanıt odaklı CV şablonu, LinkedIn başlık formülleri, başvuru CRM tablosu ve takip mesajları. |
| **[🗺️ Teknik Yol Haritası](docs/rehber/teknik-yol-haritasi.md)** | Edge-AI/Otonomi, Gömülü/RTOS/FPGA ve Elektronik Harp/RF/SDR için 3 aşamalı beceri matrisi, Mermaid akış şeması ve ücretsiz kaynaklar. |
| **[💡 Açık Kaynak Proje Fikirleri](docs/rehber/acik-kaynak-proje-fikirleri.md)** | CV yerine geçen **12 somut açık kaynak proje planı** (problem tanımı, teknoloji yığını, benchmark/video kanıtı ve hedef şirketler). |
| **[💼 Kariyer, Ücret & Güvenlik Soruşturması](docs/rehber/kariyer-maas-ve-guvenlik-sorusturmasi.md)** | Alt yüklenici vs ana yüklenici dengesi, teknokent vergi istisnası, teklif/sözleşme kontrol listesi, KGB temelleri ve 2–3 yıllık sıçrama planı. |

---

## 🗂️ Depo Yapısı

<p align="center">
  <img src="assets/architecture-diagram.svg" alt="Savunma Arka Kapı Veri ve Otomasyon Mimarisi" width="100%" />
</p>

```text
savunma-arka-kapi/
├── assets/                     # Proje görselleri ve taktik SVG diyagramları
├── data/
│   ├── schema.json             # 6 kategorili şirket veri şeması (JSON Schema Draft-07)
│   └── companies/              # 6 kategori × 15 şirket = 90 doğrulanmış kayıt (JSON)
├── docs/
│   ├── tum-sirketler.md        # Otomatik üretilen 90 şirketlik birleşik katalog
│   ├── istatistikler.md        # Otomatik üretilen şehir/ölçek/teknoloji analizi
│   ├── kategoriler/            # 6 kategori için detaylı Türkçe şirket profilleri
│   ├── ekosistem/              # Teknokentler/kümelenmeler + TEKNOFEST/TÜBİTAK hibeleri
│   ├── mulakat/                # 27 soruluk kıdemli teknik mülakat soru bankası
│   ├── kaynaklar/              # 51 araçlık açık kaynak yazılım & donanım listesi
│   ├── rehber/                 # Portfolyo, ulaşım, yol haritası, proje ve kariyer rehberleri
│   ├── sablonlar/              # Kanıt odaklı CV, LinkedIn ve başvuru CRM şablonları
│   └── site/                   # İnteraktif Şirket Radarı Pro (HTML/CSS/JS + JSON + CSV)
├── scripts/
│   ├── validate_data.py        # Sıfır bağımlılıklı şema, ID, ad ve alan adı doğrulayıcı
│   ├── build_catalog.py        # Birleşik JSON, Markdown ve CSV katalog derleyici
│   ├── export_csv.py           # Excel uyumlu UTF-8 BOM CSV dışa aktarıcı
│   ├── stats.py                # Ekosistem istatistik raporu üreteci
│   └── radar_cli.py            # Terminal radarı (search, match, outreach, random)
├── tests/
│   └── test_pipeline.py        # Veri, CLI ve derleme hattı için stdlib unittest paketi
├── .github/                    # Issue/PR şablonları, CI doğrulama ve Pages workflow'ları
├── CONTRIBUTING.md             # Katkı sağlama rehberi
├── CODE_OF_CONDUCT.md          # Topluluk kuralları ve OPSEC ilkeleri
└── LICENSE                     # MIT Lisansı
```

---

## 🛠️ Nasıl Katkı Sağlanır?

Bu liste toplulukla büyür. Yeni bir şirket eklemek veya mevcut kaydı güncellemek için:

1. **Kolay Yol (Issue):** [Yeni Şirket Öner](https://github.com/bahattinyunus/savunma-arka-kapi/issues/new?template=sirket-ekle.yml) veya [Şirket Güncelle](https://github.com/bahattinyunus/savunma-arka-kapi/issues/new?template=sirket-guncelle.yml) formunu doldurun.
2. **Geliştirici Yolu (PR):**
   - İlgili `data/companies/<kategori>.json` dosyasına şirketi şemaya uygun ekleyin.
   - Aşağıdaki komutlarla doğrulayın ve kataloğu (JSON + Markdown + CSV) yeniden derleyin:
     ```bash
     python scripts/validate_data.py
     python scripts/build_catalog.py
     ```
   - Pull Request açın — GitHub Actions (`validate.yml`) değişikliklerinizi otomatik kontrol eder.

Detaylı kriterler için **[CONTRIBUTING.md](CONTRIBUTING.md)** dosyasını okuyun.

---

## 🔒 OPSEC ve Sorumluluk Notu

> [!IMPORTANT]
> Bu depoda yer alan tüm bilgiler yalnızca **halka açık kaynaklara (OSINT)**, şirketlerin resmi web sitelerine ve açık mühendislik ilanlarına dayanmaktadır. Katkıda bulunurken **gizli, tasnifli, NDA kapsamındaki proje detaylarını, iç tesis bilgilerini veya kişisel verileri** kesinlikle paylaşmayın. Ayrıntılar için [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) dosyasına bakın.

---

> **Not:** Sistem mimarlığına veya derin mühendislik çözümlerine giden yol sadece büyük şirketlerin kurumsal koridorlarından geçmez. Bazen 50 kişilik bir şirketteki sorumluluk, bir devin içindeki tek bir modüle sıkışıp kalmaktan çok daha hızlı tecrübe kazandırır.
