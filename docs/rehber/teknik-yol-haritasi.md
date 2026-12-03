# 🧭 Savunma Sanayii İçin Teknik Yol Haritası

Bu yol haritası, diploma filtresine takılmadan **doğrudan mühendislik çıktısıyla** savunma sanayii alt yüklenicilerine, Teknokent Ar-Ge firmalarına ve niş sistem evlerine girmek isteyen geliştiriciler için hazırlanmıştır.

Savunma sanayiinde işe alım yapan teknik liderler (CTO, baş mühendis, takım lideri) özgeçmişte "PyTorch biliyorum" veya "STM32 kullandım" cümlelerine değil; **gerçek zamanlı kısıtlar (latency, jitter, bellek bütçesi, güç tüketimi) altında çalışan, ölçülebilir ve tekrarlanabilir sistemler** kurabilme yeteneğine bakar.

---

## 🗺️ Genel Mühendislik Mimarisi ve 3 Ana Uzmanlık Hattı

Hangi uzmanlık hattını seçerseniz seçin, ortak bir **sistem mühendisliği çekirdeği** (Linux, Git, C/C++, temel matematik ve hata ayıklama disiplini) üzerine inşa edilir.

```mermaid
flowchart TD
    CORE["Ortak Çekirdek: Linux, Git, C/C++, Lineer Cebir, Debugging"]

    CORE --> T1["Hat 1: Edge-AI, Görüntü İşleme ve Otonomi"]
    CORE --> T2["Hat 2: Gömülü Sistemler, RTOS ve FPGA"]
    CORE --> T3["Hat 3: Elektronik Harp, RF ve SDR"]

    T1 --> T1A["Modern C++17/20 & OpenCV"]
    T1A --> T1B["PyTorch, ONNX, TensorRT & Jetson"]
    T1B --> T1C["ROS2, Gazebo, PX4/ArduPilot & SLAM/VIO"]

    T2 --> T2A["Bare-Metal C, STM32 & Haberleşme Protokolleri"]
    T2A --> T2B["FreeRTOS/Zephyr, MISRA-C & Donanım Debugging"]
    T2B --> T2C["Verilog/VHDL, Vivado/Verilator & DO-178C Farkındalığı"]

    T3 --> T3A["Sinyaller, Sistemler & Python DSP"]
    T3A --> T3B["GNU Radio, RTL-SDR/HackRF/USRP & Modülasyon"]
    T3B --> T3C["Radar Temelleri, Yön Kestirimi & Taktik Veri Linkleri"]

    T1C --> PROOF["Kanıt: Benchmark'lı GitHub Reposu + Demo Video + Teknik Yazı"]
    T2C --> PROOF
    T3C --> PROOF
```

> **Stratejik Kural:** Üç hattı aynı anda yüzeysel öğrenmeye çalışmayın. Bir hattı **ana uzmanlık** (derinlemesine), diğerlerinden birini **yan yetkinlik** (arayüz konuşabilecek seviyede) olarak seçin. Örneğin: *Edge-AI + temel RTOS/CAN haberleşmesi* veya *Gömülü C/FPGA + temel DSP*.

---

## 🤖 Hat 1: Edge-AI, Görüntü İşleme & Otonomi

**Hedef Roller:** Görüntü İşleme Mühendisi, Edge-AI Optimizasyon Mühendisi, Otonomi & Robotik Yazılım Mühendisi (İHA, İKA, İDA, AUV).

### Faz 1: Sistem ve Dil Temelleri
- [ ] **Linux Sistem Yönetimi:** Ubuntu üzerinde `systemd` servisleri, ağ yapılandırması (`netplan`, `ip`, `tcpdump`), SSH tünelleme, `htop`/`tegrastats` ile kaynak profilleme, Docker ve NVIDIA Container Toolkit kullanımı.
- [ ] **Modern C++17/20:** RAII, akıllı işaretçiler (`std::unique_ptr`, `std::shared_ptr`), move semantics, `std::thread`/`std::atomic`, lock-free ring buffer mantığı, CMake (modern target-based CMake), Eigen kütüphanesi ile matris operasyonları.
- [ ] **Python & C++ Köprüsü:** NumPy vektörizasyonu, `cProfile`/`py-spy` ile darboğaz analizi, kritik döngülerin `pybind11` veya Cython ile C++'a taşınması.

