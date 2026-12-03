# 📄 CV, LinkedIn ve Başvuru Takip Şablonları

Bu paket, savunma sanayiindeki çevik alt yüklenicilere ve teknokent Ar-Ge ekiplerine başvururken **akademik filtreye takılmadan doğrudan mühendislik kanıtıyla öne çıkmanız** için hazırlanmış kopyala-yapıştır şablonları içerir.

> 💡 Bu şablonları [📂 Portfolyo ve GitHub Rehberi](../rehber/portfolyo-ve-github-rehberi.md) ve [🎯 Teknik Lidere Ulaşma Rehberi](../rehber/teknik-lidere-ulasma.md) ile birlikte kullanın.

---

## 1. Tek Sayfalık "Kanıt Odaklı" Mühendislik CV Şablonu

Standart CV'lerin aksine, bu şablonda **Eğitim / GNO en alttadır**. Teknik liderin ilk 10 saniyede gördüğü şey: **çalışan sistemler, ölçülebilir metrikler ve GitHub kanıtları**.

```markdown
# AD SOYAD
**Gömülü Sistemler / Edge-AI / Otonom Sistemler Mühendisi**
Ankara, Türkiye · [github.com/kullaniciadi](https://github.com/kullaniciadi) · [linkedin.com/in/kullaniciadi](https://linkedin.com/in/kullaniciadi) · ad.soyad@eposta.com

---

## TEKNİK YETKİNLİKLER
- **Diller:** C++17/20, C (Bare-Metal / MISRA-C farkındalığı), Python, Bash
- **Gömülü & Donanım:** STM32 (Cortex-M4/M7), FreeRTOS, Zephyr, CAN-FD, SPI/I2C/UART, DMA, SWD/Logic Analyzer
- **Edge-AI & Otonomi:** ROS2 (Humble/Jazzy), Gazebo, PX4/MAVSDK, NVIDIA Jetson, TensorRT (FP16/INT8), OpenCV CUDA
- **Araçlar:** Git, CMake, Docker, Linux (Yocto/Embedded), KiCad, Verilator

---

## ÖNE ÇIKAN MÜHENDİSLİK PROJELERİ (CANLI KANITLAR)

### Jetson Orin Nano Üzerinde Gerçek Zamanlı İHA Hedef Takip Hattı | [GitHub](https://github.com/...) · [Demo Video](https://youtu.be/...)
- TensorRT **INT8 kalibrasyon** ve DeepStream NVMM zero-copy pipeline ile uçtan uca çıkarım gecikmesini **44 ms → 11.8 ms**'ye düşürdüm (**84 FPS @ 720p**).
- ROS2 Humble + MAVSDK üzerinden offboard kontrol düğümü yazarak Gazebo SITL ve gerçek sahada **%96 hedef kilitleme kararlılığı** elde ettim.

### STM32H7 Üzerinde Deterministik CAN-FD Telemetri & Watchdog Yazılımı | [GitHub](https://github.com/...)
- DMA + lock-free SPSC ring buffer mimarisiyle **1 kHz** sensör örneklemesinde sıfır paket kaybı sağladım (CPU yükü < %14).
- FreeRTOS görev sağlığı izleyici (heartbeat watchdog) ve `.noinit` RAM tabanlı HardFault kara kutu loglayıcısı geliştirdim.

---

## SAHA VE TAKIM DENEYİMİ

### İHA / İDA Otonomi Alt Sistem Sorumlusu — [Takım Adı] (TEKNOFEST) | *2024 – 2025*
- 14 kişilik ekipte uçuş bilgisayarı–otopilot haberleşme köprüsünü ve GNSS kesintisinde optik akış yedekli konum kestirimini sıfırdan yazdım.
- 30+ saha uçuş testinde log analizi ve arıza sonrası kök neden (post-mortem) iyileştirmelerini yürüttüm.

---

## EĞİTİM
**[Üniversite Adı]** — Bilgisayar / Elektrik-Elektronik Mühendisliği (Lisans, 2021 – 2025)
*Not: GNO 3.00 altındaysa CV'ye yazmak zorunda değilsiniz; projeleriniz ve ölçülebilir sonuçlarınız konuşsun.*
```

### ❌ Zayıf vs. ✅ Savunma Seviyesi CV Maddesi Dönüşümü

