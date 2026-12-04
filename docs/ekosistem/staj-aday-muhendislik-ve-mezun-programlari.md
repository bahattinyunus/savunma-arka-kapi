# 🎓 Staj, Aday Mühendislik ve Yeni Mezun Giriş Rehberi

Türkiye'de mühendislik öğrencilerinin çoğu savunma sanayiine girişi 4. sınıfın baharında, büyük ana yüklenicilerin kapısında tek bir online başvuru formuna sıkıştırır. Ortalama 3.00'ün altındaysa veya belirli üniversite/sıralama kutucuklarına uymuyorsan sistem daha insan gözü görmeden seni eler.

Oysa oyunu **2. sınıfın yazından itibaren Teknokent alt yüklenicileri üzerinden** kuran öğrenciler için senaryo tamamen farklıdır:
- Mezun olmadan **1–2 yıllık gerçek savunma Ar-Ge tecrübesi** biriktirirsin,
- Okul döneminde haftada 2–3 gün **Aday Mühendis (Part-Time)** olarak hem maaş alır hem çalışan ürüne kod/donanım eklersin,
- Mezuniyet töreninden önce aynı firmadan (veya referansıyla bir üst ligden) **tam zamanlı iş teklifin** cebinde olur.

Bu rehber; GNO filtresine takılmadan 2., 3. ve 4. sınıfta staj ve Aday Mühendislik kapısını nasıl açacağını, **Eylül–Haziran yıllık takvimini**, **Teknokent kariyer portallarını** ve 20 günlük zorunlu yaz stajını kalıcı teklife çeviren **"İlk 10 Gün" protokolünü** adım adım anlatır.

---

## 1. Ana Yüklenici Programları vs. Teknokent Alt Yüklenicileri

İki kulvarın kuralları tamamen farklıdır. Zamanını nereye harcayacağını bilerek hareket et:

| Kriter | Ana Yüklenici Aday Mühendislik Programları | Teknokent Alt Yüklenicileri & Kuluçka Firmaları |
| :--- | :--- | :--- |
| **Hedef Sınıf** | Genellikle 3. sınıf sonu / 4. sınıf (son sınıf ağırlıklı) | **2., 3. ve 4. sınıf** (yetenek göstergesi yeterliyse erken başlar) |
| **GNO / Sıralama Filtresi** | Çoğunlukla katı (genelde 2.75–3.00+ GNO ve üniversite havuzu) | **Esnek / Yok.** Çalışan GitHub reposu, TEKNOFEST veya lab çıktısı GNO'nun önüne geçer |
| **Başvuru Penceresi** | Yılda 1–2 sabit kurumsal dönem (kaçırırsan 1 yıl beklersin) | **Yıl boyu açık** (yeni proje/ihale alındığı hafta ihtiyaç doğar) |
| **İlk İşin Ne Olur?** | Kurumsal oryantasyon, test dokümanı, yardımcı görevler | Doğrudan **alt sistem kodlama, PCB revizyonu, bench test veya Edge-AI pipeline** |
| **Hızlı Dönüşüm Kaldıracı** | Yüksek marka bilinirliği, standartlaşmış mezun geçişi | Düşük bürokrasi; takım liderinin tek "evet"i ile part-time ve mezuniyet teklifi |

> [!TIP]
> **Sınıfa Göre Gerçekçi Pozisyonlama:**
> - **2. Sınıf:** *"Sistemi baştan tasarlarım"* deme; **test otomasyonu, veri toplama/etiketleme, bench kurulumu, basit STM32/Python araçları** ile ekibin yükünü alacağını göster.
> - **3. Sınıf:** Tek başına bir **alt modülü** (ROS2 düğümü, sürücü, FPGA modülü, TensorRT benchmark) uçtan uca sahiplenebileceğini kanıtla.
> - **4. Sınıf:** Bitirme projeni veya **TÜBİTAK 2209-B** çalışmanı firmanın gerçek bir Ar-Ge problemiyle birleştir; haftada 2–3 gün Aday Mühendis olarak başlayıp mezuniyette tam zamanlıya geç.