### Faz 2: Uçta Yapay Zeka (Edge-AI) ve Bilgisayarlı Görü
- [ ] **OpenCV (C++):** Kamera iç/dış kalibrasyonu (pinhole/fisheye, Zhang yöntemi), homografi, optik akış (Lucas-Kanade, Farneback), stereo kamera ile derinlik haritası, `cv::cuda` modülleri.
- [ ] **PyTorch & ONNX:** Özel veri seti ile nesne tespiti/segmentasyon eğitimi, ONNX export (`opset` uyumluluğu, dinamik/statik batch boyutları), `onnxruntime` ile doğrulama ve `Netron` ile graf inceleme.
- [ ] **TensorRT & CUDA (NVIDIA Jetson):** FP32 → FP16 ve INT8 (PTQ/QAT kalibrasyon tablosu) dönüşümü, `trtexec` ile katman bazlı gecikme (latency) profilleme, CUDA stream ve pinned memory ile zero-copy veri aktarımı.
- [ ] **Video Pipeline & DeepStream:** GStreamer boru hatları (`nvarguscamerasrc`, `nvv4l2decoder`, RTSP düşük gecikmeli yayın), NVIDIA DeepStream SDK ile çoklu kamera akışında gerçek zamanlı çıkarım (inference) ve tracker (NvDCF/ByteTrack) entegrasyonu.

