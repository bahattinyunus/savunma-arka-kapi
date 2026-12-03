# 🛠️ Portfolyo ve GitHub Rehberi: Diplomasız / 3.0 Altı GNO ile Teknik Lideri İkna Etmek

Ana yüklenici devlerin işe alım portalları seni ilk 15.000 sıralama veya 3.00 GNO filtresinden geçiremeyebilir. Ancak Teknokent koridorlarındaki 30–150 kişilik savunma sanayii alt yüklenicilerinde durum farklıdır: **Orada teslim edilmesi gereken gerçek bir sistem, yetiştirilmesi gereken bir saha testi ve çözülmesi gereken bir mühendislik problemi vardır.**

Bir CTO, Mühendislik Müdürü veya Takım Lideri senin GitHub profilini açtığında aklındaki tek soru şudur:
> *"Bu kişi Pazartesi günü ekibe katılsa, eline bir Jetson veya STM32 kartı verdiğimizde sorunu kendi başına çözebilir mi?"*

Bu rehber, özgeçmişindeki akademik eksikleri **doğrulanabilir mühendislik kanıtlarıyla (Proof of Work)** nasıl gölgede bırakacağını adım adım anlatır.

---

## 1. GitHub Profilini "30 Saniyelik Mühendislik Vitrini"ne Çevir

Teknik bir liderin senin profiline ayıracağı ilk süre ortalama **30–45 saniyedir**. Bu sürede gözüne çarpan şey; dağınık ödev repoları değil, çalışan sistemler olmalıdır.

### Profil README'si (Az Laf, Çok Sinyal)
Profilindeki `<kullanici-adin>/<kullanici-adin>` reposunu süslü rozetlerle (badge çöplüğü) ve anlamsız "%85 C++, %90 Python" barlarıyla doldurma. Onun yerine şu net yapıyı kullan:

- **1-2 cümlelik odak tanımı:** Ne inşa ediyorsun? *(Örn: "Gömülü C++20, FreeRTOS ve ROS2 tabanlı otonom sistemler geliştiriyorum. Donanım-yazılım sınırında gecikme optimizasyonu üzerine çalışıyorum.")*
- **Çalıştığın donanım ve platformlar:** STM32H7, NVIDIA Jetson Orin, Xilinx Zynq, Pixhawk/PX4, RTL-SDR, Linux RT-Preempt vb.
- **Öne çıkan 3 çalışma:** Her biri tek satır açıklama + ölçülebilir sonuç + link.
- **İletişim:** E-posta, LinkedIn ve teknik blog linki.

### Pinned (Sabitlenmiş) 4–6 Repo Kuralı
Profiline sadece **en güçlü 4 ila 6 reponu** sabitle. İdeal bir savunma/derin-teknoloji portfolyosu şu dağılıma benzer:
1. **Ana Sistem Projesi:** Uçtan uca çalışan bir ROS2 otonomi yığını, uçuş/dalış kontrolcüsü veya gerçek zamanlı algılama hattı.
2. **Düşük Seviye / Donanım Projesi:** Bare-metal veya RTOS sürücüsü, CAN-FD/MAVLink protokol ayrıştırıcısı, FPGA HDL modülü veya C++20 kütüphanesi.
3. **Performans / Optimizasyon Projesi:** TensorRT INT8 çıkarım hattı, CUDA çekirdeği, DSP/SDR sinyal dekoderi veya sıfır-kopya (zero-copy) veri boru hattı.
4. **Araç / Simülasyon / Test Altyapısı:** Gazebo/Isaac Sim ortamı, Hardware-in-the-Loop (HIL) test betiği veya telemetri görselleştirme aracı.

### Repo Hijyeni
- **Anlamlı commit geçmişi:** `"fix"`, `"update"`, `"asdfg"` yerine `"fix(dma): prevent ring buffer overrun on 921600 baud UART"` gibi teknik mesajlar yaz.
- **Temiz dizin yapısı:** `src/`, `include/`, `docs/`, `bench/`, `tests/`, `docker/` gibi standart bir düzen kur.
- **Tekrarlanabilir derleme:** Derleme talimatları eksiksiz olsun (`CMakeLists.txt`, `Dockerfile`, `package.xml`, `platformio.ini`). Kodu klonlayan bir mühendis 2 komutta derleyebilmeli.