| ❌ Zayıf (Eleme Sebebi) | ✅ Güçlü (Mülakat Getiren) |
| :--- | :--- |
| "TEKNOFEST İHA takımında görüntü işleme yaptım." | "Jetson Xavier NX üzerinde TensorRT FP16 + ByteTrack ile 60 FPS hedef takip düğümü yazarak uçtan uca gecikmeyi 16 ms altında tuttum." |
| "STM32 ile sensör okudum." | "STM32F4 üzerinde SPI DMA + FreeRTOS kuyruk yapısıyla 500 Hz IMU verisini sıfır kesme kaybıyla işleyen sürücü geliştirdim." |
| "FPGA ders projesi yaptım." | "Artix-7 FPGA'da Verilog ile 16-tap pipelined FIR filtresi sentezledim; Verilator/cocotb testbench ile doğrulayıp 150 MHz zamanlama kapanışı aldım." |

---

## 2. LinkedIn Profil Optimizasyonu

### Başlık (Headline) Formülleri
- **Edge-AI & Otonomi:** `Edge-AI & Otonom Sistemler Mühendisi | C++ · ROS2 · TensorRT · NVIDIA Jetson · PX4`
- **Gömülü & FPGA:** `Gömülü Sistemler & RTOS Mühendisi | C/C++ · STM32 · FreeRTOS · CAN-FD · FPGA (Verilog)`
- **RF & Elektronik Harp:** `RF / SDR & Sinyal İşleme Mühendisi | GNU Radio · DSP · C++ · FPGA · Anten & VNA`
- **Siber Güvenlik:** `Ofansif Siber Güvenlik & Sistem Mühendisi | Linux Kernel · eBPF · C/C++ · Tersine Mühendislik`

### Kısa "Hakkında" (About) Şablonu

```text
Teoriden çok çalışan donanım ve deterministik kod üretmeye odaklanan bir mühendisim.
C/C++, [ROS2 / FreeRTOS / FPGA / SDR] ve [Jetson / STM32 / Linux] üzerinde düşük gecikmeli,
sahada test edilmiş sistemler geliştiriyorum.

Öne çıkan açık kaynak çalışmalarım:
• [Proje 1 — 1 satır metrik + GitHub linki]
• [Proje 2 — 1 satır metrik + Demo video linki]

Savunma teknolojileri ve derin teknoloji Ar-Ge ekiplerinde doğrudan ürüne dokunan rollerle ilgileniyorum.
```

---

## 3. Başvuru & Arka Kapı Takip Tablosu (CRM)

Dağınık başvurular yerine haftalık **5–8 hedefli, kanıtlı temas** yürütün. Bu tabloyu kendi Notion/Obsidian/Markdown dosyanıza kopyalayın (veya **[İnteraktif Web Radarındaki](../site/index.html) "🎯 Hedef Listem → 📋 Markdown Kopyala"** özelliğiyle otomatik üretin!):

```markdown
| Şirket | Kategori | Teknik Lider / İletişim | Gönderilen Kanıt (Repo / Demo) | İlk Temas | 7. Gün Takip | Durum | Notlar |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| Kuartis | Edge-AI & Otonomi | Ar-Ge Takım Lideri | `ros2-usv-tracker` (Video) | 2026-12-03 | 2026-12-10 | 🟡 Beklemede | İDA otonomi ekibi |
| ElectraIC | Gömülü & FPGA | FPGA Lead | `axi-fir-verilator` (Testbench) | 2026-12-04 | 2026-12-11 | 🟢 Mülakat | Canlı Verilog sorusu |
```

---

## 4. Takip (Follow-up) ve Mülakat Sonrası Şablonlar

### 7. Gün Değer Katan Takip Mesajı (Cevap Gelmediyse)

> Merhaba [İsim] Bey/Hanım,
>
> Geçen hafta [Şirket Adı]'nın [odak alanı] çalışmaları üzerine kısa bir mesaj paylaşmıştım. Yoğunluğunuzu biliyorum; bu hafta paylaştığım [proje adı] reposuna **[yeni eklenen somut iyileştirme: örn. INT8 benchmark tablosu / CAN-FD hata enjeksiyon testi]** ekledim: `[Link]`
>
> Ekibinizde [pozisyon/alan] tarafında uygun bir ihtiyaç olursa 10 dakikalık kısa bir teknik tanışma yapmak isterim. İyi çalışmalar dilerim.

### Teknik Mülakat Sonrası Teşekkür Mesajı (24 Saat İçinde)

> Merhaba [İsim] Bey/Hanım,
>
> Bugünkü teknik görüşme ve [konuşulan teknik konu: örn. DMA cache tutarlılığı / ROS2 QoS mimarisi] üzerine paylaştığınız değerli yaklaşım için teşekkür ederim. Görüşmede değindiğimiz [spesifik teknik nokta] üzerine kısa bir karşılaştırma notu/kod örneği hazırladım, ilginizi çekerse burada: `[Gist / Repo Linki]`
>
> Sürecin devamı için haberlerinizi bekliyorum, iyi çalışmalar.
