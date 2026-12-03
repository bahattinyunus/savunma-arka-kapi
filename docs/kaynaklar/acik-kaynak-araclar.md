# 🛠️ Savunma Teknolojileri: Açık Kaynak Araçlar, Simülatörler ve Donanım Rehberi

Savunma sanayiinde kullanılan ileri mühendislik yazılımları (MATLAB/Simulink, ANSYS, Vivado Enterprise, IDA Pro vb.) yüksek lisans maliyetlerine sahiptir; ancak bu teknolojilerin temel mimarisi ve üretim kalitesindeki alternatifleri **açık kaynak ekosisteminde ücretsiz** olarak erişilebilirdir.

Bu rehber; otonom araçlardan Edge-AI boru hatlarına, RTOS ve FPGA doğrulamadan RF/SDR sinyal analizine kadar **savunma mühendislerinin sahada ve Ar-Ge laboratuvarlarında fiilen kullandığı açık kaynak araçları ve uygun bütçeli donanım kartlarını** tek bir referans listesinde toplar.

---

## 📑 İçindekiler

1. [🤖 Otonomi, İHA/İDA & Robotik Simülasyon](#-1-otonomi-i̇hai̇da--robotik-simülasyon)
2. [🧠 Edge-AI & Bilgisayarlı Görü](#-2-edge-ai--bilgisayarlı-görü)
3. [💻 Gömülü Sistemler, RTOS & Donanım Tasarımı](#-3-gömülü-sistemler-rtos--donanım-tasarımı)
4. [⚡ FPGA, ASIC & Dijital Doğrulama](#-4-fpga-asic--dijital-doğrulama)
5. [📡 RF, SDR & Sinyal İşleme](#-5-rf-sdr--sinyal-i̇şleme)
6. [🛡️ Siber Güvenlik & Ağ Çekirdeği](#️-6-siber-güvenlik--ağ-çekirdeği)
7. [🧰 Başlangıç İçin Uygun Bütçeli Donanım Kartları](#-7-başlangıç-i̇çin-uygun-bütçeli-donanım-kartları)

---

## 🤖 1. Otonomi, İHA/İDA & Robotik Simülasyon

İnsansız hava, kara ve deniz araçlarının (İHA/İKA/İDA) uçuş kontrol, görev planlama, sensör füzyonu ve fizik tabanlı SITL/HITL test altyapıları.

| Araç / Proje | Resmi Bağlantı | Savunma Mühendisleri Neden Kullanır? |
| :--- | :--- | :--- |
| **ROS 2** | [docs.ros.org](https://docs.ros.org/) | DDS tabanlı gerçek zamanlı ve dağıtık iletişim mimarisiyle çoklu sensörlü İHA, İKA ve İDA otonomi yığınlarını modüler biçimde birleştirir. |
| **Gazebo** | [gazebosim.org](https://gazebosim.org/) | Gerçek donanımı sahada riske atmadan LiDAR, IMU, kamera ve hidrodinamik/aerodinamik sensör modelleriyle fizik tabanlı SITL simülasyonları yürütür. |
| **PX4 Autopilot** | [px4.io](https://px4.io/) | BSD lisanslı ticari dostu yapısı, yüksek performanslı EKF2 durum kestiricisi ve uXRCE-DDS köprüsü sayesinde profesyonel insansız hava ve deniz platformlarında standart uçuş kontrolcüsü olarak tercih edilir. |
| **ArduPilot** | [ardupilot.org](https://ardupilot.org/) | Sabit kanat, VTOL, helikopter, kara aracı ve denizaltı dahil en geniş araç yelpazesine sahip olgun uçuş yığınıyla hızlı prototipleme ve saha doğrulaması sağlar. |
| **MAVSDK / MAVLink** | [mavsdk.mavlink.io](https://mavsdk.mavlink.io/) · [mavlink.io](https://mavlink.io/) | Düşük bant genişliğine dayanıklı ikili telemetri protokolü (MAVLink) ve modern C++/Python API'si (MAVSDK) ile yer kontrol istasyonu ve görev bilgisayarı haberleşmesini standartlaştırır. |
| **Navigation2 (Nav2)** | [docs.nav2.org](https://docs.nav2.org/) | Davranış ağaçları (Behavior Trees), maliyet haritaları ve küresel/yerel yol planlayıcılarıyla GPS olmayan ortamlarda otonom kara ve su üstü navigasyonunu hızla devreye alır. |
| **MoveIt 2** | [moveit.ai](https://moveit.ai/) | Bomba imha (EOD) robotları ve mobil manipülatörler için ters kinematik, çarpışma kontrolü ve gerçek zamanlı hareket planlaması sunar. |
| **Foxglove Studio** | [foxglove.dev](https://foxglove.dev/) | Yüksek hacimli ROS 2/MCAP sensör kayıtlarını (nokta bulutu, kamera, telemetri, 3B sahne) tarayıcı üzerinden senkronize biçimde görselleştirerek saha hata ayıklama süresini dramatik biçimde kısaltır. |
| **CARLA / AirSim (Colosseum)** | [carla.org](https://carla.org/) · [AirSim](https://microsoft.github.io/AirSim/) ([Colosseum](https://github.com/CodexLabsLLC/Colosseum)) | Unreal Engine tabanlı fotogerçekçi hava durumu, ışık ve şehir/arazi senaryolarıyla otonom algılama ve bilgisayarlı görü algoritmalarına sentetik eğitim ve doğrulama ortamı sağlar. |

---

## 🧠 2. Edge-AI & Bilgisayarlı Görü

Gömülü GPU/NPU üzerinde düşük gecikmeli hedef tespiti, takip, EO/IR (elektro-optik/termal) görüntü işleme ve model optimizasyon araçları.

| Araç / Proje | Resmi Bağlantı | Savunma Mühendisleri Neden Kullanır? |
| :--- | :--- | :--- |
| **OpenCV** | [opencv.org](https://opencv.org/) | Kamera kalibrasyonu, görüntü stabilizasyonu, optik akış ve CUDA hızlandırmalı klasik görüntü işleme algoritmalarıyla EO/IR gimbal boru hatlarının temel taşını oluşturur. |
| **ONNX Runtime** | [onnxruntime.ai](https://onnxruntime.ai/) | Eğitilen yapay zeka modellerini çerçeveden bağımsız tek bir formatta CPU, GPU ve gömülü hızlandırıcılarda taşınabilir ve yüksek performansla çalıştırır. |
| **NVIDIA TensorRT** | [developer.nvidia.com/tensorrt](https://developer.nvidia.com/tensorrt) | Katman birleştirme ve FP16/INT8 kuantizasyon optimizasyonlarıyla NVIDIA Jetson üzerindeki çıkarım (inference) gecikmesini milisaniye seviyesine indirerek gerçek zamanlı hedef takibini mümkün kılar. |
| **NVIDIA DeepStream SDK** | [developer.nvidia.com/deepstream-sdk](https://developer.nvidia.com/deepstream-sdk) | GStreamer tabanlı sıfır-kopya (zero-copy) video boru hatlarıyla çoklu EO/IR kamera akışlarını, TensorRT çıkarımını ve nesne takibini tek bir uç cihazda darboğazsız işler. |
| **Ultralytics / YOLO** | [github.com/ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | Hızlı eğitim, veri artırma ve tek komutla ONNX/TensorRT dışa aktarım yeteneğiyle İHA/İDA platformlarında gerçek zamanlı nesne tespiti ve segmentasyon prototiplerini hızlandırır. |
| **OpenVINO** | [docs.openvino.ai](https://docs.openvino.ai/) | Intel CPU, dahili GPU ve NPU barındıran dayanıklı (rugged) gömülü görev bilgisayarlarında ekstra harici GPU olmadan yüksek verimli çıkarım yapılmasını sağlar. |
| **Netron** | [netron.app](https://netron.app/) | ONNX, TensorRT ve TFLite model graflarını katman katman görselleştirerek kuantizasyon hatalarını, desteklenmeyen operatörleri ve tensör boyut uyuşmazlıklarını anında teşhis eder. |
| **NVIDIA Triton Inference Server** | [github.com/triton-inference-server/server](https://github.com/triton-inference-server/server) | Komuta-kontrol merkezleri ve uç sunucularda birden fazla yapay zeka modelini dinamik gruplama (batching) ile eşzamanlı ve düşük gecikmeyle servis eder. |

---

## 💻 3. Gömülü Sistemler, RTOS & Donanım Tasarımı

Deterministik mikrodenetleyici yazılımları, aviyonik haberleşme arayüzleri, PCB tasarımı ve donanım seviyesinde hata ayıklama ekosistemi.

| Araç / Proje | Resmi Bağlantı | Savunma Mühendisleri Neden Kullanır? |
| :--- | :--- | :--- |
| **FreeRTOS** | [freertos.org](https://www.freertos.org/) | Küçük bellek ayak izi, deterministik görev zamanlayıcısı ve MISRA uyumlu sertifikasyon mirasıyla (SafeRTOS) görev kritik mikrodenetleyici yazılımlarında endüstri standardı olarak kullanılır. |
| **Zephyr RTOS** | [zephyrproject.org](https://zephyrproject.org/) | Linux benzeri DeviceTree donanım soyutlaması, yerleşik ağ/BLE/CAN yığınları ve bellek koruma (MPU) desteğiyle modern çok çekirdekli gömülü platformları tek kod tabanında yönetir. |
| **STM32Cube / libopencm3** | [STM32Cube](https://www.st.com/en/ecosystems/stm32cube.html) · [libopencm3.org](https://libopencm3.org/) | STM32Cube hızlı çevre birimi ve HAL/LL yapılandırması sunarken, libopencm3 üretici bağımlılığı olmadan hafif ve tamamen açık kaynaklı bare-metal ARM Cortex-M sürücüleri yazmayı sağlar. |
| **PlatformIO** | [platformio.org](https://platformio.org/) | Çapraz derleme araç zincirlerini, kütüphane sürümlerini ve gömülü birim testlerini tek yapılandırma dosyasıyla otomatikleştirerek gömülü projelerde CI/CD disiplini kurar. |
| **OpenOCD** | [openocd.org](https://openocd.org/) | JTAG/SWD arayüzleri üzerinden mikrodenetleyicilere yazılım yükleme, GDB ile donanım kesme noktası (breakpoint) koyma ve otomatik üretim/test betikleri çalıştırma imkânı verir. |
| **KiCad** | [kicad.org](https://www.kicad.org/) | Çok katmanlı yüksek hızlı PCB yerleşimi, diferansiyel çift yönlendirme ve 3B mekanik doğrulama özellikleriyle kurumsal lisans maliyeti olmadan üretime hazır aviyonik/görev kartları tasarlar. |
| **PulseView / sigrok** | [sigrok.org](https://sigrok.org/) | SPI, I2C, UART, CAN ve SWD gibi donanım hatlarındaki zamanlama hatalarını ve protokol çerçevelerini ucuz USB lojik analizörlerle çözerek gömülü hata ayıklamayı hızlandırır. |
| **Renode** | [renode.io](https://renode.io/) | Fiziksel donanım veya çoklu sensör düğümü olmadan ARM/RISC-V işlemcileri ve çevre birimlerini tam deterministik biçimde emüle ederek gömülü yazılımları CI hattında otomatik test eder. |

---

## ⚡ 4. FPGA, ASIC & Dijital Doğrulama

Radar/EH sinyal işleme, düşük gecikmeli kriptografi ve DO-254 tarzı donanım doğrulama akışları için açık kaynak RTL araçları.

| Araç / Proje | Resmi Bağlantı | Savunma Mühendisleri Neden Kullanır? |
| :--- | :--- | :--- |
| **Verilator** | [veripool.org/verilator](https://www.veripool.org/verilator/) | Verilog/SystemVerilog kodlarını çok iş parçacıklı C++'a derleyerek büyük dijital tasarımları geleneksel simülatörlerden katbekat hızlı ve deterministik biçimde doğrular. |
| **Yosys** | [yosyshq.net/yosys](https://yosyshq.net/yosys/) | Açık kaynaklı RTL sentez ve biçimsel doğrulama (formal verification) çerçevesiyle donanım tasarımlarındaki mantık hatalarını ve köşe durumlarını matematiksel olarak yakalar. |
| **cocotb** | [cocotb.org](https://www.cocotb.org/) | Karmaşık SystemVerilog testbench'leri yerine Python ile korutin tabanlı donanım doğrulama senaryoları ve referans model (golden model) karşılaştırmaları yazmayı sağlar. |
| **GTKWave** | [gtkwave.sourceforge.net](https://gtkwave.sourceforge.net/) | VCD ve FST dalga formu dökümlerini saat döngüsü hassasiyetinde inceleyerek AXI/Wishbone veri yolu ve boru hattı zamanlama hatalarını görsel olarak ayıklar. |
| **RISC-V / PicoRV32** | [riscv.org](https://riscv.org/) · [PicoRV32](https://github.com/YosysHQ/picorv32) | Dışa bağımlılığı olmayan açık işlemci mimarisi (RISC-V) ve kompakt Verilog çekirdeği (PicoRV32) ile milli/özgün SoC ve FPGA içi yardımcı kontrolcü tasarımlarına temel oluşturur. |
| **OpenLane** | [github.com/The-OpenROAD-Project/OpenLane](https://github.com/The-OpenROAD-Project/OpenLane) | RTL kodundan üretime hazır GDSII serimine (RTL-to-GDSII) kadar tüm ASIC fiziksel tasarım akışını otomatikleştirerek çip tasarım pratiğini erişilebilir kılar. |

---

## 📡 5. RF, SDR & Sinyal İşleme

Elektronik harp (EH), spektrum izleme, taktik veri linki demodülasyonu, anten simülasyonu ve sayısal sinyal işleme (DSP) araçları.

| Araç / Proje | Resmi Bağlantı | Savunma Mühendisleri Neden Kullanır? |
| :--- | :--- | :--- |
| **GNU Radio** | [gnuradio.org](https://www.gnuradio.org/) | Gerçek zamanlı modülasyon/demodülasyon, filtreleme ve taktik dalga şekli (waveform) prototiplerini C++ ve Python bloklarıyla doğrudan SDR donanımı üzerinde çalıştırır. |
| **SDR++** | [sdrpp.org](https://www.sdrpp.org/) | Hafif, çoklu platform ve eklenti tabanlı spektrum/şelale arayüzüyle sahada hızlı RF tarama, frekans izleme ve IQ kaydı alınmasını sağlar. |
| **Inspectrum** | [github.com/miek/inspectrum](https://github.com/miek/inspectrum) | Kaydedilmiş ham IQ sinyallerini zaman-frekans spektrogramı üzerinde inceleyerek bilinmeyen RF protokollerinin sembol hızını, modülasyon türünü ve paket yapısını tersine mühendislikle çözer. |
| **SoapySDR** | [github.com/pothosware/SoapySDR](https://github.com/pothosware/SoapySDR) | RTL-SDR'dan PlutoSDR ve USRP'ye kadar tüm SDR donanımlarını tek bir C++/Python soyutlama katmanı altında toplayarak yazılımın donanımdan bağımsız taşınabilirliğini sağlar. |
| **Liquid-DSP** | [liquidsdr.org](https://liquidsdr.org/) | Harici bağımlılığı olmayan saf C tabanlı yüksek performanslı DSP kütüphanesiyle gömülü sistemlerde ve özel RF alıcı-vericilerinde filtre, eşitleyici ve senkronizasyon blokları kurar. |
| **openEMS** | [openems.de](https://www.openems.de/) | FDTD tabanlı tam dalga elektromanyetik alan çözücüsüyle pahalı ticari yazılımlara ihtiyaç duymadan mikroşerit anten, radar kesit alanı (RCS) ve RF devre simülasyonları yapar. |
| **NanoVNA-Saver** | [github.com/NanoVNA-Saver/nanovna-saver](https://github.com/NanoVNA-Saver/nanovna-saver) | Uygun maliyetli vektör ağ analizörlerinden (NanoVNA) S11/S21 parametrelerini ve VSWR/Smith diyagramlarını hassas biçimde toplayarak anten ve RF filtre empedans uyumunu doğrular. |

---

## 🛡️ 6. Siber Güvenlik & Ağ Çekirdeği

Gömülü firmware tersine mühendisliği, yüksek hızlı paket işleme, taktik ağ analizi ve çekirdek (kernel) seviyesi siber savunma araçları.

| Araç / Proje | Resmi Bağlantı | Savunma Mühendisleri Neden Kullanır? |
| :--- | :--- | :--- |
| **Ghidra** | [ghidra-sre.org](https://ghidra-sre.org/) | NSA tarafından geliştirilen çoklu mimari (ARM, MIPS, PowerPC, x86) decompiler ve analiz altyapısıyla gömülü cihaz firmware'lerindeki zafiyetleri ve zararlı yazılımları inceler. |
| **Wireshark** | [wireshark.org](https://www.wireshark.org/) | Özel protokol çözücüleri (Lua/C dissectors) ile MAVLink, DDS, MIL-STD Ethernet ve taktik ağ trafiğini paket düzeyinde inceleyip gecikme/kayıp analizi yapar. |
| **Scapy** | [scapy.net](https://scapy.net/) | Python üzerinden özel ağ paketleri oluşturma, enjekte etme ve fuzzing yeteneğiyle savunma ağ ekipmanlarının ve protokol yığınlarının dayanıklılığını test eder. |
| **Suricata** | [suricata.io](https://suricata.io/) | Çok iş parçacıklı derin paket inceleme (DPI) ve kural tabanlı saldırı tespit/önleme (IDS/IPS) motoruyla kritik altyapı ve taktik ağ geçitlerini gerçek zamanlı korur. |
| **eBPF / BCC** | [ebpf.io](https://ebpf.io/) · [BCC](https://github.com/iovisor/bcc) | Linux çekirdeğini yeniden derlemeden güvenli sandbox içinde ultra düşük gecikmeli paket filtreleme (XDP), sistem çağrısı izleme ve gerçek zamanlı performans profilleme sağlar. |
| **DPDK** | [dpdk.org](https://www.dpdk.org/) | İşletim sistemi çekirdeğini atlayıp (kernel bypass) ağ kartından doğrudan kullanıcı alanına veri aktararak 10/40/100 Gbps hızlarında güvenlik duvarı ve DDoS engelleme sistemleri geliştirir. |
| **Radare2** | [rada.re](https://rada.re/n/) | Komut satırı ve betik odaklı hafif tersine mühendislik çerçevesiyle otomasyon hatlarında ve sınırlı kaynaklı gömülü Linux ortamlarında hızlı ikili dosya (binary) analizi yapar. |

---

## 🧰 7. Başlangıç İçin Uygun Bütçeli Donanım Kartları

Ev laboratuvarında gerçek donanım pratiği yapmak ve GitHub portfolyonuza çalışan donanım kanıtı eklemek için fiyat/performans oranı en yüksek geliştirme kartları.

| Donanım Kartı | Yaklaşık Bütçe | Hedef Kulvar | Savunma Mühendisleri Neden Kullanır? |
| :--- | :---: | :--- | :--- |
| **[STM32 Nucleo](https://www.st.com/en/evaluation-tools/stm32-nucleo-boards.html) / BluePill** | 5–25 USD | Gömülü & RTOS | Dahili ST-LINK hata ayıklayıcısı (Nucleo) ve endüstride yaygın ARM Cortex-M4/M7 mimarisiyle FreeRTOS, DMA, CAN-FD ve bare-metal sürücü geliştirme pratiği sunar. |
| **[ESP32-S3](https://www.espressif.com/en/products/socs/esp32-s3)** | 8–18 USD | Gömülü, Edge-AI & IoT | Çift çekirdekli yapısı, vektör (SIMD) yapay zeka komut seti ve Wi-Fi/BLE desteğiyle düşük güçlü telemetri düğümleri ve mikro uçta yapay zeka prototipleri üretir. |
| **[Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) / [Jetson Orin Nano](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/)** | 60–250 USD | Edge-AI & Otonomi | Raspberry Pi 5 bütçe dostu ROS 2/MAVSDK görev bilgisayarı sunarken, Jetson Orin Nano gerçek İHA/İDA platformlarında kullanılan CUDA/TensorRT/DeepStream yığınını birebir çalıştırır. |
| **[RTL-SDR Blog V4](https://www.rtl-sdr.com/v4/) / [PlutoSDR](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/adalm-pluto.html)** | 35–250 USD | RF, SDR & EH | RTL-SDR V4 pasif spektrum dinleme ve ADS-B/uydu alımı için en ucuz giriş kapısıyken, tam çift yönlü (TX/RX) PlutoSDR 6 GHz'e kadar aktif radar ve haberleşme denemeleri yapmayı sağlar. |
| **[Tang Nano](https://wiki.sipeed.com/hardware/en/tang/index.html) / [iCEBreaker FPGA](https://icebreaker-fpga.org/)** | 15–75 USD | FPGA & Dijital Tasarım | Tamamen açık kaynak araç zinciriyle (Yosys + nextpnr) çalışabilmeleri sayesinde yüksek bütçeli kartlara gerek kalmadan Verilog, UART/SPI çekirdekleri ve RISC-V işlemci sentezi pratiği verir. |
| **[24 MHz 8-Kanal USB Logic Analyzer](https://sigrok.org/wiki/Fx2lafw)** | 10–15 USD | Gömülü Donanım Debugging | PulseView/sigrok ile tam uyumlu çalışarak SPI, I2C, UART ve PWM sinyallerindeki donanım hatalarını osiloskop bütçesi olmadan saniyeler içinde görünür kılar. |

---

> [!TIP]
> **Bu Araçları Portfolyoya Nasıl Dönüştürürsünüz?**
> Araçları tek tek kurmak tek başına yeterli değildir; bu araçları birleştirerek ölçülebilir bir mühendislik çıktısı (benchmark, demo video, mimari diyagram) üretmeniz gerekir. Somut uygulama fikirleri için **[💡 Açık Kaynak Proje Fikirleri](../rehber/acik-kaynak-proje-fikirleri.md)** ve adım adım öğrenme sırası için **[🗺️ Teknik Yol Haritası](../rehber/teknik-yol-haritasi.md)** rehberlerine göz atın.

---

[← Ana Sayfaya Dön](../../README.md) · [🗺️ Teknik Yol Haritası](../rehber/teknik-yol-haritasi.md) · [💡 Proje Fikirleri](../rehber/acik-kaynak-proje-fikirleri.md)