---

## 2. Yıllık Başvuru ve Hazırlık Takvimi (Eylül – Haziran)

Savunma sanayiinde staj ve Aday Mühendislik **Mayıs ayında aranmaz**. Mayıs'ta arayan öğrenci artakalan kontenjanlara başvurur; oyunu kuran öğrenci Eylül'de vitrini dizer, Mart'ta teklifi alır.

```mermaid
flowchart LR
    S1["Eylül – Ekim<br/>Portfolyo Sprinti & Güz Part-Time"] --> S2["Kasım – Aralık<br/>2209-B & Kuluçka Demo Dalgası"]
    S2 --> S3["Ocak – Şubat<br/>Sömestr Hazırlığı & Bahar Aday Müh."]
    S3 --> S4["Mart – Nisan<br/>ALTIN YAZ STAJI PENCERESİ"]
    S4 --> S5["Mayıs – Haziran<br/>SGK Evrakları & Son Kontenjanlar"]
    S5 --> S6["Temmuz – Ağustos<br/>İlk 10 Gün Protokolü & Dönüşüm"]
```

| Dönem | Piyasada Ne Olur? | Senin Somut Hamlen |
| :--- | :--- | :--- |
| **Eylül – Ekim** | Üniversiteler açılır; güz dönemi **Aday Mühendislik** kadroları ve **TÜBİTAK 2209-A/B** hazırlıkları başlar. | TEKNOFEST veya yazdan kalan 1 projeni temizle, README + demo video ekle. Ekim bitmeden 5–8 Teknokent firmasına güz part-time veya 2209-B teklifi gönder. |
| **Kasım – Aralık** | İTÜ Çekirdek Big Bang ve Teknokent demo günleri yapılır; yatırım/hibe alan derin teknoloji ekipleri ilk öğrencilerini arar. | Demo günlerinde ödül/yatırım alan 10 savunma/derin teknoloji girişimini listele; kurucularına tebrik + kısa teknik portfolyo mesajı at. Ana yüklenicilerin kış programlarını takip et. |
| **Ocak – Şubat** | Bahar dönemi Aday Mühendislik alımları açılır; **Savunma Kariyer (Milli Yetkinlik Hamlesi)** ve Ulusal Staj Programı takvimleri hareketlenir. | Sömestr tatilinde 2 haftalık yoğun bir GitHub sprinti yap. Hedef 25 Teknokent firmasının listesini ([Tüm Şirketler](../tum-sirketler.md)) ve teknik liderlerini çıkar. |
| **Mart – Nisan** *(En Kritik)* | Teknokent KOBİ'leri yaz stajyeri kontenjanlarını ve proje bütçelerini netleştirir. Kurumsal yaz stajı ilanları kapanmaya başlar. | **Her hafta 5–8 hedefli soğuk e-posta/DM** gönder. Tek sayfalık kanıt odaklı CV'ni ve çalışan proje videonu ekle; *"zorunlu staj sigortamı üniversitem karşılıyor"* bilgisini mutlaka yaz. |
| **Mayıs – Haziran** | Kontenjanların çoğu dolmuştur; ancak son dakika iptal olan veya yeni ihale alan firmalarda acil boşluklar çıkar. | Seçilen firma için okulun staj onay/SGK evraklarını sınav haftasından önce tamamla. Hâlâ yer arıyorsan Teknopark içi küçük firmalara (10–40 kişi) doğrudan e-posta at. |

---

## 3. Teknokent Kariyer Portalları ve Ekosistem Kanalları

Kariyer.net veya genel ilan sitelerinde savunma KOBİ'lerinin staj ilanlarının yarısı bile yer almaz. İlanlar ve şirket rehberleri doğrudan **Teknokent portalları, kümelenme listeleri ve SSB platformlarında** döner:

| Platform / Merkez | Erişim Adresi | Buradan Nasıl Sonuç Alırsın? |
| :--- | :--- | :--- |
| **İTÜ ARI Teknokent Kariyer** | [kariyer.ariteknokent.com.tr](https://kariyer.ariteknokent.com.tr) | Türkiye'nin en aktif ortak teknokent ilan portalı. Yarı zamanlı ve stajyer ilanlarında filtreler hafiftir; İTÜ dışı öğrenciler de başvurabilir. |
| **Savunma Kariyer (SSB)** | [savunmakariyer.com](https://www.savunmakariyer.com) | Eski *Vizyoner Genç* altyapısı; SSB Milli Yetkinlik Hamlesi kapsamında ana ve alt yüklenicilerin staj, aday mühendislik ve KÖK programlarını toplar. |
| **ODTÜ Teknokent & TSSK** | [odtuteknokent.com.tr](https://odtuteknokent.com.tr) · [tssk.org.tr](https://tssk.org.tr) | ODTÜ Teknokent Firma Rehberi + **TSSK üye listesi**, saf Ar-Ge yapan Ankara savunma firmalarının en net dizinidir. İlan yoksa bile web sitelerindeki `/kariyer` ve teknik ekibe yaz. |
| **Teknopark İstanbul & Cube** | [teknoparkistanbul.com.tr](https://www.teknoparkistanbul.com.tr) · [cubeincubation.com](https://www.cubeincubation.com) | Pendik hattında denizcilik, İHA, SATCOM, FPGA ve kuluçka girişimleri. Cube Incubation firmaları 2./3. sınıf öğrencilerine en hızlı geri dönen gruptur. |
| **Bilkent Cyberpark** | [cyberpark.com.tr](https://www.cyberpark.com.tr) | Radar, EH, siber güvenlik ve aviyonik firmalarının yoğunlaştığı merkez; firma rehberinden savunma şirketlerinin kendi kariyer sayfalarını tara. |
| **Hacettepe Teknokent** | [hacettepeteknokent.com.tr](https://www.hacettepeteknokent.com.tr) | EH, RF sinyal işleme ve aerostat/kontrol firmaları. Aday rekabeti ODTÜ/İTÜ çevresine göre daha düşüktür; part-time alıma açıktır. |
| **Teknopark Ankara & OSSA** | [teknoparkankara.com.tr](https://www.teknoparkankara.com.tr) · [ostimsavunma.org](https://www.ostimsavunma.org) | İvedik/OSTİM hattında uygulamalı elektronik, kablaj, İHA ve mekanik KOBİ'ler. Ellerini kirletmekten çekinmeyen öğrenciyi hemen atölyeye/laba alırlar. |
| **Bilişim Vadisi** | [bilisimvadisi.com.tr](https://bilisimvadisi.com.tr) | Gebze'de çift kullanımlı (dual-use) AI, otonomi, RTOS ve siber güvenlik merkezleri. Açık kaynak ve otomotiv/robotik köprüsü güçlüdür. |
| **Eskişehir ATAP & ESAC** | [atap.com.tr](https://www.atap.com.tr) · [esac.org.tr](http://www.esac.org.tr) | Havacılık motorları, yapısal parçalar, CFD/FEA ve test otomasyonu. Eskişehir çevresinde nitelikli yazılım/elektronik öğrencisi kıymetli görülür. |
| **Teknopark İzmir & ULUTEK** | [teknoparkizmir.com.tr](https://www.teknoparkizmir.com.tr) · [ulutek.com.tr](https://ulutek.com.tr) | İzmir'de fotonik/kuantum/EH spin-off'ları; Bursa'da askeri araç alt sistemleri ve elektromekanik firmaları. |
| **SAHA İstanbul & SAHA Akademi** | [sahaistanbul.org.tr](https://www.sahaistanbul.org.tr) | 1.000+ üye firma kataloğu ve SAHA Girişim startupları; sektörel eğitim ve staj eşleştirmeleri için takip et. |

> [!IMPORTANT]
> **Zorunlu Staj SGK Kozu (KOBİ'leri İkna Eden Cümle):** 20–30 iş günlük zorunlu üniversite yaz stajlarında stajyerin iş kazası/meslek hastalığı sigorta primi (SGK) **üniversite tarafından ödenir**. Küçük bir Teknokent firmasına yazarken bunu baştan belirtmek, bütçe ve İK onayı bariyerini anında kaldırır.

---

## 4. "İlk 10 Gün" Protokolü: 20 Günlük Stajı Aday Mühendisliğe Çevirmek

Zorunlu yaz stajı sadece **20 iş günüdür (4 hafta)**. İlk haftayı "IT bilgisayar versin, bana doküman atsınlar" diye bekleyerek geçirirsen, 20. gün geldiğinde elinde hiçbir somut çıktı olmaz ve stajın ardından "teşekkürler, okulda başarılar" e-postasıyla uğurlanırsın.

Amacın **ilk 10 iş gününde ekibin gözünde "masraf çıkaran stajyer" değil, "gerçek iş yükünü azaltan genç mühendis"** konumuna geçmektir:

### 0. Gün (Staja Başlamadan 5–7 Gün Önce)
- Seni kabul eden teknik lidere kısa bir e-posta at:
  *"Pazartesi başlıyorum. İlk günden vakit kaybetmemek adına ofiste/projede kullandığınız temel işletim sistemi, derleyici/IDE, simülasyon ortamı veya ön okuma dokümanları varsa önceden kurup incelemek isterim."*
- Bu tek mesaj, çoğu kıdemli mühendisin bir stajyerden duyduğu en nadir ve en olumlu cümledir.

### 1–2. Gün: Sürtünmesiz Kurulum + "Kimsenin Vakit Bulamadığı İş"
- Geliştirme ortamını mümkün olduğunca kendin kur; takıldığın yerleri tek tek mesaj atmak yerine **2 saat araştırıp 3 maddelik toplu ve net soru** olarak sor.
- Mentörüne şunu söyle: *"Büyük mimari görevden önce, ekibin backlog'unda kimsenin vakit bulamadığı ama can sıkan küçük bir iş (ör. bozuk test scripti, log ayrıştırıcı, eksik CMake/Docker kurulumu, basit birim testi) varsa hemen onunla başlayabilirim."*

### 3–5. Gün: İlk Çalışan Teslimat (İlk PR / Ölçüm)
- **İlk haftanın cuma akşamı gelmeden** mutlaka somut, doğrulanmış bir çıktı teslim et: bir Pull Request, ölçülmüş bir gecikme/güç tablosu, düzeltilmiş bir hata veya çalışan bir donanım test düzeneği.
- Çıktıyı *"Yaptım"* diye değil, **ölçüm kanıtıyla** paylaş: *"X scriptindeki bellek sızıntısını çözdüm; 10.000 pakette CPU yükü %18'den %7'ye düştü, logları şurada."*

### 6–10. Gün: Mikro Sahiplik ve Günlük 3 Cümlelik Rapor
- İlk küçük işi temiz bitirdiğin için 2. haftada ekip sana daha gerçek bir modülün ucunu verecektir. Bu modülü uçtan uca sahiplen.
- Mentörün sormadan her 2–3 günde bir (veya haftalık) **3 cümlelik net güncelleme** ver:
  1. Ne bitti / ne test edildi?
  2. Nerede risk veya darboğaz var (ve kendi çözüm önerin ne)?
  3. Sıradaki adım ne?

### 11–18. Gün: Görünür Demo ve Temiz Devir
- Stajın son haftasına girerken yaptığın işi mutlaka **5 dakikalık bir demo veya tek sayfalık teknik not** haline getir. Sadece mentörün değil, takım liderinin/CTO'nun da senin ne ürettiğini görmesini sağla.
- Kodun ve testlerin arkasında temiz `README.md` ve tekrar çalıştırılabilir komutlar bırak.

### 19–20. Gün: Dönüşüm Görüşmesi (Asla Sormadan Çıkma!)
- Stajın bitmesine **2 gün kala** takım liderinden 10 dakikalık geri bildirim görüşmesi iste ve doğrudan teklif et:
  > *"Bu 4 haftada [üzerinde çalıştığın modül] tarafında ekiple çalışmak benim için çok verimliydi. Önümüzdeki dönem ders programımı haftada 2–3 gün tam gün ofise gelebilecek şekilde ayarlayabiliyorum. Yaptığım işin devamını getirmek için Aday Mühendis (part-time) olarak ekibe destek vermeye devam etmem mümkün olur mu?"*

> [!WARNING]
> **En Büyük Hata:** *"Onlar beğendiyse zaten kendileri teklif eder"* diye düşünmektir. Teknokent ekiplerinde liderler proje teslim telaşında olduğu için senin müsaitlik durumunu takip etmez; **sen sormazsan konu kapanır.**

---

## 5. Öğrenciler İçin Hazır Soğuk E-posta & LinkedIn Şablonları

Bu şablonlarda **GNO yazılmaz** (3.30+ değilse dikkat dağıtmaya gerek yok). Konu satırı net, içerik 120–160 kelime arasında ve ilk saniyeden itibaren **çalışan teknik kanıt** içerir.

*(Hedef teknik liderleri LinkedIn Boolean aramasıyla nasıl bulacağını görmek için: [🚪 Teknik Lidere Ulaşma Rehberi](../rehber/teknik-lidere-ulasma.md))*

### Şablon A: 2./3. Sınıf — Yaz Stajı & Part-Time Aday Mühendislik Talebi

```text
Konu: Yaz Stajı / Aday Mühendislik — [Alan: Gömülü C / ROS2 / FPGA] ([Üniversite Adı], [Sınıf]. Sınıf)

Merhaba [İsim] Bey/Hanım,

[Üniversite Adı] [Bölüm] [2./3.] sınıf öğrencisiyim. [Şirket Adı]'nın [web sitesinden/LinkedIn'den gördüğüm ürün/alan, örn: taktik İHA otopilotu / askeri haberleşme kartları] üzerindeki çalışmalarını yakından takip ediyorum.

Teorik derslerin yanında doğrudan çalışan sistemler geliştirmeye odaklanıyorum. Yakın zamanda kendi başıma/ekip içinde geliştirdiğim 2 somut çalışma:
• [Proje 1 — örn: STM32F4 üzerinde DMA + FreeRTOS tabanlı 500 Hz IMU telemetri sürücüsü]: [GitHub Linki]
• [Proje 2 — örn: Jetson üzerinde TensorRT FP16 hedef takip demosu (65 FPS)]: [GitHub / 30 sn Demo Video Linki]

[Tarih Aralığı, örn: Temmuz–Ağustos] döneminde 20 iş günlük zorunlu yaz stajımı (SGK primi üniversitem tarafından karşılanmaktadır) ekibinizin gerçek bir test, doğrulama veya alt modül yükünü omuzlayarak yapmak; verimli geçerse güz döneminde haftada 2–3 gün Aday Mühendis olarak devam etmek istiyorum.

Uygun görürseniz 1 sayfalık özgeçmişimi ve kısa bir teknik tanışma için müsaitlik bilgimi paylaşmak isterim.

Saygılarımla,
[Ad Soyad]
GitHub: [link] | LinkedIn: [link] | Tel: [numara]
```

### Şablon B: 4. Sınıf — Bitirme Projesi / TÜBİTAK 2209-B + Aday Mühendislik

```text
Konu: [Alan] Aday Mühendislik & Sanayi Odaklı Bitirme Projesi — [Ad Soyad]

Merhaba [İsim] Bey/Hanım,

[Üniversite Adı] [Bölüm] son sınıf öğrencisiyim. Mezuniyet yılımda ders yüküm hafif olduğu için haftada [3 gün] tam zamanlı sahada/ofiste çalışabilecek durumdayım.

[Şirket Adı]'nın [spesifik ürün/teknoloji alanı] odağına paralel olarak [kullandığın yığın: örn. Verilog/AXI-Stream veya C++20/ROS2] tarafında aktif geliştirme yapıyorum. Güncel benchmark ve kod örneklerim burada yer alıyor: [GitHub Linki].

Ekibinizde hem Aday Mühendis olarak günlük mühendislik işlerine (test, entegrasyon, sürücü/algoritma geliştirme) destek verebileceğim hem de mümkünse bitirme projemi / TÜBİTAK 2209-B çalışmamı firmanızın açık bir Ar-Ge problemi üzerine kurgulayabileceğim bir iş birliği için 10 dakikalık kısa bir görüşme yapabilir miyiz?

Saygılarımla,
[Ad Soyad] | [GitHub] | [LinkedIn]
```

### Şablon C: Staj Sonrası Kapanış ve Part-Time Geçiş Takibi

```text
Konu: Yaz Stajı Değerlendirmesi ve Güz Dönemi Part-Time Devam Hk.

Merhaba [İsim] Bey/Hanım,

[Şirket Adı] [Ekip Adı] bünyesindeki staj sürecim boyunca [üzerinde çalıştığın modül/test] tarafında bana verdiğiniz güven ve teknik geri bildirimler için çok teşekkür ederim. Geliştirdiğim kodun dokümantasyonunu ve test sonuçlarını [repo/doküman yolu] altında güncelleyip teslim ettim.

Güz döneminde ders programımı [Salı–Çarşamba–Cuma] günleri tam gün ofiste olabilecek şekilde düzenledim. Üzerinde çalıştığımız [modül/proje adı] hattının bir sonraki fazında ekibe Aday Mühendis olarak destek vermeye devam etmek isterim.

Ekibin yeni dönem planlaması netleştiğinde kısa bir değerlendirme yapabilirsek çok sevinirim. İyi çalışmalar dilerim.

Saygılarımla,
[Ad Soyad]
```

---

## ✅ Hızlı Uygulama Kontrol Listesi

- [ ] **Tek sayfalık "Kanıt Odaklı" CV'ni hazırla:** GNO 3.00 altındaysa en alta al veya yazma; çalışan projeler ve ölçülebilir metrikler en üstte olsun ([Şablonlar](../sablonlar/cv-ve-basvuru-sablonlari.md)).
- [ ] **Şehir ve alanına göre 20–30 hedef Teknokent firması seç:** ([Tüm Şirketler Kataloğu](../tum-sirketler.md) ve [Teknokentler Rehberi](./teknokentler-ve-kumelenmeler.md)).
- [ ] **Şubat–Nisan penceresini kaçırma:** Her hafta 5–8 teknik lidere Şablon A veya B ile ulaş.
- [ ] **20 günlük stajda "İlk 10 Gün" protokolünü uygula:** İlk haftada çalışan PR/ölçüm teslim et, son hafta Aday Mühendislik teklifini bizzat sor.

---

### 🔗 İlgili Rehberler
- [🏆 Yarışmalar, Hibeler ve 2209-B Köprüsü](./yarismalar-ve-hibeler.md) — TEKNOFEST, CTF ve TÜBİTAK 2209-B ile staj/iş kapısı açma.
- [🗺️ Teknokentler ve Savunma Kümelenmeleri](./teknokentler-ve-kumelenmeler.md) — 10 Teknokent ve 5 kümelenmede şirket bulma taktikleri.
- [🚪 Teknik Lidere Ulaşma Rehberi](../rehber/teknik-lidere-ulasma.md) — LinkedIn Boolean aramaları ve soğuk mesaj kuralları.
- [📄 CV, LinkedIn ve Başvuru Takip Şablonları](../sablonlar/cv-ve-basvuru-sablonlari.md) — Tek sayfalık kanıt odaklı CV ve CRM tablosu.
- [💼 Kariyer, Ücret Yapısı ve Güvenlik Soruşturması](../rehber/kariyer-maas-ve-guvenlik-sorusturmasi.md) — Mezuniyet sonrası teklif okuma ve KGB süreci.
