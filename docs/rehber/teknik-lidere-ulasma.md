# 🚪 Teknik Lidere Ulaşma Rehberi (Arka Kapı Playbook)

Türkiye savunma sanayiinde büyük ana yüklenicilerin kariyer portalları çoğu zaman bir **eleme makinesi** gibi çalışır. Başvurduğun an ATS (Applicant Tracking System) yazılımları özgeçmişini şu filtrelere göre otomatik puanlar:
- Üniversite listesi ve YKS sıralaması
- 3.00+ not ortalaması (GNO)
- Anahtar kelime yoğunluğu

Eğer bu kutucuklardan birine uymuyorsan —**Jetson üzerinde kendi TensorRT hattını yazmış veya STM32'de sıfırdan RTOS sürücüsü geliştirmiş olsan bile**— özgeçmişin tek bir mühendisin ekranına düşmeden otomatik ret e-postası alırsın.

**"Arka Kapı" (Direct Technical Outreach)** bu tıkanıklığı etik ve profesyonel biçimde aşma yöntemidir. Torpil veya rica değil; **işi bizzat yapan mühendise, işini kolaylaştıracak teknik kanıtı doğrudan sunmaktır.**

Teknokent'teki 30–150 kişilik alt yüklenicilerde işe alım kararını İK vermez; o projeyi yetiştirmeye çalışan **Takım Lideri, Mühendislik Müdürü veya CTO** verir. Onların derdi diploman değil, kodunun çalışıp çalışmadığıdır.

---

## 1. Etik ve Profesyonel Sınırlar

Arka kapıdan girmek demek insanları spam mesajlarıyla bunaltmak demek değildir. Şu 4 kurala uy:
1. **Hedefli ol:** Aynı kopyala-yapıştır mesajı 50 şirkete atma. Gerçekten çalışmak istediğin 5–10 niş firmayı seç ve ürünlerini incele.
2. **Kanıtla başla, ricayla değil:** "İş arıyorum, şans verin" mesajı silinir. "Şu problemi şu gecikmeyle çözdüm, sizin X ürününüzde benzer mimari gördüm" mesajı okunur.
3. **Zamanına saygı duy:** Mesajın telefondan tek ekranda okunabilecek kısalıkta (100–150 kelime) olsun.
4. **Israrcı olma:** 1 ilk mesaj + (cevap yoksa) 1 nazik takip mesajı. Sonrasında zorlama.

---

## 2. Teknokent Savunma Firmalarındaki Teknik Liderleri Nasıl Bulursun?

İK veya "Talent Acquisition" profillerine değil, doğrudan teknik karar vericilere ulaşacaksın.

### Hedeflenecek Ünvanlar
- `CTO` / `Co-Founder` (30–80 kişilik firmalarda doğrudan teknik liderdir)
- `VP of Engineering` / `Ar-Ge Müdürü` / `Yazılım Direktörü`
- `Engineering Manager` / `Team Lead` / `Tech Lead`
- `Embedded Systems Lead` / `Autonomy Lead` / `Computer Vision Lead` / `FPGA Team Lead`
- `Principal Engineer` / `Staff Engineer` / `Yazılım Mimarı`

### LinkedIn Boolean Arama Taktikleri
LinkedIn arama çubuğuna şirket adını veya Teknokent'i teknik rollerle birleştirerek yaz:

```text
"Kuartis" AND ("Team Lead" OR "CTO" OR "Manager" OR "Lead" OR "Architect")
```
```text
"ODTÜ Teknokent" AND ("ROS2" OR "Embedded" OR "FPGA" OR "TensorRT") AND ("Lead" OR "Manager" OR "CTO")
```
```text
"Teknopark İstanbul" AND ("Gömülü" OR "Otonomi" OR "Elektronik Harp") AND ("Müdürü" OR "Lideri" OR "Lead")
```

### GitHub ve Teknik Topluluk Üzerinden İz Sürme
- **Şirket GitHub Organizasyonları:** Hedeflediğin firmanın GitHub organizasyonuna bak; aktif commit atan mühendisler genellikle ekipteki kilit isimlerdir.
- **Açık Kaynak Ekosistemi:** PX4, ArduPilot, ROS2, Zephyr RTOS, OpenCV veya GNU Radio repolarında issue/PR açan Türkiye merkezli mühendislerin profillerini incele.
- **Konferans / Jüri / Blog Yazarları:** TEKNOFEST jürileri, Teknokent teknik seminer konuşmacıları ve şirketin Medium/LinkedIn teknik yazılarını yazan mühendisler iletişime en açık kişilerdir.