---

## 2. Donanım, Gömülü, AI ve ROS2 Projeleri İçin Altın Standart README Şablonu

Kodun ne kadar iyi olursa olsun, README'si boş bir repo **yok hükmündedir**. Kimse ne işe yaradığını anlamadığı 40 dosyalık bir C++ reposunu satır satır okumaz.

Aşağıdaki yapıyı tüm ana projelerinde standart olarak kullan:

````markdown
# <Proje Adı> — Tek Cümlelik Net Tanım

> Örn: NVIDIA Jetson Orin Nano üzerinde 1080p termal/RGB akıştan 42 FPS hızında
> küçük hedef tespiti ve ROS2 hedef takibi yapan TensorRT + C++20 algılama düğümü.

![Çalışan Sistem Demosu](docs/demo.gif)
<!-- Alternatif: 30-60 saniyelik YouTube / HIL test videosu linki -->

## 🎯 Problem ve Amaç
Bu repo hangi gerçek saha problemini çözüyor? (2-3 cümle, gereksiz teori yok.)

## 🏗️ Sistem Mimarisi
Veri sensörden çıkıp aktüatöre/çıktıya gidene kadar hangi aşamalardan geçiyor?
(Mermaid diyagramı veya net bir blok şema ekle.)

```mermaid
flowchart LR
    CAM["MIPI/RTSP Kamera"] --> GST["GStreamer Zero-Copy"]
    GST --> TRT["TensorRT INT8 Engine"]
    TRT --> TRK["ByteTrack / Kalman Filtresi"]
    TRK --> ROS["ROS2 /target_pose (100Hz)"]
```

## 📊 Benchmark ve Performans Metrikleri
Sadece "hızlı çalışıyor" deme, **ölç ve tabloya koy**.

| Konfigürasyon | Çözünürlük | Ortalama Gecikme (ms) | FPS | GPU Bellek | Güç Tüketimi |
| :--- | :---: | :---: | :---: | :---: | :---: |
| PyTorch FP32 (Baseline) | 640x640 | 84.2 ms | 11.8 | 1.8 GB | 15W |
| TensorRT FP16 | 640x640 | 21.5 ms | 46.5 | 620 MB | 12W |
| TensorRT INT8 (Calibrated) | 640x640 | 12.1 ms | 82.6 | 410 MB | 10W |

*(Gömülü projeler için: Flash/RAM kullanımı KB cinsinden, ISR gecikmesi µs cinsinden, maksimum döngü frekansı Hz cinsinden yazılır.)*

## 🔌 Donanım / HIL Kurulumu (Hardware-in-the-Loop)
- **Kart / İşlemci:** STM32H743VIT6 / Jetson Orin Nano 8GB / Xilinx Zybo Z7
- **Sensörler & Arayüzler:** IMU (SPI @ 10MHz), GNSS (UART @ 115200), CAN-FD (2 Mbps)
- **Yazılım Ortamı:** Ubuntu 22.04, ROS2 Humble, JetPack 6.0, GCC 12.3
- **Bağlantı / Pinout:** `docs/wiring.png`

## 🚀 Kurulum ve Çalıştırma
```bash
git clone https://github.com/kullanici/proje-adi.git
cd proje-adi
docker compose up --build
```

## 🧠 Tasarım Kararları ve Trade-off'lar (En Kritik Bölüm)
- **Neden `std::vector` yerine sabit boyutlu (static) Ring Buffer kullandım?**
  Gerçek zamanlı döngüde dinamik bellek tahsisi (heap fragmentation) ve öngörülemeyen gecikme sıçramalarını önlemek için.
- **Neden FastDDS yerine CycloneDDS seçtim?**
  Yüksek frekanslı nokta bulutu yayınında (LiDAR) paylaşımlı bellek (shared memory) ile gecikme varyansını düşürdüğü için.
- **Bilinen Kısıtlar ve Sonraki Adımlar:**
  Eksiklerin farkında olman olgun mühendislik göstergesidir.
````

