# 🛠️ Savunma Sanayii İçin Özgeçmiş Belirleyen 12 Açık Kaynak Proje Fikri

Savunma sanayii alt yüklenicilerinde ve Teknokent Ar-Ge firmalarında teknik mülakata çağrılmanın en hızlı yolu, **gerçek mühendislik kısıtlarını çözen, ölçülebilir (benchmark'lı) açık kaynak projeler** sunmaktır. "YOLO ile nesne tespiti" veya "STM32 ile LED yakma" artık ayırt edici değildir; ayırt edici olan **uçtan uca gecikme (latency), bellek/CPU/güç bütçesi, hata kurtarma (failsafe) ve donanım/simülasyon doğrulamasıdır**.

Aşağıda, [Teknik Yol Haritası](teknik-yol-haritasi.md) ile birebir hizalanmış **3 uzmanlık hattı × 4 proje = 12 somut proje planı** yer almaktadır.

---

## 🤖 Hat 1: Edge-AI, Görüntü İşleme & Otonomi

### 1. Jetson Üzerinde INT8 Quantized Çoklu Hedef Takip ve Kilitlenme Hattı
- **Seviye:** Orta
- **Problem Tanımı:** İHA/İDA elektro-optik podlarında yüksek çözünürlüklü video akışında düşük gecikmeyle (≤ 30 ms cam-to-action) küçük hedeflerin (araç, tekne, İHA) tespit edilmesi, kimlik (ID) kaybı olmadan takip edilmesi ve hedef merkez koordinatlarının gimbal kontrolcüsüne iletilmesi.
- **Teknoloji Yığını:** Modern C++17/20, NVIDIA TensorRT (FP16 & INT8 PTQ kalibrasyon), DeepStream SDK veya özel GStreamer + CUDA zero-copy pipeline, ByteTrack / NvDCF tracker, MAVLink/UDP hedef çıkış arayüzü.
- **Beklenen Çıktı / Kanıt:**
  - Jetson Orin Nano / Xavier NX (veya masaüstü GPU + Docker) üzerinde **FP32 vs FP16 vs INT8** karşılaştırma tablosu (FPS, p99 gecikme, mAP kaybı, GPU/RAM kullanımı ve watt tüketimi).
  - RTSP akışı üzerinden canlı takip ve kilitlenme kutusu (lock-on) gösteren 60 saniyelik ekran kaydı.
  - Tek komutla ayağa kalkan Docker + CMake kurulumu ve sentetik/açık veri seti (VisDrone / Anti-UAV) ile tekrarlanabilir benchmark betiği.
- **Hangi Şirketlerin Dikkatini Çeker:** OpenZeka, Büyütech, Kuartis, Titra, Lentatek, İHA/İDA faydalı yük ve elektro-optik yazılımı geliştiren Teknokent firmaları.

### 2. GPS-Denied Ortamda Otonom İHA Hassas İniş ve VIO Navigasyon Simülasyonu
- **Seviye:** Orta-İleri
- **Problem Tanımı:** Elektronik harp / GPS karıştırması (jamming) altında uydu konumlamasını kaybeden bir döner kanatlı İHA'nın görsel-ataletsel odometri (VIO) ile konumunu koruması, hareketli veya sabit bir platforma (ör. İDA güvertesi) AprilTag / görsel işaretçi kullanarak otonom hassas iniş yapması.
- **Teknoloji Yığını:** ROS2 (Humble/Jazzy), Gazebo Harmonic, PX4 SITL, `uXRCE-DDS`, VINS-Fusion veya ORB-SLAM3, OpenCV (AprilTag / ArUco pose estimation), EKF durum kestirimi, C++20 offboard kontrol düğümü.
- **Beklenen Çıktı / Kanıt:**
  - Simülasyonda uçuşun ortasında GPS'in bilerek kesildiği senaryoda **yer gerçeği (ground truth) vs VIO yörünge hatası (ATE/RPE)** grafikleri.
  - Rüzgar bozuntusu altında 20 denemelik otonom iniş başarı oranı ve iniş merkezi sapma (cm) istatistikleri.
  - Tamamen tekrarlanabilir ROS2 launch + Gazebo dünya dosyaları ve RViz2/Gazebo yan yana demo videosu.
- **Hangi Şirketlerin Dikkatini Çeker:** Kuartis, Titra, STM (otonomi takımları), Altınay Savunma, Meteksan (İDA/İHA entegrasyonu), otonom araç girişimleri.

### 3. Sürü İHA / İDA İçin Dağıtık Çarpışma Önleme ve Dinamik Görev Paylaşımı
- **Seviye:** İleri
- **Problem Tanımı:** Merkezi bir yer istasyonuna bağımlı kalmadan, paket kaybının ve gecikmenin olduğu taktik ağ koşullarında 6–12 otonom aracın çarpışmadan formasyon uçuşu/seyri yapması ve bir araç devre dışı kaldığında görevi dinamik olarak yeniden paylaşması.
- **Teknoloji Yığını:** ROS2 (CycloneDDS / FastDDS özel QoS profilleri), C++20, ORCA (Optimal Reciprocal Collision Avoidance) veya yapay potansiyel alanlar, CBBA (Consensus-Based Bundle Algorithm) görev paylaşımı, Gazebo çoklu-ajan simülasyonu, `tc netem` ile paket kaybı/gecikme enjeksiyonu.
- **Beklenen Çıktı / Kanıt:**
  - %0, %10 ve %25 paket kaybı altında sürü görev tamamlama süresi, minimum araçlar arası mesafe ve haberleşme bant genişliği (KB/s) metrikleri.
  - Simülasyon sırasında 2 aracın aniden kapatıldığı (node kill) ve kalan sürünün görevi devraldığı senaryo videosu.
  - Modüler C++20 kütüphane yapısı, birim testler (GoogleTest) ve mimari durum diyagramı.
- **Hangi Şirketlerin Dikkatini Çeker:** STM, Kuartis, HAVELSAN alt yüklenicileri, MilSOFT, sürü robotik ve komuta-kontrol (C4ISR) Ar-Ge firmaları.

### 4. Termal (LWIR) + RGB Sensör Füzyonu ile Düşük Görüşte Engel ve Hedef Tespiti
- **Seviye:** İleri
- **Problem Tanımı:** Sis, duman, gece veya yüksek kontrastlı ortamlarda yalnızca RGB kameranın yetersiz kaldığı insansız kara/su üstü araçlarında, termal ve görünür bant kameraların gerçek zamanlı kalibrasyonu, hizalanması (registration) ve karar/öznitelik düzeyinde füzyonu ile güvenilir algılama.
- **Teknoloji Yığını:** C++20, OpenCV CUDA, PyTorch/ONNX/TensorRT (çift dallı füzyon veya geç füzyon + Kalman eşleştirme), çoklu sensör zaman senkronizasyonu (PTP/yazılımsal zaman damgası hizalama), FLIR ADAS / KAIST Multispectral açık veri setleri.
- **Beklenen Çıktı / Kanıt:**
  - Sadece RGB, sadece Termal ve Füzyon modellerinin gündüz/gece/düşük görüş koşullarındaki mAP ve yanlış alarm (FPPI) karşılaştırma tablosu.
  - Paralel CUDA akışlarıyla elde edilen uçtan uca işleme süresi (< 20 ms/kare) ve bellek profili.
  - Kalibrasyon aracı, füzyon çekirdeği ve görsel karşılaştırma (split-screen) demo videosu.
- **Hangi Şirketlerin Dikkatini Çeker:** Büyütech, OpenZeka, Kuartis, elektro-optik/gece görüş ve insansız kara aracı (İKA) geliştiren alt yükleniciler.

---

## ⚙️ Hat 2: Gömülü Sistemler, RTOS & FPGA

### 5. MISRA-C Uyumlu, Deterministik CAN-FD Telemetri ve Uçuş Veri Kayıtçısı
- **Seviye:** Orta
- **Problem Tanımı:** Aviyonik veya kara aracı alt sistemlerinde yüksek frekanslı CAN-FD veri yolundan gelen sensör/durum çerçevelerinin sıfır paket kaybıyla yakalanması, zaman damgalanması ve güç kesintisine dayanıklı biçimde depolanması/iletilmesi.
- **Teknoloji Yığını:** C (C11, sıfır dinamik bellek tahsisi), STM32 (ör. STM32G4/H7 veya QEMU/Renode simülasyonu), FreeRTOS (statik görev ve kuyruk tahsisi), DMA + lock-free ring buffer, CAN-FD DBC ayrıştırıcı, `cppcheck` / `clang-tidy` (MISRA kuralları) + Unity birim testleri.
- **Beklenen Çıktı / Kanıt:**
  - Yüksek veri yükü (%80 CAN-FD bus load) altında ölçülmüş en kötü durum kesme gecikmesi (WCET / jitter) ve düşen çerçeve sayısı (= 0) raporu.
  - Logic Analyzer (PulseView) ekran görüntüleri ve CI hattında sıfır uyarı (warning-free) statik analiz raporu.
  - Temiz katmanlı mimari (`drivers/`, `middleware/`, `app/`), linker script bellek haritası özeti.
- **Hangi Şirketlerin Dikkatini Çeker:** Pavotek, YALTES, MilSOFT, Altınay, aviyonik ve askeri araç elektroniği alt yüklenicileri.

### 6. Güvenli Çift-Bankalı (A/B) CAN/UART Bootloader ve Kriptografik İmza Doğrulama
- **Seviye:** Orta-İleri
- **Problem Tanımı:** Sahadaki kritik gömülü sistemlerde (İHA aviyoniği, haberleşme düğümü) yetkisiz yazılım yüklenmesini önlemek ve yarıda kesilen güncellemelerde cihazın kilitlenmesini (bricking) engellemek için kriptografik doğrulamalı, geri dönüşlü (rollback) bootloader tasarımı.
- **Teknoloji Yığını:** Bare-Metal C, ARM Cortex-M (özel linker script ve vector table relocation), Ed25519 veya ECDSA-P256 imza doğrulama (micro-ecc / Monocypher), SHA-256 bütünlük kontrolü, CRC32 çerçeve protokolü, Python tabanlı host güncelleme CLI aracı, hardware Watchdog ile otomatik rollback.
- **Beklenen Çıktı / Kanıt:**
  - Bozuk paket, geçersiz imza ve güncelleme ortasında güç kesilmesi senaryolarının otomatik test edildiği doğrulama raporu.
  - Flash bellek yerleşim diyagramı (Bootloader / Slot A / Slot B / Metadata), bootloader boyut (KB) ve doğrulama süresi (ms) ölçümü.
  - Donanım veya Renode emülatörü üzerinde çalışan uçtan uca güncelleme demo videosu.
- **Hangi Şirketlerin Dikkatini Çeker:** Pavotek, CTech, SDT, MilSOFT, kripto/güvenli donanım ve askeri ağ cihazları geliştiren firmalar.

### 7. FPGA Üzerinde AXI4-Stream Donanım Hızlandırmalı Gerçek Zamanlı Görüntü/DSP Çekirdeği
- **Seviye:** İleri
- **Problem Tanımı:** Gömülü işlemcide (CPU) yüksek gecikme ve güç tüketimine yol açan bir akış işleminin (ör. 1080p@60fps 2D konvolüsyon/Sobel/Canny kenar tespiti veya çok kanallı sabit noktalı FIR/FFT çekirdeği) FPGA üzerinde deterministik, saat çevrimi başına 1 piksel/örnek işleyecek şekilde RTL olarak tasarlanması.
- **Teknoloji Yığını:** SystemVerilog veya VHDL, AXI4-Stream (veri) + AXI4-Lite (kontrol register'ları), line-buffer / pipelined MAC mimarisi, Verilator + cocotb (Python altın referans karşılaştırmalı testbench), Vivado sentez ve zamanlama (STA) raporu (Zynq-7000 hedefi).
- **Beklenen Çıktı / Kanıt:**
  - LUT, FF, BRAM, DSP48 kaynak kullanımı, elde edilen maksimum saat frekansı ($F_{\max}$), gecikme (clock cycles) ve ARM Cortex-A9/A53 CPU yazılım implementasyonuna kıyasla hızlanma tablosu.
  - `cocotb` ile otomatik doğrulanmış sıfır bit-hatası (bit-exact) simülasyon çıktısı ve GTKWave dalga formu görüntüleri.
  - Temiz, yeniden kullanılabilir IP çekirdeği yapısı ve CI'da çalışan açık kaynak Verilator testi.
- **Hangi Şirketlerin Dikkatini Çeker:** SDT, Pavotek, CTech, YALTES, Meteksan, FPGA tabanlı radar/görüntü/haberleşme kartı tasarlayan tüm savunma evleri.

### 8. Zephyr RTOS Tabanlı Yedekli (Redundant) IMU Sensör Füzyonu ve Hata Kurtarma Mimarisi
- **Seviye:** İleri
- **Problem Tanımı:** Tek bir sensörün arızalanmasının (stuck-at, aşırı gürültü veya kopma) platform kaybına yol açtığı insansız sistemlerde, çoklu IMU (ör. 2 veya 3 sensör) verisinin gerçek zamanlı oylama/tutarlılık kontrolüyle (fault detection & isolation) birleştirilmesi ve arızalı sensörün izole edilmesi.
- **Teknoloji Yığını:** Zephyr RTOS (Devicetree, Kconfig, Sensor API), C/C++, Madgwick/Mahony veya EKF yönelim kestirimi, chi-square / yenilik (innovation) tabanlı sensör arıza tespiti, donanım Watchdog ve sağlık izleme (health monitor) görevi, QEMU/native_sim veya STM32 hedefi.
- **Beklenen Çıktı / Kanıt:**
  - Çalışma anında bir IMU'ya yazılımsal arıza (bias kayması, donma, ani sıçrama) enjekte edildiğinde sistemin arızayı kaç milisaniyede tespit edip izole ettiğini gösteren grafikler.
  - Görev bazlı CPU kullanımı, yığın (stack) üst sınır (high-water mark) ölçümleri ve DO-178C mantığıyla yazılmış gereksinim–test izlenebilirlik matrisi (küçük ölçekli örnek).
  - Tek komutla `west build` ile derlenip `native_sim` üzerinde çalışabilen repo.
- **Hangi Şirketlerin Dikkatini Çeker:** YALTES, MilSOFT, Altınay, Kuartis, uçuş kontrol bilgisayarı (FCC) ve kritik gömülü yazılım firmaları.

---

## 📡 Hat 3: Elektronik Harp (EH), RF & SDR

### 9. RTL-SDR / HackRF ile Gerçek Zamanlı ISM Bandı ve İHA Kumanda Sinyal Sınıflandırıcı
- **Seviye:** Orta
- **Problem Tanımı:** 433 MHz / 868 MHz / 2.4 GHz bantlarında (veya kayıtlı IQ veri setlerinde) aktif yayınların tespiti, bant genişliği/merkez frekansı/darbe süresi çıkarımı ve sinyal tipinin (Wi-Fi, Bluetooth, İHA kumanda/telemetri, dar bant FM) gerçek zamanlı olarak sınıflandırılması.
- **Teknoloji Yığını:** Python (NumPy, SciPy), GNU Radio (GRC + ZMQ), SoapySDR / RTL-SDR / HackRF, STFT/spektrogram işleme, enerji dedektörü + hafif CNN veya karar ağacı sınıflandırıcı (PyTorch/ONNX), PyQtGraph veya WebSocket tabanlı canlı şelale (waterfall) arayüzü.
- **Beklenen Çıktı / Kanıt:**
  - Farklı SNR seviyelerinde (-5 dB'den +20 dB'ye) tespit olasılığı ($P_d$), yanlış alarm oranı ($P_{fa}$) ve sınıflandırma karmaşıklık matrisi (confusion matrix).
  - Gerçek zamanlı işleme bant genişliği (MSPS) ve CPU kullanım profili.
  - Donanımı olmayanların da çalıştırabilmesi için örnek IQ kayıt dosyaları (SigMF formatında) + canlı şelale demo videosu.
- **Hangi Şirketlerin Dikkatini Çeker:** SDT, CTech, Meteksan, STM, anti-drone (C-UAS) ve spektrum izleme sistemleri geliştiren Teknokent şirketleri.

### 10. Yazılım Tanımlı FMCW Radar Menzil-Doppler İşleme ve 2D-CFAR Hedef Tespit Motoru
- **Seviye:** Orta-İleri
- **Problem Tanımı:** FMCW radarlardan (veya sentetik çoklu-hedef RF simülatöründen) gelen ham IQ verisinin gerçek zamanlı olarak işlenip menzil-Doppler haritasına dönüştürülmesi, gürültü ve kargaşa (clutter) altında uyarlanabilir eşiklemeyle hedeflerin tespit edilip takip edilmesi.
- **Teknoloji Yığını:** Modern C++17/20 (FFTW3 veya Eigen) + Python doğrulama/görselleştirme betikleri, 2D-FFT (Range-Doppler), pencereleme (Hann/Blackman), CA-CFAR ve OS-CFAR algoritmaları, DBSCAN kümeleme ve Kalman hedef takibi.
- **Beklenen Çıktı / Kanıt:**
  - Çoklu hedef + yüksek clutter + düşük SNR senaryolarında CA-CFAR vs OS-CFAR tespit performansı ve maskeleme (target masking) analizi.
  - Python referans koduna kıyasla C++20 SIMD/multithreaded motorunun kare başına işleme süresi (ms) karşılaştırması.
  - Açık FMCW veri seti veya dahil edilen RF sahne simülatörü ile üretilmiş animasyonlu menzil-Doppler & takip videosu.
- **Hangi Şirketlerin Dikkatini Çeker:** SDT, Meteksan, radar ve çevre gözetleme sensörleri üreten savunma Ar-Ge firmaları.

### 11. Çok Kanallı SDR ile Pasif Yön Kestirimi (AOA / MUSIC) ve TDOA Lokalizasyon Simülatörü
- **Seviye:** İleri
- **Problem Tanımı:** Yayın yapan (aktif) bir RF kaynağının yerini kendisi sinyal yaymadan (pasif olarak) belirlemek için faz uyumlu çoklu anten dizisinde yön kestirimi (AOA) veya dağıtık alıcılarla varış zamanı farkı (TDOA) hesaplaması.
- **Teknoloji Yığını:** Python (NumPy, SciPy) veya C++20, faz uyumlu anten dizisi modelleme (ULA/UCA), MUSIC ve Capon (MVDR) AOA algoritmaları, GCC-PHAT ile çapraz korelasyon tabanlı TDOA + doğrusal olmayan en küçük kareler (Gauss-Newton/Levenberg-Marquardt) konum çözücü, KrakenSDR / çok kanallı USRP veya sentetik çok yollu (multipath) kanal verisi.
- **Beklenen Çıktı / Kanıt:**
  - SNR, anten sayısı ve çok yollu yayılım (multipath) etkisine göre açı hatası (RMSE derece) ve konum hatası (CEP metre) grafikleri.
  - Faz/genlik kalibrasyon hatasının AOA çözünürlüğüne etkisini gösteren analiz ve kalibrasyon rutini.
  - Harita/koordinat düzlemi üzerinde hareketli bir RF kaynağının pasif takibini gösteren görsel demo.
- **Hangi Şirketlerin Dikkatini Çeker:** SDT, CTech, Elektronik Destek (ED) / sinyal istihbaratı (SIGINT) ve anti-drone yön bulma sistemleri geliştiren şirketler.

### 12. Frekans Atlamalı (FHSS) ve Karıştırmaya Dayanıklı (Anti-Jam) Taktik Veri Linki Prototipi
- **Seviye:** İleri
- **Problem Tanımı:** Dar bant veya süpürmeli karıştırmanın (jamming) bulunduğu zorlu elektromanyetik ortamda iki düğüm arasında bütünlüğünü koruyarak düşük gecikmeli telemetri/komut aktarımı yapabilen yazılım tanımlı haberleşme bağlantısı.
- **Teknoloji Yığını:** GNU Radio + özel **C++ OOT (Out-of-Tree)** modülleri, QPSK/GFSK modülasyon, sözde rastgele (PRNG/AES tabanlı) frekans atlama dizisi, paket/zamanlama senkronizasyonu, Reed-Solomon veya Convolutional + Viterbi FEC kodlama, isteğe bağlı PlutoSDR/HackRF veya kanal simülasyonu (AWGN + ton/baraj jammer).
- **Beklenen Çıktı / Kanıt:**
  - Sabit frekanslı yayın vs FHSS yayının farklı **JSR (Jammer-to-Signal Ratio)** değerlerindeki Bit Hata Oranı (BER) ve Paket Teslim Oranı (PDR) eğrileri.
  - Spektrogram üzerinde karıştırıcı sinyalin ve etrafından/üstünden atlayan FHSS paketlerinin canlı videosu.
  - Temiz OOT C++ blokları, birim testleri ve tekrarlanabilir GNU Radio akış grafiği.
- **Hangi Şirketlerin Dikkatini Çeker:** CTech, Pavotek, SDT, MilSOFT, taktik haberleşme, uydu/İHA veri linki ve Elektronik Korunma (EK) çözümleri üreten firmalar.

---

## ✅ Teknik Liderlerin Dikkatini Çeken GitHub Repo Standardı

Bir projeyi kodlamak işin %60'ı, **mühendislik disipliniyle sunmak** kalan %40'ıdır. Her projenizde şu kontrol listesini tamamlayın:

- [ ] **Mimari Diyagram:** `README.md` başında sistemin veri akışını ve bileşenlerini gösteren net bir Mermaid veya blok diyagram.
- [ ] **Ölçülebilir Benchmark Tablosu:** "Hızlı çalışıyor" yerine *"Orin Nano 15W modunda 640×640 INT8: 48 FPS, p99 gecikme 21.4 ms, 1.2 GB RAM"* gibi somut sayılar.
- [ ] **Tek Komutla Tekrarlanabilirlik:** Docker Compose, CMake preset veya `west`/Python sanal ortamı ile donanımı olmayan bir değerlendiricinin simülasyon/kayıtlı veriyle projeyi 5 dakikada çalıştırabilmesi.
- [ ] **60–90 Saniyelik Teknik Demo Videosu:** Müziksiz, doğrudan çalışan sistemi (RViz, spektrogram, Logic Analyzer veya terminal metrikleri) gösteren kısa video/GIF.
- [ ] **Tasarım Kararları ve Kısıtlar (Trade-offs):** "Neden FreeRTOS seçtim?", "Neden FP16 yerine INT8 kullandım ve ne kadar doğruluk kaybettim?" sorularına 1 paragraf dürüst mühendislik açıklaması.