### Mesaj Atmadan Önce 5 Dakikalık Keşif
Mesajı yazmadan önce firmanın web sitesine, YouTube kanalına ve son 3 LinkedIn paylaşımına bak:
- Hangi platformu geliştiriyorlar? (İDA, sürü İHA, akıllı kamera, SDR, taktik switch, simülatör?)
- Hangi teknik darboğazlarla uğraşıyorlar? (Düşük güçte görüntü işleme, zorlu deniz/hava koşullarında haberleşme, gerçek zamanlı görev bilgisayarı?)

Mesajının ilk cümlesinde bu keşfi hissettirmen, cevabın gelme olasılığını 5 kat artırır.

---

## 3. Özelleştirilebilir 3 Türkçe Soğuk Mesaj / E-posta Şablonu

Tüm şablonlar **3 Paragraf Kuralı** ile yazılmıştır:
1. **Bağlam:** Neden sana ve bu şirkete yazıyorum?
2. **Kanıt (Proof of Work):** Somut proje + sayısal metrik + link.
3. **Düşük Sürtünmeli Çağrı:** Uzun bir mülakat değil, 10 dakikalık teknik bir sohbet veya proje geri bildirimi.

---

### Şablon 1: Edge-AI / Otonomi / ROS2 Profili

**Konu (E-posta için):** `Jetson Orin / TensorRT INT8 algılama hattı ve [Şirket Adı] otonomi ekibi`

> Merhaba [İsim] Bey/Hanım,
>
> [Şirket Adı]'nın [ürün/alan, örn: otonom su üstü aracı / uçta görüntü işleme kamerası] üzerindeki çalışmalarını yakından takip ediyorum. Özellikle [spesifik teknik detay, örn: kısıtlı güç bütçesinde gerçek zamanlı hedef takibi] konusundaki yaklaşımınız ilgimi çekti.
>
> Ben de son dönemde NVIDIA Jetson Orin Nano üzerinde ROS2 Humble + C++20 ile uçtan uca bir algılama ve takip hattı geliştirdim. PyTorch FP32 baseline'da 84 ms olan çıkarım süresini TensorRT INT8 kalibrasyonu ve zero-copy GStreamer pipeline ile 12 ms'ye (82 FPS, 10W) düşürdüm. Mimari diyagramı, benchmark tablosu ve demo videosu burada: [GitHub Repo Linki]
>
> Akademik filtrelerden çok sahada çalışan koda değer veren bir ekiple çalışmak istiyorum. Müsait olduğunuz bir zamanda ekibinizin teknik gündemi ve olası bir katkı alanım hakkında 10 dakikalık kısa bir görüşme yapabilir miyiz?
>
> İyi çalışmalar,  
> [Ad Soyad] | [GitHub] | [LinkedIn]

---

### Şablon 2: Gömülü Sistemler / C-C++ / RTOS / FPGA Profili

**Konu (E-posta için):** `STM32H7 DMA/FreeRTOS sürücü mimarisi — [Şirket Adı] gömülü ekibi hakkında`

> Merhaba [İsim] Bey/Hanım,
>
> [Şirket Adı]'nın [ürün/alan, örn: MIL-STD ağ donanımları / aviyonik görev bilgisayarı] alanındaki donanım-yazılım projelerini inceledim. Düşük seviyeli C/C++ ve gerçek zamanlı sistemler üzerine çalışan bir mühendis olarak ekibinizin yaklaşımı bana çok yakın geldi.
>
> Yakın zamanda STM32H7 üzerinde FreeRTOS altında çalışan, dinamik bellek tahsisi (heap) kullanmayan deterministik bir CAN-FD / UART telemetri sürücüsü ve lock-free ring buffer kütüphanesi geliştirdim. DMA + Idle Line Interrupt geçişiyle yüksek baud hızında CPU yükünü %65'ten %4'e indirdim ve logic analyzer ölçümleriyle belgeledim: [GitHub Repo Linki]
>
> [Şirket Adı] bünyesinde gömülü yazılım / donanım tarafında açık pozisyon veya proje bazlı bir ihtiyacınız varsa, teknik olarak nasıl değer katabileceğimi konuşmak için kısa bir tanışma görüşmesi yapmaktan mutluluk duyarım.
>
> Saygılarımla,  
> [Ad Soyad] | [GitHub] | [LinkedIn]

---

### Şablon 3: TEKNOFEST / Öğrenci Takımı / Alaylı Geliştirici Profili

**Konu (E-posta için):** `TEKNOFEST [Kategori] görev bilgisayarı tecrübesi ve [Şirket Adı]`