> **Altın Kural:** README'nin en tepesinde çalışan sistemin **10-15 saniyelik bir GIF'i** veya **YouTube demo linki** olsun. Bir RViz ekranı, Gazebo simülasyonu, osiloskop/logic analyzer yakalaması veya gerçek donanım üzerinde yanıp sönen/hareket eden sistem, bin satır özgeçmişten daha etkilidir.

---

## 3. Profiline ASLA Koymaman Gerekenler (Kırmızı Bayraklar)

Bir teknik liderin profilini 5 saniyede kapatmasına neden olan klasik hatalar:

- ❌ **Tutorial klonları:** "Todo App", Kaggle Titanic notebook'u, Udemy'den birebir kopyalanmış OpenCV yüz tanıma veya ChatGPT API sarmalayıcısı. Bunları öğrenmek için yapabilirsin ama **private** tut, vitrine koyma.
- ❌ **Boş fork'lar:** Üzerine tek satır kod eklemediğin veya PR açmadığın 30 tane açık kaynak projeyi forklayıp profilini çöplüğe çevirme.
- ❌ **Sahipsiz ve README'siz repolar:** `proje_v2_son_final`, `deneme123`, içinde sadece tek bir `Initial commit` olan yarım kalmış repoları arşivle veya gizle.
- ❌ **Sahte yeşil kare (contribution graph) kasma:** Otomatik botlarla her gün boş commit atan profiller teknik liderler tarafından anında fark edilir ve güven kırar.
- ❌ **Gizlilik / NDA ihlali:** Staj yaptığın yerden, eski şirketinden veya gizli bir savunma projesinden alınmış kodları, şemaları veya gerçek saha verilerini **asla** paylaşma. Aynı mühendislik yeteneğini göstermek istiyorsan, tamamen sentetik veriyle sıfırdan temiz-oda (clean-room) bir açık kaynak örnek yaz.

---

## 4. Yüksek Sinyalli Teknik Blog Yazıları Yazmak

Kodun **ne** yaptığını gösterir; teknik blog yazısı ise **nasıl düşündüğünü, problemi nasıl teşhis ettiğini ve neden o mimariyi seçtiğini** gösterir. Medium, Substack veya kendi GitHub Pages sitende yayınlayacağın **3 adet derin teknik yazı**, mülakata doğrudan 1-0 önde başlamanı sağlar.

### Yazı Yazmak İçin Formül (5 Adım)
1. **Somut Problem:** "STM32 üzerinde 1 Mbps UART verisi alırken yüksek yük altında paket kaçırıyorduk."
2. **İlk Deneme ve Neden Patladı:** "Interrupt başına byte okuma yaklaşımı CPU'yu %70 tüketti ve diğer görevleri aç bıraktı."
3. **Ölçüm ve Teşhis:** Logic Analyzer, `perf`, `valgrind`, NVIDIA Nsight Systems veya RTOS trace ekran görüntüsü koy.
4. **Mühendislik Çözümü:** "DMA Circular Mode + Idle Line Interrupt + Lock-Free Ring Buffer mimarisine geçtik."
5. **Öncesi / Sonrası Tablosu:** CPU kullanımı %70'ten %4'e düştü, paket kaybı 0'a indi.

### Savunma ve Derin Teknoloji Liderlerinin İlgisini Çeken Konu Örnekleri
- **Edge-AI:** *"Jetson Orin Nano'da YOLOv8'i TensorRT INT8'e İndirirken Kalibrasyon Seti Seçimi ve mAP Kaybını %1 Altında Tutmak"*
- **Gömülü / RTOS:** *"FreeRTOS'ta Priority Inversion Tuzağı: Gerçek Donanımda Yeniden Üretme ve Mutex Priority Inheritance ile Çözüm"*
- **ROS2 / Otonomi:** *"ROS2 Humble'da Yüksek Frekanslı LiDAR + Kamera Senkronizasyonu ve Zero-Copy Intra-Process İletişim"*
- **SDR / Haberleşme:** *"RTL-SDR ve GNU Radio ile Gerçek Zamanlı Sinyal Yakalama: Frekans Kayması (CFO) ve Paket Senkronizasyonu"*
- **C++ / Sistem:** *"Gömülü Sistemlerde `malloc` Neden Yasaklanır? Kendi Deterministik Bellek Havuzumuzu (Pool Allocator) Yazmak"*