### Faz 3: Robotik, Otonomi ve Simülasyon
- [ ] **ROS2 (Humble / Jazzy):** Düğüm (node) mimarisi, DDS katmanı (FastDDS/CycloneDDS) ve QoS profilleri (`Best Effort` vs `Reliable`, `Transient Local`), `tf2` dönüşüm ağaçları, Lifecycle Nodes, intra-process zero-copy iletişim, `Nav2` ve `ros2_control`.
- [ ] **Simülasyon (Gazebo Harmonic/Garden):** URDF/SDF modelleme, özel sensör eklentileri (LiDAR, IMU, derinlik kamerası, termal kamera simülasyonu), SITL (Software-in-the-Loop) ortamı kurma.
- [ ] **Uçuş Kontrol ve Otonom Araç Yığını (PX4 / ArduPilot):** MAVLink protokolü, MAVSDK / `uXRCE-DDS` üzerinden ROS2 offboard kontrol, EKF2 parametre ayarları, failsafe senaryoları ve görev (mission) planlama.
- [ ] **SLAM, VIO ve Sensör Füzyonu:** GPS-denied (GPS'siz) navigasyon kavramı, Kalman Filtresi (EKF/UKF) temelleri, ORB-SLAM3, VINS-Fusion veya FAST-LIO2 kurulumu ve gerçek zamanlı drift (kayma) analizi.

### 📚 Ücretsiz / Açık Kaynak Kaynaklar (Hat 1)
- **Modern C++:** [learncpp.com](https://www.learncpp.com/) ve CppCon "Back to Basics" YouTube serisi.
- **Bilgisayarlı Görü & SLAM:** Cyrill Stachniss (University of Bonn) *Photogrammetry & Mobile Robotics* YouTube dersleri; *Visual SLAM: From Theory to Practice* (slambook2 - GitHub).
- **Edge-AI & TensorRT:** NVIDIA Deep Learning Institute (DLI) ücretsiz Jetson AI Fundamentals kursları, resmi TensorRT Developer Guide ve `jetson-inference` (dusty-nv) GitHub reposu.
- **ROS2 & PX4:** Resmi [ROS2 Documentation (Humble/Jazzy)](https://docs.ros.org/), *Articulated Robotics* YouTube kanalı, resmi [PX4 User & Developer Guide](https://docs.px4.io/).

---

## ⚙️ Hat 2: Gömülü Sistemler, RTOS & FPGA

**Hedef Roller:** Gömülü Yazılım Mühendisi, Aviyonik Yazılım Mühendisi, Gerçek Zamanlı Sistemler Mühendisi, FPGA / Sayısal Tasarım Mühendisi.

### Faz 1: Bare-Metal C ve Mikrodenetleyici Mimarisi
- [ ] **Gömülü C ve Bellek Modeli:** Pointer aritmetiği, `volatile`/`const`/`static` kullanım kuralları, bit düzeyinde işlemler, derleme süreci (preprocessing → assembly → object → linking), `.bss`/`.data`/`.rodata`/stack/heap bölgeleri ve **Linker Script (`.ld`)** okuma/yazma.
- [ ] **ARM Cortex-M & STM32:** Startup dosyası ve kesme vektör tablosu (Vector Table), NVIC kesme öncelikleri, Clock Tree yapılandırması, DMA (Direct Memory Access) ile CPU'yu yormadan veri aktarımı, Timer/PWM/Input Capture, ADC/DAC. HAL yerine **LL (Low-Layer) veya Register-Level** sürücü yazabilme.
- [ ] **Haberleşme Protokolleri:** UART (RS-232 / RS-422 / RS-485 fiziksel katman farkları), SPI (CPOL/CPHA modları, DMA'lı tam çift yönlü transfer), I2C (clock stretching, bus recovery), **CAN 2.0B & CAN-FD** (arbitrasyon, filtreleme, DBC dosyaları), Ethernet (`lwIP` stack).
- [ ] **Donanım Hata Ayıklama (Hardware Debugging):** SWD/JTAG ile OpenOCD + GDB üzerinden canlı step-by-step debugging, register ve bellek inceleme; **Logic Analyzer** (Saleae / ucuz klon + PulseView/sigrok) ile SPI/I2C/CAN paket analizi; osiloskop ile sinyal bütünlüğü ve kesme gecikmesi (interrupt latency) ölçümü.

### Faz 2: RTOS, Determinizm ve Savunma Yazılım Standartları
- [ ] **FreeRTOS & Zephyr RTOS:** Görev (task) zamanlama (preemptive vs cooperative), context switch maliyeti, Mutex/Semaphore/Event Group/Message Queue kullanımı, **Priority Inversion** problemi ve Priority Inheritance çözümü, Zero-Heap (statik tahsis) tasarımı. Zephyr tarafında **Devicetree** ve Kconfig mimarisi.
- [ ] **Güvenilir Gömülü Mimariler:** Watchdog (IWDG/WWDG) stratejileri, çift-bankalı (A/B) Bootloader ve güvenli firmware güncelleme, ring buffer ile lock-free ISR-to-task iletişimi, Fault Handler (`HardFault` stack trace çıkarma).
- [ ] **MISRA-C ve Statik Analiz:** MISRA C:2012/2023 temel kuralları (dinamik bellek yasağı, örtük tür dönüşümü yasakları, deterministik döngü sınırları), CI hattında `cppcheck` ve `clang-tidy` ile otomatik kod kalitesi kontrolü.
- [ ] **DO-178C / DO-254 & Aviyonik Farkındalık:** DAL-A'dan DAL-E'ye kritik yazılım seviyeleri, gereksinim izlenebilirliği (traceability), birim test ve MC/DC (Modified Condition/Decision Coverage) kavramları; MIL-STD-1553 ve ARINC 429 veriyolu temelleri.

### Faz 3: FPGA ve Sayısal Tasarım (RTL)
- [ ] **Sayısal Tasarım & HDL (Verilog / SystemVerilog / VHDL):** Kombinasyonel ve ardışıl devreler, senkron Sonlu Durum Makineleri (FSM), reset stratejileri, pipelining ve throughput/latency dengesi.
- [ ] **İleri RTL Kavramları:** **CDC (Clock Domain Crossing)** — 2-FF senkronizatör, Async FIFO, Gray kodlama; Statik Zamanlama Analizi (STA - Setup/Hold time, slack, timing closure).
- [ ] **Araç Zinciri ve SoC:** AMD/Xilinx **Vivado** (veya Intel Quartus) ile sentez/yerleştirme, Zynq-7000/UltraScale+ üzerinde PS-PL etkileşimi ve **AXI4 / AXI4-Stream / AXI-Lite** arayüzleri.
- [ ] **Açık Kaynak Doğrulama:** **Verilator** + C++ testbench veya **cocotb** (Python tabanlı doğrulama) ile donanım olmadan profesyonel RTL simülasyonu ve GTKWave ile dalga formu analizi.

### 📚 Ücretsiz / Açık Kaynak Kaynaklar (Hat 2)
- **Bare-Metal & RTOS:** Miro Samek (*Quantum Leaps*) *Modern Embedded Systems Programming* YouTube serisi; FreeRTOS resmi *Mastering the FreeRTOS Real Time Kernel* (ücretsiz PDF); resmi [Zephyr Project Documentation](https://docs.zephyrproject.org/).
- **STM32 & Protokoller:** *Controllerstech* ve *DigiKey STM32 / FreeRTOS* video serileri; ARM Cortex-M Technical Reference Manual.
- **FPGA & Verilog:** [HDLBits](https://hdlbits.01xz.net/) (interaktif Verilog alıştırmaları), [ZipCPU Blog](https://zipcpu.com/) (CDC, AXI ve formal doğrulama için altın kaynak), [Nandland](https://nandland.com/), *MIT 6.111 Digital Systems Lab* açık ders notları.
- **Doğrulama:** [cocotb](https://docs.cocotb.org/) ve [Verilator](https://verilator.org/) resmi dokümanları.

---

## 📡 Hat 3: Elektronik Harp (EH), RF & SDR

**Hedef Roller:** Sinyal İşleme (DSP) Mühendisi, SDR Yazılım Mühendisi, Radar Algoritma Mühendisi, Elektronik Harp (ED/ET) Mühendisi, Taktik Haberleşme Mühendisi.

### Faz 1: Sinyal İşleme ve Matematik Çekirdeği
- [ ] **Sinyaller ve Sistemler:** Sürekli ve ayrık zamanlı sinyaller, LTI sistemler, konvolüsyon, Fourier Serileri / DFT / FFT, Z-dönüşümü, Nyquist-Shannon örnekleme teoremi ve aliasing.
- [ ] **Sayısal Sinyal İşleme (DSP):** Karmaşık taban bant (**IQ örnekleme**), dijital miksaj (NCO/DDS), FIR (pencereleme, Parks-McClellan) ve IIR (Butterworth, Chebyshev) filtre tasarımı, örnekleme hızı dönüşümü (decimation, interpolation, polyphase ve CIC filtreler), STFT ve spektrogram analizi.
- [ ] **Python ile Hızlı Prototipleme:** NumPy ve SciPy (`scipy.signal`) ile sentetik sinyal üretimi, AWGN/multipath kanal modelleme, güç spektral yoğunluğu (PSD - Welch yöntemi) ve SNR ölçümü.

### Faz 2: Yazılım Tanımlı Radyo (SDR) ve Haberleşme
- [ ] **SDR Donanım ve Sürücü Ekosistemi:** RTL-SDR (alıcı - başlangıç için ideal ve ekonomik), HackRF One / PlutoSDR (alıcı-verici), USRP (UHD kütüphanesi) ve SoapySDR; RF front-end kavramları (LNA, mikser, AGC, gürültü katsayısı, dinamik aralık, DC offset ve IQ dengesizliği düzeltme).
- [ ] **GNU Radio:** GNU Radio Companion (GRC) ile gerçek zamanlı akış grafikleri (flowgraph), ZMQ/UDP üzerinden harici uygulamalara IQ akışı, **OOT (Out-of-Tree) C++/Python modülü** geliştirerek kendi özel DSP bloklarını yazma.
- [ ] **Sayısal Modülasyon & Demodülasyon:** Analog (AM/FM) ve sayısal (ASK, FSK/GFSK, BPSK, QPSK, 16-QAM, OFDM) modülasyonlar; darbe şekillendirme (RRC filtresi), taşıyıcı ve zamanlama senkronizasyonu (Costas Loop, Mueller & Müller, Gardner), paket/çerçeve senkronizasyonu (Preamble, Barker kodu) ve kanal kodlama (CRC, FEC/Convolutional/LDPC temelleri).

### Faz 3: Radar, Elektronik Harp ve Taktik Veri Linkleri
- [ ] **Radar Sinyal İşleme Temelleri:** Radar menzil denklemi, darbe sıkıştırma (Pulse Compression - LFM Chirp & Matched Filter), **FMCW Radar** (beat frekansı, menzil-Doppler 2D FFT haritası), Pulse-Doppler ve MTI (hareketli hedef göstergesi), **CFAR** (CA-CFAR, OS-CFAR) uyarlanabilir eşikleme.
- [ ] **Elektronik Harp (EH) Temelleri:** ED (Elektronik Destek - spektrum tarama, sinyal tespiti, otomatik modülasyon sınıflandırma), ET (Elektronik Taarruz - baraj/nokta/süpürmeli karıştırma kavramları), EK (Elektronik Korunma - ECCM).
- [ ] **Yön Kestirimi ve Lokalizasyon:** Faz dizili anten temelleri, **AOA (Angle of Arrival)** — faz interferometrisi ve **MUSIC/ESPRIT** algoritmaları; çok istasyonlu **TDOA (Time Difference of Arrival)** ile kaynak konumlandırma.
- [ ] **Taktik Veri Linkleri:** Yayılı spektrum teknikleri — **FHSS** (Frekans Atlamalı) ve **DSSS** (Doğrudan Dizili), düşük tespit olasılıklı (LPI/LPD) haberleşme mantığı, taktik ağ topolojileri (TDMA, Link-16/STANAG kavramsal mimarisi).

### 📚 Ücretsiz / Açık Kaynak Kaynaklar (Hat 3)
- **SDR & DSP (Altın Kaynak):** Marc Lichtman — [PySDR: A Guide to SDR and DSP using Python](https://pysdr.org/) (ücretsiz, interaktif, Python örnekli).
- **DSP Teori:** Alan Oppenheim *MIT OCW 6.341 Discrete-Time Signal Processing*; Steven W. Smith *The Scientist and Engineer's Guide to Digital Signal Processing* (ücretsiz e-kitap: [dspguide.com](https://www.dspguide.com/)).
- **GNU Radio & RF:** Resmi [GNU Radio Wiki Tutorials](https://wiki.gnuradio.org/), Michael Ossmann *Software Defined Radio with HackRF* video serisi.
- **Radar & EH:** *MIT Lincoln Laboratory — Introduction to Radar Systems* (ücretsiz video + slayt serisi); *Radar Tutorial* ([radartutorial.eu](https://www.radartutorial.eu/)).

---

## 🎯 90 Günlük Uygulama Stratejisi (Özet)

| Dönem | Odak | Somut Çıktı |
| :--- | :--- | :--- |
| **1–30. Gün** | Seçilen hattın Faz 1 çekirdek yetkinlikleri | Temiz C++/C/Python mimarisiyle 2 küçük araç + temel testler |
| **31–60. Gün** | Faz 2 araç zinciri (TensorRT / FreeRTOS / GNU Radio) | Simülasyon veya düşük maliyetli donanımda (Jetson / STM32 / RTL-SDR) çalışan prototip |
| **61–90. Gün** | Faz 3 uçtan uca savunma temalı amiral proje | Benchmark tablolu, mimari diyagramlı, demo videolu açık kaynak GitHub reposu |

Bir sonraki adım olarak, bu yol haritasındaki becerileri somut birer portfolyo kanıtına dönüştürmek için [Açık Kaynak Proje Fikirleri](acik-kaynak-proje-fikirleri.md) rehberine geçebilirsiniz.