> Merhaba [İsim] Bey/Hanım,
>
> [Şirket Adı]'nın [ürün/alan, örn: sürü İHA / otonom navigasyon] tarafındaki projelerini takip ediyorum. Geleneksel CV filtrelerinden ziyade gerçek saha tecrübesine önem verdiğinizi bildiğim için doğrudan size ulaşmak istedim.
>
> Son [1.5 / 2] yıldır [Takım Adı] [İHA/İDA/AUV/Roket] takımında [üstlendiğin net rol, örn: görev bilgisayarı ve fail-safe yazılımı] sorumlusu olarak çalıştım. Yarışma sürecinde GPS kaybı senaryoları için yazdığım ROS2 durum makinesini, Gazebo-to-Real geçiş testlerini ve sahada yaşadığımız telemetri arızasının kök neden analizini (post-mortem) açık kaynak olarak derledim: [GitHub / Blog Linki]
>
> Mezuniyet sonrası (veya tam zamanlı / yarı zamanlı olarak) doğrudan sahada çalışan bir mühendislik ekibinde sorumluluk almak istiyorum. Uygun olursanız 10 dakikalık kısa bir teknik tanışma yapabilir miyiz?
>
> İyi çalışmalar,  
> [Ad Soyad] | [GitHub] | [LinkedIn]

---

### Takip (Follow-up) Protokolü
Teknik liderler yoğundur; ilk mesajı okuyup toplantıya girerken unutmaları çok normaldir. **5–7 iş günü** cevap gelmezse, aynı yazışmanın altına **tek bir kısa takip mesajı** bırak:

> Merhaba [İsim] Bey/Hanım, yoğunluğunuz arasında gözden kaçmış olabilir diye kısa bir hatırlatma yapmak istedim. [Proje Linki] üzerindeki çalışmamla ilgili ekibinizde uygun bir fırsat veya 10 dakikalık bir tanışma imkânı olursa haberleşmek isterim. Kolaylıklar dilerim.

Buna da cevap gelmezse zorlama; diğer hedef firmalara geç.

---

## 4. Alt Yüklenici Teknik Mülakat Hazırlık Kontrol Listesi

Mesajın işe yaradı ve teknik lider seni mülakata çağırdı. Ana yüklenicilerdeki klasik teorik sınavlardan farklı olarak, Teknokent alt yüklenicileri **pratik, kod yazdıran, hata ayıklatan ve gerçek saha senaryosu soran** mülakatlar yapar.

Aşağıdaki kontrol listesini mülakattan önce tek tek doğrula:

### A. Canlı C / C++ Hata Ayıklama ve Bellek Yönetimi
- [ ] **`volatile`, `const`, `static`, `extern`** anahtar kelimelerinin derleyici optimizasyonu ve gömülü donanım register'ları üzerindeki gerçek etkilerini açıklayabiliyorum.
- [ ] **Pointer aritmetiği ve bellek hataları:** Dangling pointer, double free, memory leak, buffer overflow ve stack overflow farklarını kod üzerinde yakalayabiliyorum.
- [ ] **Struct padding & alignment / Endianness:** Haberleşme paketlerinde `sizeof(struct)` neden beklediğimizden büyük çıkar, `__attribute__((packed))` ne zaman tehlikelidir, Big/Little Endian dönüşümü nasıl yapılır biliyorum.
- [ ] **Modern C++ ve gömülü sınırları:** RAII, `unique_ptr`/`shared_ptr`, move semantics, `constexpr` kullanımı ve dinamik bellek tahsisinin (`new`/`malloc`) gerçek zamanlı sistemlerde neden kaçınıldığını açıklayabiliyorum.
- [ ] **Eşzamanlılık (Concurrency):** Race condition, deadlock, priority inversion, mutex vs semaphore vs atomic farkları; **ISR (Interrupt Service Routine) içinde neden `malloc`, `printf` veya blocking lock çağrılmaz** net biçimde anlatabiliyorum.