---

## 5. TEKNOFEST ve Öğrenci Takımı Tecrübesini Bireysel Kanıta Dönüştürmek

İHA, İDA, AUV, Roket veya Siber Güvenlik takımlarında çalışmak savunma alt yüklenicileri için büyük bir artıdır. Ancak teknik liderlerin kafasında haklı bir şüphe vardır:
> *"Bu takım 25 kişiydi. Bu aday gerçekten EKF sensör füzyonunu mu yazdı, yoksa sadece atölyede kablo tutup rapor mu biçimlendirdi?"*

Bu şüpheyi ortadan kaldırmak için takım tecrübeni **bireysel ve doğrulanabilir mühendislik kanıtına** çevir:

1. **Kendi Alt Sistemini İzole Et ve Belgele:**
   Takımın gizli olmayan veya yarışma sonrası açılabilen yazılım/donanım modüllerinden **bizzat senin yazdığın** parçayı (örneğin MAVLink yer istasyonu köprüsü, fail-safe durum makinesi, PID/L1 navigasyon modülü, su altı akustik ping filtresi) kendi profilinde modüler bir paket veya vaka analizi (Case Study) olarak sun.
2. **Commit ve PR İzini Göster:**
   Takım reposu açıksa, kendi açtığın Pull Request'lerin ve çözdüğün Issue'ların linklerini portfolyonda referans ver.
3. **"Arıza Otopsisi" (Post-Mortem) Yaz:**
   Kusursuz başarı hikâyeleri kimseyi ikna etmez; sahada yaşanan arızayı nasıl çözdüğün ikna eder.
   *Örnek:* `"Yarışma öncesi saha testinde İHA neden 40. saniyede GPS glitch'e girdi ve EKF2 parametreleriyle fail-safe mantığını nasıl yeniden tasarladık?"*
   Bu tarz bir post-mortem yazısı, seni 100 aday arasından anında ayırır.
4. **Kısa Saha Testi Videoları Çek:**
   Aracın sadece müzikli tanıtım klibini değil; **yer kontrol istasyonu telemetri grafiği + araç kamerası + terminal çıktısının** yan yana göründüğü 45 saniyelik ham mühendislik test videolarını paylaş.

---

## ✅ Yayına Almadan Önce 10 Maddelik Kontrol Listesi

- [ ] Profilimde sadece en güçlü 4–6 repo sabitli (pinned); ödev ve tutorial klonları gizli.
- [ ] Sabitlenen her repoda en üstte 10–15 saniyelik çalışan sistem GIF'i veya demo video linki var.
- [ ] En az 2 repoda sistem mimarisi diyagramı (blok şema / Mermaid) bulunuyor.
- [ ] En az 1 repoda gerçek donanım veya simülasyon üzerinde ölçülmüş gecikme / FPS / RAM / CPU benchmark tablosu var.
- [ ] Projelerimin README'sinde "Neden bu teknolojiyi/mimariyi seçtim?" (trade-off) bölümü yazılı.
- [ ] Kodu klonlayan biri için derleme/çalıştırma adımları (CMake, Docker, PlatformIO vb.) eksiksiz.
- [ ] Eski iş yeri veya gizli projelere ait tek bir satır NDA ihlali / şifre / API anahtarı yok.
- [ ] Uzmanlık alanımda kendi ölçüm ve teşhisimi içeren en az 1–2 teknik blog yazım yayında.
- [ ] TEKNOFEST / takım projemde **benim** üstlendiğim alt sistem, metrikleri ve saha testi kanıtıyla ayrı olarak belgelenmiş.
- [ ] Profilimden LinkedIn, teknik blog ve profesyonel e-posta adresime tek tıkla ulaşılabiliyor.

---

> **Sonraki Adım:** Portfolyon ve kanıtların hazırsa, bunları İK portallarında kaybolmadan doğrudan doğru mühendisin önüne koyma zamanı. Devam et: [Teknik Lidere Ulaşma Rehberi (Arka Kapı Playbook)](./teknik-lidere-ulasma.md)