### B. ROS2 ve Otonom Sistem Mimarisi (Otonomi / Robotik Rolleri)
- [ ] **Node Lifecycle ve Executor modeli:** SingleThreaded vs MultiThreaded Executor ve Callback Groups (MutuallyExclusive vs Reentrant) ne zaman kullanılır?
- [ ] **QoS (Quality of Service) Profilleri:** Reliability (Best Effort vs Reliable), Durability (Volatile vs Transient Local) ve History ayarlarını sensör verisi ile harita/parametre verisi için doğru seçebiliyorum.
- [ ] **TF2 ve Zaman Senkronizasyonu:** Koordinat dönüşüm ağacı (`map -> odom -> base_link -> sensor`), `tf` gecikme hataları ve `message_filters` ile çoklu sensör eşleştirme mantığını biliyorum.
- [ ] **DDS ve Performans:** Ağda paket kaybı/bant genişliği darboğazında DDS seçimi, intra-process zero-copy iletişim ve `ros2 bag` ile saha hatası yeniden oynatma (replay) pratiğim var.
- [ ] **Sensör Füzyonu Temelleri:** IMU drift problemi, odometri kayması ve EKF/UKF'nin (Extended/Unscented Kalman Filter) bu hataları nasıl birleştirdiğini sezgisel olarak anlatabiliyorum.

### C. Edge-AI ve Çıkarım Optimizasyonu (AI / Görüntü İşleme Rolleri)
- [ ] **Quantization:** FP32 -> FP16 -> INT8 dönüşümü, PTQ (Post-Training Quantization) ile QAT (Quantization-Aware Training) farkı ve kalibrasyon veri setinin önemi.
- [ ] **Pipeline Darboğazları:** Model hızlı olsa bile CPU-GPU bellek kopyalama (memcpy), görüntü ön işleme (resize/normalize) veya decode aşamasının nasıl darboğaz yarattığını ve GStreamer/DeepStream/CUDA ile nasıl çözüldüğünü açıklayabiliyorum.
- [ ] **Doğruluk vs Gecikme Dengesi:** mAP, Precision/Recall, False Positive maliyetini askeri/saha senaryosu bağlamında (ör. yanlış alarm vs hedef kaçırma) tartışabiliyorum.

### D. Gömülü / Donanım / Haberleşme Temelleri (Gömülü / RF Rolleri)
- [ ] **Veri Yolları:** UART, SPI, I2C, CAN/CAN-FD ve Ethernet'in donanım, hız, hata kontrolü ve kablolama farklarını karşılaştırabiliyorum.
- [ ] **DMA, Watchdog ve Bootloader:** Polling vs Interrupt vs DMA farkı; sistem kilitlendiğinde Watchdog Timer'ın rolü; sahada güvenli firmware güncelleme (OTA / dual-bank bootloader) mantığı.
- [ ] **Hata Ayıklama Araçları:** GDB, JTAG/SWD breakpoint'leri, Logic Analyzer veya osiloskop ile fiziksel katman/zamanlama hatası yakalama tecrübemi anlatabiliyorum.

### E. Sistem Tasarımı ve Saha Senaryoları
Mülakatta "ezber tanım" yerine şu tip açık uçlu senaryolara hazır ol:
- *"Otonom araç görev ortasında GPS sinyalini kaybetti ve telemetri 5 saniyedir kopuk. Yazılım mimarin bu durumu nasıl yönetir?"*
- *"Cihaz laboratuvarda sorunsuz çalışıyor ama sahada 6 saat sonra kilitleniyor. Kök nedeni nasıl izole edersin?"*
- *"1080p @ 30 FPS kameradan gelen görüntüyü 50 ms bütçeyle işleyip düşük bant genişlikli telsiz linkinden operatöre nasıl aktarırsın?"*

> **İpucu:** Bu sorularda tek bir "doğru cevap" yoktur. Lider senin **kısıtları sormanı** (güç bütçesi nedir, bant genişliği kaç Mbps, hata toleransı nedir?), **varsayımlarını sesli söylemeni** ve **trade-off'ları tartışmanı** görmek ister.

### F. Mülakatta Senin Sorman Gereken Yüksek Sinyalli Sorular
Mülakatın sonunda *"Sormak istediğin bir şey var mı?"* dendiğinde **"Hayır"** deme. Şunlardan 2–3 tanesini sor:
1. *"Ekibin şu an sahada veya geliştirmede en çok zorlandığı teknik darboğaz nedir?"*
2. *"Kod inceleme (code review), CI/CD ve donanım-üzerinde-test (HIL) süreçleriniz nasıl işliyor?"*
3. *"Bu rolde ilk 90 günde başarılı sayılmam için hangi somut teknik çıktıyı üretmiş olmamı beklersiniz?"*
4. *"Donanım ve test ortamına erişim nasıl? Mühendisler kendi masasında hedef donanımla debug yapabiliyor mu?"*

---

> **Önceki Adım:** Teknik lidere mesaj atmadan önce profilinin ve repolarının 30 saniyede güven verdiğinden emin ol: [Portfolyo ve GitHub Rehberi](./portfolyo-ve-github-rehberi.md)
