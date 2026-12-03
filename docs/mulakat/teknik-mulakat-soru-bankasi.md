<p align="center">
  <img src="../../assets/portfolio-blueprint.jpg" alt="Savunma Teknolojileri Teknik Mülakat Soru Bankası" width="100%" />
</p>

# ⚔️ Savunma Teknolojileri Teknik Mülakat Soru Bankası

Bu doküman, savunma sanayiindeki çevik alt yükleniciler ve derin teknoloji firmalarının (**Kuartis, ElectraIC, Tualcom, Pavotek, SDT, OpenZeka, MilSOFT, YALTES, Titra, Yongatek** vb.) teknik mülakatlarında **kıdemli mühendis ve takım liderlerinin gerçekten sorduğu** yüksek sinyalli sorulardan oluşur.

Akademik ezber yerine **donanım gerçeği, bellek modeli, zamanlama bütçesi, determinizm ve saha arıza senaryoları** odaklıdır. Her soru kapalı (`<details>`) cevap bloğuyla gelir — önce kendi cevabını yüksek sesle kurgula, sonra açıp karşılaştır.

> **Mülakatta Kıdemli Seviyeye Çıkaran Altın Kural:** Sadece *"nedir?"* sorusunu cevaplama. Her cevapta şu üç boyutu mutlaka bağla: **(1) Donanımda/çekirdekte gerçekte ne olur?** **(2) Hangi koşulda bozulur (failure mode)?** **(3) Sahada/laboratuvarda bunu nasıl ölçer ve doğrularsın?**

---

## 🧭 Hızlı Gezinme (4 Kulvar · 27 Soru)

| Kulvar | Odak Alanı | Soru Sayısı |
| :--- | :--- | :---: |
| **[1. C / C++ & Gömülü Sistemler (RTOS)](#1-c--c--gömülü-sistemler-rtos)** | `volatile`/`const`, alignment, DMA & cache coherency, ISR, Priority Inversion, lock-free ring buffer, RAII vs static allocation, MISRA-C | **8** |
| **[2. Edge-AI, Görüntü İşleme & ROS2 / Otonomi](#2-edge-ai-görüntü-işleme--ros2--otonomi)** | TensorRT INT8 quantization & calibration, ROS2 DDS QoS, TF2 zaman senkronizasyonu, Kalman/EKF, Jetson latency darboğazı, Zero-Copy | **6** |
| **[3. RF, DSP, Elektronik Harp & FPGA](#3-rf-dsp-elektronik-harp--fpga)** | Nyquist & aliasing, IQ örnekleme, FFT windowing & spectral leakage, CDC & metastability, Setup/Hold timing, CFAR, FIR vs IIR | **7** |
| **[4. Sistem Tasarımı & Saha Senaryoları](#4-sistem-tasarımı--saha-senaryoları)** | GNSS-denied navigasyon, DDIL taktik link, Watchdog & Blackbox, Failsafe FSM, Secure Boot & A/B OTA, Donanımsal zaman senkronizasyonu | **6** |

---

## 1. C / C++ & Gömülü Sistemler (RTOS)

### Soru 1: `const volatile` niteleyicileri aynı değişkende ne anlama gelir? `volatile` tek başına thread-safety sağlar mı?
**Etiketler:** `C/C++` · `MMIO` · `Derleyici Optimizasyonu`

<details>
<summary><strong>Cevabı Gör</strong></summary>

`const` ve `volatile` birbirine zıt değil, tamamen ortogonal iki niteleyicidir:

- **`const`:** "Bu bellek adresine **bu yazılım kodu** yazma işlemi yapamaz" (derleme zamanı sözleşmesi).
- **`volatile`:** "Bu adresin değeri, derleyicinin göremediği dış bir aktör (**donanım register'ı, DMA veya ISR**) tarafından her an değişebilir; dolayısıyla her okumayı gerçekten bellekten yap, register'da önbellekleme veya döngü dışına taşıma."

En klasik kullanım alanı **salt-okunur donanım durum register'larıdır (MMIO Status / ADC Data Register)**:

```c
/* Salt-okunur UART Status Register (ör. STM32) */
#define UART1_SR (*(const volatile uint32_t *)0x40011000U)
#define UART_SR_RXNE (1U << 5)

void wait_for_rx_ready(void) {
    /* volatile olmasaydı -O2 derleyici bu okumayı döngü dışına taşır
       ve sonsuz döngüye (infinite loop) girerdi. */
    while ((UART1_SR & UART_SR_RXNE) == 0U) {
        /* bekle */
    }
}
```

**Kritik Tuzak — `volatile` ≠ `atomic`:**
- `volatile` yalnızca derleyici yeniden sıralamasını/silmesini engeller; **işlemci seviyesinde atomiklik** (ör. 32-bit MCU'da 64-bit sayaç okuma veya `x++` gibi Read-Modify-Write işlemleri) ve **CPU memory barrier** garantisi vermez.
- Çok çekirdekli (SMP) veya ISR–Task paylaşımında veri bütünlüğü için C11 `<stdatomic.h>` / C++ `<atomic>`, kritik bölge (interrupt disable) veya donanım senkronizasyon primitifleri gerekir.

> **Mülakat İpucu:** `const volatile` örneğini verdikten sonra *"Bir de pointer'ın kendisi mi `volatile` yoksa gösterdiği adres mi?"* ayrımına (`const volatile uint32_t * const reg`) değinmek derleyici okuryazarlığını anında kanıtlar.

</details>

---

### Soru 2: Struct Padding, Memory Alignment nedir? Haberleşme protokollerinde `__attribute__((packed))` kullanmak ne zaman tehlikelidir?
**Etiketler:** `C/C++` · `Bellek Mimarisi` · `ARM Cortex-M`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Modern işlemciler belleğe kendi doğal hizalama sınırlarında (ör. `uint32_t` için 4 byte katı, `uint64_t` için 8 byte katı) erişir. Derleyici bunu sağlamak için `struct` üyeleri arasına ve sonuna boş byte'lar (**padding**) ekler.

```c
/* Kötü sıralama: 1 + (3 pad) + 4 + 1 + (3 pad) = 12 byte */
typedef struct {
    uint8_t  id;
    uint32_t timestamp;
    uint8_t  flags;
} TelemetryBad_t;

/* Doğru sıralama (büyükten küçüğe): 4 + 1 + 1 + (2 pad) = 8 byte */
typedef struct {
    uint32_t timestamp;
    uint8_t  id;
    uint8_t  flags;
} TelemetryGood_t;
```

**`__attribute__((packed))` Neden Tehlikelidir?**
1. **Unaligned Access HardFault:** ARM Cortex-M0/M0+ gibi mimarilerde hizasız 32-bit erişim doğrudan **HardFault** fırlatır. Cortex-M4/M7'de donanım desteklese bile tek komut yerine çoklu bus döngüsü çalışır (performans düşer) ve `LDM`/`STM`/`LDRD` gibi çoklu yükleme komutları yine HardFault üretebilir.
2. **Pointer Hizalama Kaybı:** Packed bir struct içindeki `uint32_t` alanın adresini (`&pkt->timestamp`) normal bir `uint32_t *` parametresine geçirirsen derleyici o pointer'ı hizalı varsayar → **Undefined Behavior** ve saha çökmesi.
3. **Endianness Çözmez:** `packed` sadece padding'i kaldırır; Big-Endian / Little-Endian ağ bayt sırasını çözmez.

**Doğru Mühendislik Yaklaşımı:**
Ağ/UART/CAN paketlerini doğrudan `struct *` cast ederek okumak yerine, byte dizisinden açık serileştirme/deserileştirme (bit-shift veya `memcpy`) yap:

```c
static inline uint32_t read_u32_le(const uint8_t *buf) {
    return ((uint32_t)buf[0])       |
           ((uint32_t)buf[1] << 8)  |
           ((uint32_t)buf[2] << 16) |
           ((uint32_t)buf[3] << 24);
}
```

> **Mülakat İpucu:** `static_assert(sizeof(TelemetryGood_t) == 8, "Unexpected padding");` kullanmak, derleme zamanında ABI/protokol sürprizlerini yakalamanın en temiz yoludur.

</details>

---

### Soru 3: DMA vs Polling/Interrupt farkı nedir? D-Cache bulunan işlemcilerde (Cortex-M7, Cortex-A) DMA ile oluşan Cache Coherency problemini nasıl çözersin?
**Etiketler:** `DMA` · `Cache Coherency` · `ARM Cortex-M7` · `MPU`

<details>
<summary><strong>Cevabı Gör</strong></summary>

- **Polling:** CPU çevre birimini sürekli yoklar; basit ama CPU zamanını yakar.
- **Interrupt:** Veri hazır olduğunda CPU uyandırılır; orta hızlar için iyidir ama Mbps seviyesindeki UART/SPI/ADC/Ethernet akışlarında kesme fırtınası (interrupt storm) yaratır.
- **DMA (Direct Memory Access):** CPU'yu aradan çıkarıp veriyi doğrudan çevre birimi ↔ SRAM arasında taşır; CPU yalnızca transfer yarısında (HT) veya sonunda (TC) kesme alır.

**Cache Coherency (Önbellek Tutarlılığı) Problemi:**
Cortex-M7 veya Cortex-A gibi **Data Cache (D-Cache)** içeren işlemcilerde CPU veriyi önce D-Cache'e yazar/okur; **DMA ise doğrudan ana SRAM'e erişir** ve CPU'nun D-Cache'inden habersizdir:
- **TX Hatası (Stale SRAM):** CPU yeni veriyi buffer'a yazar ama veri hâlâ D-Cache'te (Write-Back) bekliyordur. DMA SRAM'deki *eski* veriyi gönderir.
- **RX Hatası (Stale Cache):** DMA yeni sensör verisini SRAM'e yazar ama CPU D-Cache'teki *eski* kopyayı okur.

**3 Profesyonel Çözüm:**
1. **Manuel Cache Bakımı (Cache Maintenance):**
   - **DMA TX başlatmadan önce:** `SCB_CleanDCache_by_Addr(tx_buf, len)` (D-Cache → SRAM'e boşalt).
   - **DMA RX tamamlandıktan sonra (okumadan önce):** `SCB_InvalidateDCache_by_Addr(rx_buf, len)` (D-Cache satırını geçersiz kıl, SRAM'den taze oku).
   - **Kritik Detay:** Buffer mutlaka cache-line boyutuna (Cortex-M7'de **32 byte**) hizalanmalı ve boyutu 32'nin katı olmalıdır; aksi halde komşu değişkenler yanlışlıkla silinir!
2. **MPU ile Non-Cacheable Bölge:** Linker script'te ayrı bir `.dma_buffers` section'ı açıp MPU (Memory Protection Unit) üzerinden bu bölgeyi **Non-Cacheable / Shareable** yapmak (yüksek frekanslı DMA için en temiz ve hatasız yöntem).
3. **DTCM RAM Kullanımı:** Cortex-M7'de DTCM (Data Tightly Coupled Memory) cache'siz ama tek çevrim hızlıdır (dikkat: her MCU'da DMA'nın DTCM'ye erişimi yoktur; ör. STM32H7'de MDMA erişir, standart DMA1/2 erişemez — datasheet kontrol edilir).

```c
/* Cortex-M7 için 32-byte cache line hizalı DMA buffer */
__attribute__((aligned(32))) static uint8_t dma_rx_buf[256];

void on_dma_rx_complete(void) {
    SCB_InvalidateDCache_by_Addr((uint32_t *)dma_rx_buf, sizeof(dma_rx_buf));
    process_frame(dma_rx_buf, sizeof(dma_rx_buf));
}
```

> **Mülakat İpucu:** *"Debugger adım adım (step) giderken çalışıyordu, serbest koşunca (free-run) veri bozuluyordu"* belirtisinin en yaygın sebebi D-Cache coherency veya eksik `volatile` kullanımıdır.

</details>

---

### Soru 4: ISR (Interrupt Service Routine) tasarımında altın kurallar nelerdir? Neden ISR içinde `malloc`, `printf` veya blocking mutex kullanılmaz?
**Etiketler:** `RTOS` · `ISR` · `Real-Time`

<details>
<summary><strong>Cevabı Gör</strong></summary>

ISR, normal görev akışını donanımsal olarak kesip yüksek öncelikle çalışan acil durum rutinidir.

**Neden Yasaktırlar?**
1. **Blocking çağrılar (`xSemaphoreTake` bekleme süreli, `vTaskDelay`):** ISR bir RTOS görevi (task) değildir; kendi TCB'si (Task Control Block) yoktur ve **uyuyamaz (block olamaz)**. Beklemeye çalışırsa sistem anında kilitlenir (deadlock) veya kernel assert patlatır.
2. **`malloc` / `free`:** Çoğu standart C kütüphanesinde **reentrant değildir** (içeride global heap kilidi vardır). Ana görev `malloc` içindeyken ISR gelip tekrar `malloc` çağırırsa heap bozulur veya deadlock oluşur; ayrıca çalışma süresi deterministik değildir.
3. **`printf` / ağır I/O:** Çok yavaş, yüksek stack tüketimli ve genellikle reentrant değildir; diğer tüm düşük/eşit öncelikli kesmeleri (ör. motor kontrol PWM kesmesini) geciktirir (jitter ve deadline miss).

**Altın Kural — Deferred Interrupt Handling (Top Half / Bottom Half):**
ISR içinde sadece **minimum zorunlu işi** yap (register oku, bayrağı temizle, veriyi ring buffer'a/kuyruğa at) ve ağır işlemeyi RTOS görevine devret:

```c
void USART1_IRQHandler(void) {
    BaseType_t xHigherPriorityTaskWoken = pdFALSE;
    uint8_t byte = (uint8_t)(USART1->RDR & 0xFFU);

    /* Non-blocking ISR güvenli API */
    xQueueSendFromISR(rx_queue, &byte, &xHigherPriorityTaskWoken);

    /* Eğer uyanan görev mevcut görevden yüksek öncelikliyse hemen bağlam değiştir */
    portYIELD_FROM_ISR(xHigherPriorityTaskWoken);
}
```

> **Mülakat İpucu:** FreeRTOS'ta yalnızca `...FromISR()` ile biten API'lerin çağrılabileceğini ve NVIC kesme önceliğinin `configMAX_SYSCALL_INTERRUPT_PRIORITY` sınırından sayısal olarak büyük/eşit (mantıksal olarak daha düşük veya eşit öncelikli) olması gerektiğini söylemek RTOS derinliğini gösterir.

</details>

---

### Soru 5: Priority Inversion (Öncelik Tersine Dönmesi) nedir? Nasıl çözülür ve Binary Semaphore ile Mutex arasındaki kritik fark nedir?
**Etiketler:** `RTOS` · `Concurrency` · `Mars Pathfinder`

<details>
<summary><strong>Cevabı Gör</strong></summary>

**Senaryo:** 3 görevimiz olsun: **High (H)**, **Medium (M)** ve **Low (L)**.
1. **L**, paylaşılan bir kaynağı (ör. SPI bus) kilitler.
2. **H** uyanır, aynı kaynağa erişmek ister ve **L** bırakana kadar bloklanır.
3. Tam bu sırada **M** uyanır. **M**'nin kaynağa ihtiyacı yoktur ama önceliği **L**'den yüksek olduğu için **L**'yi keser (preempt) ve CPU'yu ele geçirir.
4. Sonuç: **H**, aslında kendisinden düşük öncelikli olan **M**'nin bitmesini beklemek zorunda kalır — yani öncelikler tersine döner. (1997 Mars Pathfinder uzay aracının sürekli watchdog reset yemesinin sebebi buydu.)

**Çözümler:**
1. **Priority Inheritance (Öncelik Mirası):** **H**, **L**'nin tuttuğu Mutex'i beklediğinde RTOS çekirdeği **L**'nin önceliğini geçici olarak **H**'nin seviyesine yükseltir. Böylece **M**, **L**'yi kesemez; **L** işini hızla bitirip Mutex'i bırakır, eski önceliğine döner ve **H** çalışır.
2. **Priority Ceiling Protocol (Öncelik Tavanı):** Kaynağa erişebilecek en yüksek öncelikli görevin önceliği "tavan" olarak tanımlanır; kaynağı alan herhangi bir görev anında tavan önceliğe çıkar (deadlock'u da yapısal olarak engeller).

**Mutex vs Binary Semaphore Farkı:**
- **Mutex**'in **sahipliği (ownership)** vardır: kilidi kim aldıysa sadece o bırakabilir. Bu sahiplik bilgisi sayesinde RTOS **Priority Inheritance** uygulayabilir.
- **Binary Semaphore** bir sinyal mekanizmasıdır (ör. ISR'den görevi uyandırmak için); sahipliği yoktur, dolayısıyla **Priority Inheritance desteklemez**. Paylaşılan kaynak korumasında Binary Semaphore kullanmak Priority Inversion'a davetiye çıkarır.

> **Mülakat İpucu:** *"En iyi senkronizasyon, hiç kilit paylaşmamaktır"* diyerek tek bir "SPI Gatekeeper Task" + Message Queue mimarisini alternatif olarak önermek kıdemli mimari refleksidir.

</details>

---

### Soru 6: Tek Üretici – Tek Tüketici (SPSC) Lock-Free Ring Buffer nasıl yazılır? `memory_order_acquire` ve `memory_order_release` neden şarttır?
**Etiketler:** `C++` · `Lock-Free` · `Memory Model` · `Embedded`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Gömülü sistemlerde (ISR → Task veya Core 0 → Core 1) veri aktarırken kilit (mutex) kullanmadan yüksek hızlı ve deterministik aktarım için **SPSC Ring Buffer** kullanılır.

- Üretici (**Producer**) yalnızca `head` indeksini günceller, `tail`'i okur.
- Tüketici (**Consumer**) yalnızca `tail` indeksini günceller, `head`'i okur.
- Kapasite 2'nin kuvveti seçilirse pahalı `%` (modulo) yerine tek çevrimlik `& (N - 1)` maskelemesi yapılır.

```cpp
#include <atomic>
#include <cstddef>

template <typename T, std::size_t N>
class SpscRingBuffer {
    static_assert((N & (N - 1)) == 0, "N must be a power of 2");
public:
    bool push(const T& item) {
        const std::size_t h = head_.load(std::memory_order_relaxed);
        const std::size_t next = (h + 1) & (N - 1);
        if (next == tail_.load(std::memory_order_acquire)) {
            return false; // Dolu
        }
        buf_[h] = item;
        /* buf_[h] yazması, head_ güncellemesinden ÖNCE görünür olmalı */
        head_.store(next, std::memory_order_release);
        return true;
    }

    bool pop(T& out) {
        const std::size_t t = tail_.load(std::memory_order_relaxed);
        if (t == head_.load(std::memory_order_acquire)) {
            return false; // Boş
        }
        out = buf_[t];
        /* buf_[t] okuması, tail_ güncellemesinden ÖNCE tamamlanmalı */
        tail_.store((t + 1) & (N - 1), std::memory_order_release);
        return true;
    }

private:
    alignas(64) std::atomic<std::size_t> head_{0}; // False sharing önleme
    alignas(64) std::atomic<std::size_t> tail_{0};
    T buf_[N]{};
};
```

**Neden `acquire` / `release`?**
- ARM (weakly-ordered) işlemcilerde `relaxed` kullanılsaydı, CPU veya derleyici `head_.store()` işlemini `buf_[h] = item` yazmasının **önüne** alabilirdi; tüketici güncellenmiş `head`'i görüp henüz yazılmamış bozuk veriyi okurdu.
- `release`–`acquire` çifti, x86'da neredeyse bedava, ARM'da gerekli minimum bariyerle (`dmb ish` / `stlr`-`ldar`) doğru görünürlük sırasını garanti eder.

> **Mülakat İpucu:** `alignas(64)` ile `head_` ve `tail_` değişkenlerini ayrı cache line'lara koymak çok çekirdekli ARM/x86 sistemlerde **False Sharing** (cache ping-pong) performans kaybını ortadan kaldırır.

</details>

---

### Soru 7: Gömülü C++'ta `std::unique_ptr` / RAII ile deterministik statik bellek tahsisi (Static Allocation) nasıl bir arada kullanılır?
**Etiketler:** `Modern C++` · `RAII` · `Determinizm`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Savunma ve aviyonik yazılımlarında çalışma zamanında `new`/`malloc` kullanımı (heap) şu iki nedenle istenmez:
1. **Heap Fragmentation (Bellek Parçalanması):** 72 saat kesintisiz çalışan bir İHA görev bilgisayarında toplam boş RAM yeterli olsa bile bitişik blok kalmadığı için `new` başarısız olabilir.
2. **Non-Determinism:** `malloc`'un çalışma süresi bellek haritasının o anki durumuna göre değişir; gerçek zamanlı (hard real-time) zamanlama bütçesini bozar.

**Yanılgı:** *"Heap yoksa RAII ve modern C++ da yoktur."*
**Gerçek:** RAII (Resource Acquisition Is Initialization) heap demek değildir; **kaynak ömrünü kapsam (scope) ömrüne bağlamak** demektir.

- **Donanım/Kilit RAII:** Mutex kilitleme, kesme kapatma, SPI Chip-Select (CS) pinini çekip bırakma.
- **Statik Bellek + `std::unique_ptr`:** Sabit boyutlu bir **Static Memory Pool** üzerinden nesne ayırıp özel bir `Deleter` ile `std::unique_ptr<Packet, PoolDeleter>` döndürebilirsin — sıfır heap, sıfır sızıntı, tam determinizm.
- **STL Alternatifleri:** `std::array`, `std::span` ve gömülü dünyasında **ETL (Embedded Template Library)** (`etl::vector`, `etl::string`, `etl::pool`).

```cpp
/* Sıfır heap maliyetiyle SPI Chip-Select RAII Guard */
class SpiCsGuard {
public:
    explicit SpiCsGuard(GpioPin& cs) : cs_(cs) { cs_.set_low(); }
    ~SpiCsGuard() { cs_.set_high(); }

    SpiCsGuard(const SpiCsGuard&) = delete;
    SpiCsGuard& operator=(const SpiCsGuard&) = delete;
private:
    GpioPin& cs_;
};
```

> **Mülakat İpucu:** *"Exceptions (`-fno-exceptions`) ve RTTI (`-fno-rtti`) kapalıyken hata yönetimini nasıl yaparsın?"* sorusuna `std::expected` (C++23) veya `tl::expected` / enum error code dönüşü cevabını hazır tut.

</details>

---

### Soru 8: MISRA-C / DO-178C neden vardır? Savunma projelerinde pratikte hangi C/C++ tuzaklarını engeller?
**Etiketler:** `MISRA-C` · `DO-178C` · `Safety-Critical`

<details>
<summary><strong>Cevabı Gör</strong></summary>

C ve C++ dilleri hız için güvenliği yazılımcıya bırakır; yüzlerce **Undefined Behavior (UB)** ve **Implementation-Defined Behavior** barındırır. MISRA-C (ve C++ için MISRA-C++:2023 / AUTOSAR C++14), dilin güvenli bir alt kümesini (**safe subset**) tanımlayarak belirsizlikleri ortadan kaldırır.

**Pratikte Engellediği Kritik Tuzaklar:**
- **Dinamik bellek yasağı (Rule 21.3):** `malloc`/`free` yasaktır; bellek bütçesi derleme zamanında kanıtlanır.
- **Özyineleme (Recursion) yasağı (Rule 17.2):** Call graph statik olarak çıkarılabilmeli ve en kötü durum yığın derinliği (**WCET / Worst-Case Stack Usage**) hesaplanabilmelidir.
- **Örtük tip dönüşümleri (Implicit Conversions):** `int16_t` ile `uint32_t` karşılaştırılırken oluşan işaret (sign) bug'larını engeller.
- **Sabit genişlikli tipler:** `int`/`long` yerine `<stdint.h>` (`uint32_t`, `int16_t`) zorunludur.
- **Tüm dalların kapanması:** `switch` bloklarında `default:` zorunludur; `if/else if` zincirleri son `else` ile kapatılır.
- **Ölü kod (Dead Code) yasağı:** DO-178C DAL-A seviyesinde her koşulun bağımsız etkisi **MC/DC (Modified Condition/Decision Coverage)** ile %100 test edilir; ulaşılamayan kod sertifikasyondan geçmez.

> **Mülakat İpucu:** MISRA kurallarını ezberlemek yerine *"Bürokrasi değil; statik analiz araçlarıyla (Coverity, PC-lint, Clang-Tidy) kod incelemesini deterministik hale getiren mühendislik sigortasıdır; zorunlu sapmalar (deviations) gerekçeli olarak belgelenir"* yaklaşımı kıdemli bir bakış açısı sunar.

</details>

---

## 2. Edge-AI, Görüntü İşleme & ROS2 / Otonomi

### Soru 9: FP32 → FP16 → INT8 TensorRT Quantization nasıl çalışır? INT8 Calibration neden kritiktir ve doğruluk düşüşü nasıl önlenir?
**Etiketler:** `TensorRT` · `Quantization` · `NVIDIA Jetson`

<details>
<summary><strong>Cevabı Gör</strong></summary>

**Quantization (Nicemleme)**, ağırlıkları ve aktivasyonları 32-bit kayan noktadan (`FP32`) daha düşük bit genişliklerine (`FP16` veya `INT8`) indirgeyerek bellek bant genişliğini 2×–4× azaltır ve NVIDIA Tensor Core'larda yüksek TOPS verimi sağlar.

- **FP32 → FP16:** Genellikle kalibrasyon gerektirmez, doğruluk kaybı ihmal edilebilir düzeydedir (%0.1 altı) ve ilk denenmesi gereken güvenli adımdır.
- **FP32 → INT8 (Affine Quantization):** Sürekli aralıktaki gerçek değerler $r$, bir ölçek ($S$) ve sıfır noktası ($Z$) ile `[-128, 127]` tamsayılarına eşlenir:

$$q = \text{clip}\!\left(\text{round}\!\left(\frac{r}{S}\right) + Z,\ -128,\ 127\right)$$

**Calibration (Kalibrasyon) Neden Kritiktir?**
Ağırlıkların min/max aralığı eğitim sonrası sabittir; ancak **aktivasyonların (ara katman çıktılarının)** aralığı gelen görüntüye bağlıdır. Post-Training Quantization (PTQ) sırasında TensorRT, temsil edici bir kalibrasyon veri setini (genellikle 200–1000 örnek) ağdan geçirir ve her katman için optimum dinamik aralığı (ör. **Entropy Calibration — KL Divergence** ile aykırı değerleri kırparak) belirler.

**Doğruluk (mAP) Çöküşü Nasıl Önlenir?**
1. **Saha Temsili Kalibrasyon Seti:** Sadece gündüz/temiz görüntülerle kalibre edip gece/termal veya sisli sahada çalıştırırsan aktivasyonlar taşar (clipping). Kalibrasyon seti saha dağılımını birebir yansıtmalıdır.
2. **Mixed Precision (Hassas Katmanları FP16 Tutmak):** Özellikle nesne tespitinde (YOLO vb.) ilk konvolüsyon katmanı ve son **bounding-box regresyon / detection head** katmanları INT8 gürültüsüne çok duyarlıdır. Bu katmanları FP16'da bırakmak mAP'i korurken hızın %90'ını muhafaza eder.
3. **QAT (Quantization-Aware Training):** PTQ ile mAP kaybı kabul edilemezse (ör. 10×10 piksellik uzak İHA tespiti), eğitim sırasında sahte nicemleme (FakeQuant) düğümleri eklenerek ağ INT8 gürültüsüne bağışıklık kazanacak şekilde ince ayar yapılır.

> **Mülakat İpucu:** TensorRT engine (`.engine`/`.plan`) dosyasının **GPU mimarisine, TensorRT ve CUDA sürümüne özel** olduğunu; PC'deki RTX 4090'da derlenen engine'in Jetson Orin'de çalışmayacağını mutlaka belirt.

</details>

---

### Soru 10: ROS2 DDS QoS Profilleri (`Best Effort` vs `Reliable`, `Volatile` vs `Transient Local`) nasıl seçilir? Sessiz bağlantı kopması nasıl oluşur?
**Etiketler:** `ROS2` · `DDS` · `QoS`

<details>
<summary><strong>Cevabı Gör</strong></summary>

ROS2, alt katmanda **DDS (Data Distribution Service)** kullanır ve her topic için iletişim karakteristiğini **QoS (Quality of Service)** profilleriyle belirler:

| Senaryo | Reliability | Durability | History | Gerekçe |
| :--- | :--- | :--- | :--- | :--- |
| **Kamera / LiDAR / IMU (30–200 Hz)** | `Best Effort` | `Volatile` | `KeepLast(1–5)` | Eski karenin tekrar gönderilmesi (retransmit) gecikmeyi şişirir; bir kare düşse bile yenisi 10 ms sonra gelecektir. |
| **Komut & Görev Durumu (`/cmd_vel`, `/mission_cmd`)** | `Reliable` | `Volatile` | `KeepLast(10)` | Paket kaybı kabul edilemez; ancak geçmiş komutun geç bağlanan düğüme gitmesi tehlikelidir. |
| **Statik Harita (`/map`), `/tf_static`, Parametreler** | `Reliable` | `Transient Local` | `KeepLast(1)` | Düğüm sonradan ayağa kalksa bile son yayınlanan haritayı/dönüşümü hemen almalıdır (late-joining subscriber). |

**Klasik Mülakat & Saha Tuzağı (RxO — Request vs Offered Uyumsuzluğu):**
Publisher `Best Effort`, Subscriber `Reliable` isterse **ROS2 hata fırlatmaz ama tek bir mesaj bile akmaz!** (Tersi — Publisher `Reliable`, Subscriber `Best Effort` — uyumludur ve çalışır.)

```cpp
auto sensor_qos = rclcpp::SensorDataQoS(); // Best Effort + Volatile + KeepLast(5)
auto map_qos = rclcpp::QoS(rclcpp::KeepLast(1)).reliable().transient_local();
```

> **Mülakat İpucu:** Sahada `ros2 topic info /topic_name --verbose` komutuyla publisher ve subscriber QoS'larını karşılaştırıp uyumsuzluğu saniyeler içinde teşhis ettiğini anlat.

</details>

---

### Soru 11: TF2 Zaman Senkronizasyonu nasıl çalışır? `ExtrapolationException` ve hareketli platformda zaman kayması hatası nasıl çözülür?
**Etiketler:** `ROS2` · `TF2` · `Otonomi`

<details>
<summary><strong>Cevabı Gör</strong></summary>

TF2, robot üzerindeki tüm koordinat çerçeveleri (`map` → `odom` → `base_link` → `camera_optical_frame`) arasındaki dönüşümleri **zaman damgalı bir tamponda** (varsayılan 10 saniye) tutar ve istenen $t$ anı için doğrusal/SLERP interpolasyon yapar.

**Neden `ExtrapolationException` (Future/Past) Alınır?**
- Sensör mesajının zaman damgası $t_{\text{img}}$, TF ağacına henüz ulaşmamış bir gelecek anını istiyordur (ör. odometri düğümü 15 ms gecikmeli yayınlıyordur).
- Çoklu bilgisayarda (ör. Jetson + Pixhawk/NUC) sistem saatleri senkron değildir (clock skew).

**Çözüm Yöntemleri:**
1. **`tf2_ros::MessageFilter` Kullanımı:** Callback içinde körü körüne `lookupTransform(t)` çağırmak yerine mesajı TF hazır olana kadar bekleten `MessageFilter` kullan.
2. **Saat Senkronizasyonu:** Platform içi tüm düğümlerde **PTP (`linuxptp`)** veya **Chrony** ile mikrosaniye–milisaniye seviyesinde saat eşitlemesi yap.
3. **`rclcpp::Time(0)` Tuzağından Kaçın:** `Time(0)` *"elindeki en son TF'yi ver"* der ve hatayı susturur; ancak **20 m/s hızla uçan bir İHA'da 50 ms'lik zaman kayması hedef konumunda 1 metre sapma** (dönüş anında çok daha fazla açısal hata) yaratır! `Time(0)` sadece statik veya çok yavaş sistemlerde kabul edilebilir.

> **Mülakat İpucu:** `ros2 run tf2_tools view_frames` ile TF ağacının frekansını ve ortalama gecikmesini (buffer delay) kontrol ettiğini vurgulamak gerçek ROS2 deneyimini gösterir.

</details>

---

### Soru 12: Kalman Filtresi / EKF sensör füzyonu sezgisi nedir? $Q$ ve $R$ matrislerini nasıl ayarlarsın?
**Etiketler:** `Sensör Füzyonu` · `EKF` · `Navigasyon`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Kalman Filtresi, gürültülü bir hareket modeli ile gürültülü sensör ölçümlerini **belirsizliklerine (kovaryanslarına) ters orantılı ağırlıklandırarak** optimal şekilde birleştiren özyinelemeli (recursive) bir kestiricidir.

**İki Adımlı Döngü:**
1. **Predict (Tahmin — Yüksek Frekans, ör. 200 Hz IMU):** Durumu ($\hat{x}$) ve kovaryansı ($P$) hareket modeliyle ileri sarar. Her tahminde belirsizlik $P$ **büyür** (IMU sürüklenir / drift eder).
2. **Update (Güncelleme — Düşük Frekans, ör. 10 Hz GNSS / DVL / VIO):** Yeni ölçüm geldiğinde **Kalman Kazancı ($K$)** hesaplanır; durum düzeltilir ve belirsizlik $P$ **küçülür**.

**$Q$ ve $R$ Matrislerinin Sezgisi:**
- **$Q$ (Process Noise Covariance):** *"Hareket modelime/IMU'ma ne kadar az güveniyorum?"*
  - $Q$ büyürse → Filtre ölçümlere daha hızlı tepki verir, lag azalır ama ölçüm gürültüsünü daha çok geçirir.
  - $Q$ çok küçükse → Filtre modeline körü körüne güvenir, ani manevralarda geride kalır (lag/divergence).
- **$R$ (Measurement Noise Covariance):** *"Dış sensör ölçümüne ne kadar az güveniyorum?"*
  - $R$ büyürse → Kalman kazancı $K$ küçülür; filtre dış sensörü yumuşatarak alır (gürültüyü bastırır ama düzeltme yavaşlar).
  - Pratikte $R$ sensör datasheet'inden (veya durağan test varyansından) başlatılır; $Q$ saha loglarıyla ayarlanır.

**EKF vs UKF / Factor Graph:**
Gerçek İHA/İDA kinematiği doğrusal değildir ($\sin\theta, \cos\psi$). **EKF**, çalışma noktası etrafında birinci dereceden **Jacobian matrisiyle** doğrusallaştırma yapar. Çok agresif manevralarda veya başlangıç yönelim hatası büyükse **UKF (Unscented KF)** veya gecikmeli/döngü kapamalı (loop closure) görsel navigasyonda **Factor Graph (GTSAM)** tercih edilir.

> **Mülakat İpucu:** **Innovation Gate (Mahalanobis Uzaklığı)** kontrolünden bahset: Gelen GNSS ölçümü mevcut belirsizlik elipsoidinin (ör. $3\sigma$) çok dışındaysa ölçümü reddet (outlier / spoofing rejection).

</details>

---

### Soru 13: NVIDIA Jetson üzerinde görüntü işleme + yapay zeka hattındaki uçtan uca gecikme (end-to-end latency) darboğazını nasıl ayıklarsın?
**Etiketler:** `NVIDIA Jetson` · `DeepStream` · `GStreamer` · `Profiling`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Jetson projelerinde model tek başına 8 ms çalışırken toplam sistemin 120 ms gecikmeyle (8 FPS) çalışmasının sebebi neredeyse her zaman **GPU içi inference değil, etrafındaki CPU–GPU bellek kopyaları ve yazılım decode/renk dönüşümüdür.**

**Klasik Darboğazlar ve Çözümleri:**
1. **CPU–GPU Bellek Kopyası (OpenCV Tuzağı):** `cv::VideoCapture` → CPU RAM'de H.264 decode → `cvtColor(BGR→RGB)` → `resize` → GPU'ya kopya.
   - **Çözüm:** Tüm hattı **NVMM (NVIDIA Memory Management)** sıfır-kopya (Zero-Copy) belleğinde tut: **GStreamer + DeepStream** (`nvarguscamerasrc` / `nvv4l2decoder` → `nvstreammux` → `nvinfer` → `nvtracker` → `nvv4l2h265enc`). Renk dönüşümü ve yeniden boyutlandırmayı CPU yerine donanımsal **VIC (Video Image Compositor)** hızlandırıcısına (`nvvideoconvert`) yaptır.
2. **Güç Modu ve Saat Hızları:** Varsayılan güç profili düşük frekansta olabilir → `nvpmodel -m 0` ve `sudo jetson_clocks` ile saatleri sabitle; termal throttling'i `tegrastats` ile izle.
3. **Ölçmeden Tahmin Etme (Profiling):**
   - `tegrastats` ile `GR3D_FREQ` (GPU kullanımı), `EMC_FREQ` (bellek bant genişliği) ve `VIC`/`NVDEC` yüküne bak. GPU %30 ama CPU çekirdeği %100 ise darboğaz ön/son işlemededir (ör. Python'da CPU NMS).
   - **Nsight Systems (`nsys profile`)** ile zaman çizelgesinde CUDA kernel'leri arasındaki boşlukları (gap) ve `cudaMemcpy` bloklarını gör.

```bash
# Zero-Copy NVMM GStreamer + DeepStream hattı (örnek akış)
gst-launch-1.0 nvarguscamerasrc ! 'video/x-raw(memory:NVMM),width=1920,height=1080,framerate=60/1' \
  ! nvvideoconvert ! m.sink_0 \
  nvstreammux name=m batch-size=1 width=640 height=640 live-source=1 \
  ! nvinfer config-file-path=yolo_trt_int8.txt \
  ! nvtracker ll-lib-file=/opt/nvidia/deepstream/deepstream/lib/libnvds_nvmultiobjecttracker.so \
  ! fakesink sync=false
```

> **Mülakat İpucu:** `sync=false` ve `live-source=1` ayarlarının canlı kamera hattında kuyruk birikmesini (queue buildup) nasıl engellediğini ve gerçek gecikmeyi ölçmek için ekrandaki kronometreyi kamerayla çekip farkı (glass-to-glass latency) ölçtüğünü söyle.

</details>

---

### Soru 14: ROS2'de yüksek bant genişlikli verilerde (4K görüntü, LiDAR PointCloud2) Zero-Copy iletişimi nasıl sağlarsın?
**Etiketler:** `ROS2` · `Zero-Copy` · `Performance`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Standart ROS2 iletişiminde iki ayrı process arasındaki bir 10 MB'lık nokta bulutu:
`Serileştirme (CDR) → Kernel Socket Kopyası → DDS İletimi → Kernel'den Okuma → Deserileştirme` aşamalarından geçer. Bu, gömülü bir Jetson'da tek başına 2 CPU çekirdeğini kilitleyebilir.

**İki Temel Zero-Copy Yaklaşımı:**
1. **Intra-Process Communication (Composable Nodes):**
   - Düğümleri ayrı executable'lar yerine `rclcpp_components` ile **aynı process** içinde (`ComponentContainer`) çalıştır.
   - `use_intra_process_comms(true)` açıldığında ve mesaj `std::unique_ptr<MsgT>` olarak yayınlandığında ROS2 mesajı kopyalamaz, yalnızca **bellek işaretçisini (pointer ownership)** tüketiciye devreder.
2. **Inter-Process Shared Memory (Loaned Messages / Iceoryx):**
   - Düğümler ayrı process'lerde kalmak zorundaysa (ör. hata izolasyonu için) CycloneDDS + **Eclipse Iceoryx** veya FastDDS Shared Memory + ROS2 **Loaned Messages** (`pub->borrow_loaned_message()`) kullanılır.
   - **Kısıt:** Sabit boyutlu (POD / bounded) mesaj tipleri gerekir; dinamik `std::vector` içeren standart `sensor_msgs/Image` doğrudan Iceoryx zero-copy'ye uymaz, sabit boyutlu özel mesaj veya NVIDIA **NITROS** (Isaac ROS — GPU bellek pointer aktarımı) kullanılır.

> **Mülakat İpucu:** *"Tek process'te composable node hızlıdır ama bir düğüm segfault yerse tüm konteyner çöker"* diyerek performans ile hata izolasyonu (fault isolation) arasındaki ödünleşimi (trade-off) mutlaka vurgula.

</details>

---

## 3. RF, DSP, Elektronik Harp & FPGA

### Soru 15: Nyquist–Shannon Örnekleme Teoremi, Aliasing ve Bandpass (Undersampling) nedir?
**Etiketler:** `DSP` · `RF` · `ADC`

<details>
<summary><strong>Cevabı Gör</strong></summary>

- **Nyquist Teoremi:** Temel bant (baseband) bir sinyalin bilgi kaybı olmadan geri kazanılabilmesi için örnekleme frekansı $f_s$, sinyalin en yüksek frekans bileşeninin iki katından büyük olmalıdır: $f_s > 2 f_{\max}$.
- **Aliasing (Örtüşme):** $f_s/2$ (Nyquist frekansı) üzerindeki frekans bileşenleri spektrumda katlanarak düşük frekansmış gibi görünür. **Örnekleme yapıldıktan sonra aliasing dijital filtreyle geri alınamaz!** Bu yüzden ADC'nin hemen önüne mutlaka analog bir **Anti-Aliasing Low-Pass Filter (AAF)** konur.
- **Pratikte Neden $2.2\times - 2.5\times$?** İdeal tuğla-duvar (brick-wall) analog filtre fiziksel olarak üretilemez; filtrenin geçiş bandı (transition band) için pay bırakmak amacıyla $f_s$, teorik sınırın üzerine çıkarılır.

**Bandpass Sampling (Undersampling):**
Teoremin genel hali $f_s > 2 B$ şeklindedir ($B$: sinyalin **bant genişliği**). Örneğin $f_c = 70\text{ MHz}$ ara frekansta (IF) yalnızca $B = 5\text{ MHz}$ bant genişliğine sahip bir radar/haberleşme sinyalini 140+ MSPS ile örneklemek zorunda değiliz; analog bir **Bandpass Filter** ile tek bir Nyquist bölgesini izole edip (ör. $f_s = 20\text{ MSPS}$ ile) kasıtlı olarak alt-örnekleme (undersampling) yapıp sinyali dijital olarak aşağı taşıyabiliriz. (Not: ADC'nin analog giriş bant genişliği 70 MHz'i desteklemeli ve clock jitter'ı çok düşük olmalıdır.)

> **Mülakat İpucu:** Undersampling'de **ADC aperture jitter** etkisinin taşıyıcı frekansla orantılı olarak SNR'ı düşürdüğünü ($SNR_{\text{jitter}} = -20\log_{10}(2\pi f_{\text{in}} t_j)$) belirtmek RF/DSP kıdemini anında gösterir.

</details>

---

### Soru 16: RF ve SDR sistemlerinde neden reel örnekleme yerine IQ (In-phase / Quadrature) örnekleme kullanılır?
**Etiketler:** `RF` · `SDR` · `Elektronik Harp`

<details>
<summary><strong>Cevabı Gör</strong></summary>

IQ örnekleme, sinyali birbirine $90^\circ$ faz farklı iki lokal osilatörle ($\cos(\omega_c t)$ ve $-\sin(\omega_c t)$) karıştırıp kompleks temel banda ($x(t) = I(t) + j Q(t)$) indirgeme yöntemidir.

**Neden Vazgeçilmezdir?**
1. **Pozitif ve Negatif Frekans Ayrımı:** Reel bir sinyalin spektrumu simetriktir ($f_c + \Delta f$ ile $f_c - \Delta f$ birbirinden ayrılamaz — ayna/image frekansı üst üste biner). Kompleks IQ sinyalde $e^{+j\omega t}$ ve $e^{-j\omega t}$ tamamen ayrılır; yani taşıyıcının üstündeki ve altındaki farklı radar/haberleşme kanalları tek seferde ayırt edilir.
2. **Anlık Genlik ve Faz Erişimi:** Modülasyon analizi (QPSK, QAM, FSK, LFM radar chirp) için anlık zarf ve faz tek örnekten doğrudan hesaplanır:
   $$A[n] = \sqrt{I[n]^2 + Q[n]^2}, \qquad \phi[n] = \operatorname{atan2}(Q[n], I[n])$$
3. **Yarım Örnekleme Hızı:** $B$ bant genişlikli bir sinyal için reel örneklemede $f_s \ge 2B$ tek ADC gerekirken, IQ örneklemede $f_s \ge B$ hızında **iki adet** ADC yeterlidir (toplam örnek/sn aynı ama her ADC yarı hızda çalışır).

**Sahadaki Gerçek Sorunlar:**
- **IQ Imbalance:** I ve Q kollarındaki kazanç farkı veya $90^\circ$'den faz sapması, spektrumda **ayna (image) hayalet sinyal** oluşturur.
- **DC Offset:** Lokal osilatör sızıntısı (LO leakage) spektrumun tam merkezinde (0 Hz) sivri bir tepe yaratır; DC blocker filtresi veya düşük-IF (Low-IF) mimarisiyle bastırılır.

> **Mülakat İpucu:** Elektronik Harp (ESM/ELINT) alıcısında IQ imbalance düzeltilmezse, gerçek bir düşman vericisinin simetrik frekansında "sahte ikinci verici" (false emitter) tespit edileceğini örnek ver.

</details>

---

### Soru 17: FFT Windowing (Pencereleme) ve Spectral Leakage (Spektral Sızma) nedir? Hangi pencere ne zaman seçilir?
**Etiketler:** `DSP` · `FFT` · `Spektrum Analizi`

<details>
<summary><strong>Cevabı Gör</strong></summary>

FFT, girişteki $N$ örneklik bloğun zaman domeninde **sonsuza kadar periyodik olarak tekrarlandığını** varsayar. Eğer sinyalin frekansı tam bir FFT bin'ine oturmuyorsa (tam periyot değilse), bloğun başı ve sonu arasında ani bir sıçrama (discontinuity) oluşur. Matematiksel olarak zaman domeninde sonlu pencereyle (dikdörtgen) çarpmak, frekans domeninde **`sinc` fonksiyonuyla konvolüsyon** demektir; enerji tek bin'de toplanmak yerine komşu bin'lere yayılır — buna **Spectral Leakage** denir.

**Pencereleme Ödünleşimi (Trade-off):**
Zaman domenindeki bloğu uçlarda sıfıra yumuşakça inen bir pencereyle çarpmak yan lobları (sidelobes) bastırır, ancak ana lobu (main lobe) genişletir:
- **Frekans çözünürlüğü** (yakın iki tonu ayırma) ↔ **Dinamik aralık** (güçlü sinyalin yanındaki zayıf sinyali görme).

| Pencere | Yan Lob Bastırma | Kullanım Alanı |
| :--- | :---: | :--- |
| **Rectangular (Penceresiz)** | -13 dB | En dar ana lob; yalnızca tam senkron/periyodik veya darbe (transient) analizinde. |
| **Hann / Hamming** | -31 / -43 dB | Genel amaçlı spektrum ve radar/sonar DSP başlangıç seçimi. |
| **Blackman-Harris** | -92 dB | Elektronik Harp / yüksek dinamik aralık: güçlü karıştırıcı (jammer) yanındaki çok zayıf hedefi görmek. |
| **Flat-Top** | -93 dB | En doğru **genlik (kalibrasyon)** ölçümü (scalloping loss çok düşük), ancak frekans çözünürlüğü zayıftır. |

```python
import numpy as np

N = 1024
w = np.hanning(N)
# Coherent gain telafisi (genlik ölçeğini korumak için)
spectrum = np.fft.rfft(signal * w) / (np.sum(w) / 2.0)
```

> **Mülakat İpucu:** *"Zero-padding (sıfır ekleme) frekans çözünürlüğünü artırır mı?"* sorusunun cevabı **HAYIR**'dır! Zero-padding yalnızca frekans eksenini daha sık örnekler (interpolasyon yapar); gerçek çözünürlük yalnızca gözlem süresiyle ($1 / T_{\text{obs}}$) artar.

</details>

---

### Soru 18: FPGA'da Clock Domain Crossing (CDC) ve Metastability nedir? 2-FF Synchronizer ne zaman yeterlidir, ne zaman Async FIFO şarttır?
**Etiketler:** `FPGA` · `Verilog/VHDL` · `CDC` · `Timing`

<details>
<summary><strong>Cevabı Gör</strong></summary>

İki asenkron saat bölgesi arasında veri aktarılırken, hedef Flip-Flop'un **setup/hold penceresi** içinde veri değişirse çıkış ne `0` ne `1` olan kararsız bir ara voltajda kalabilir (**Metastability**). Bu kararsızlık alt devrelere yayılırsa sistem rastgele bozulur.

**1. 2-FF (veya 3-FF) Synchronizer — Sadece Tek Bitlik Kontrol Sinyalleri İçin:**
İlk FF metastabil olsa bile bir saat periyodu içinde kararlı hale oturması beklenir ve ikinci FF temiz değeri örnekler (MTBF üstel olarak artar).

```verilog
module cdc_sync_2ff (
    input  wire dst_clk,
    input  wire dst_rst_n,
    input  wire async_in,
    output wire sync_out
);
    (* ASYNC_REG = "TRUE" *) reg [1:0] sync_reg;

    always @(posedge dst_clk or negedge dst_rst_n) begin
        if (!dst_rst_n)
            sync_reg <= 2'b00;
        else
            sync_reg <= {sync_reg[0], async_in};
    end
    assign sync_out = sync_reg[1];
endmodule
```

- **Kural:** `async_in` mutlaka kaynak saatte **register çıkışından** gelmelidir (kombinasyonel glitch olmamalı) ve kaynak darbe genişliği hedef saat periyodunun en az $1.5\times$ katı olmalıdır (hızlıdan yavaşa geçiyorsan pulse-toggle synchronizer gerekir).

**2. Çok Bitlik Veri (Bus) İçin Neden 2-FF Çalışmaz?**
Örneğin 4-bit sayaç `0111` (7) → `1000` (8) geçerken her bitin tel gecikmesi (skew) farklıdır; hedef saat bazı bitleri eski, bazılarını yeni yakalayıp hiç var olmamış `1111` (15) değerini okuyabilir!
- **Çözüm:** **Asynchronous FIFO** kullan. Read ve Write pointer'ları ikili (binary) yerine **Gray Code**'a çevirerek diğer saat bölgesine 2-FF ile geçir (`gray = bin ^ (bin >> 1)`). Gray Code'da ardışık sayılar arasında **yalnızca 1 bit değiştiği** için bozuk ara değer okunması imkansızdır.

> **Mülakat İpucu:** Vivado'da `(* ASYNC_REG = "TRUE" *)` attribute'ünün iki FF'yi fiziksel olarak aynı slice'a yakın yerleştirip tel gecikmesini minimize ettiğini ve `set_max_delay -datapath_only` kısıtının neden `set_false_path`'ten daha güvenli olduğunu bilmek senior FPGA mühendisi işaretidir.

</details>

---

### Soru 19: FPGA'da Setup Time ve Hold Time ihlalleri (Timing Violations) nasıl oluşur ve nasıl çözülür?
**Etiketler:** `FPGA` · `STA` · `Timing Closure`

<details>
<summary><strong>Cevabı Gör</strong></summary>

İki senkron Flip-Flop (`FF1` → kombinasyonel mantık → `FF2`) arasındaki zamanlama denklemleri:

- **Setup Koşulu (Veri çok geç gelmemeli):**
  $$T_{\text{clk}} + T_{\text{skew}} \ge T_{\text{cq}} + T_{\text{comb,max}} + T_{\text{setup}}$$
- **Hold Koşulu (Yeni veri, eski veri yakalanmadan önce çok erken gelmemeli):**
  $$T_{\text{cq}} + T_{\text{comb,min}} \ge T_{\text{hold}} + T_{\text{skew}}$$

**Setup İhlali (Negative WNS — Worst Negative Slack) Çözümleri:**
1. **Pipelining (En etkili yöntem):** Uzun kombinasyonel yolu (ör. 32-bit çarpma + toplama + karşılaştırma) araya register koyarak böl. Gecikme (latency) 1 saat artar ama maksimum saat frekansı ($F_{\max}$) ciddi biçimde yükselir.
2. **High Fanout Azaltma:** Tek bir register yüzlerce yere gidiyorsa `MAX_FANOUT` kısıtı veya manuel register kopyalama (duplication) yap.
3. **DSP48 / BRAM İç Register'larını Aç:** Xilinx/Altera DSP bloklarındaki `MREG` ve `PREG` boru hattı register'larını aktif et.
4. **Saat Frekansını Düşür** veya çok çevrimli yollar için doğru `set_multicycle_path` kısıtı yaz.

**Hold İhlali (Negative WHS) Çözümleri:**
- **Kritik Bilgi:** Hold denkleminde $T_{\text{clk}}$ **yoktur!** Dolayısıyla **saat frekansını düşürmek Hold ihlalini ÇÖZMEZ!**
- Genellikle **kötü saat ağacı (clock skew)** yüzünden oluşur: lojikle üretilmiş (gated/divided) saat kullanma; mutlaka özel **BUFG / MMCM / PLL** saat ağlarını kullan, clock gating gerekiyorsa `BUFGCE` veya FF `CE` (Clock Enable) pinini kullan.

> **Mülakat İpucu:** *"Timing closure'ı son güne bırakmam; sentez sonrası `report_timing_summary` ile en kötü 10 yolu inceleyip lojik seviyesi (logic levels) 8–10'u aşan yerleri baştan pipeline ederim"* cümlesi mülakatta yüksek puan getirir.

</details>

---

### Soru 20: Radar ve Elektronik Harp'ta CFAR (Constant False Alarm Rate) eşikleme mantığı nasıl çalışır?
**Etiketler:** `Radar` · `DSP` · `Elektronik Harp`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Radar/sonar/RF spektrum tespitinde sabit bir güç eşiği belirlemek sahada çalışmaz: deniz dalgası (sea clutter), yağmur, arazi yansıması veya düşman karıştırması (noise jamming) taban gürültüsünü 20–30 dB yükselttiğinde sabit eşik ya **yanlış alarm fırtınası** üretir (izleyici/tracker çöker) ya da eşik yüksek tutulursa **zayıf hedefler kaçırılır**.

**CFAR Mantığı:**
Her test edilen hücre (**CUT — Cell Under Test**) için yerel gürültü seviyesi dinamik olarak kestirilir ve istenen yanlış alarm olasılığına ($P_{fa}$) karşılık gelen bir çarpan ($\alpha$) ile ölçeklenir:

```text
[ Training Cells (Sol) ] [ Guard ] [ CUT ] [ Guard ] [ Training Cells (Sağ) ]
```

- **Guard Cells (Koruma Hücreleri):** Hedefin yan lob enerjisinin veya genişliğinin gürültü kestirimine karışıp eşiği şişirmesini (self-masking) önler.
- **CFAR Varyantları:**
  - **CA-CFAR (Cell Averaging):** Eğitim hücrelerinin ortalamasını alır. Homojen gürültüde optimaldir, ancak **yakın iki hedef** varsa biri diğerinin eğitim penceresine girip eşiği yükselterek ikinci hedefi maskeleyebilir (target masking).
  - **OS-CFAR (Ordered Statistics):** Eğitim hücrelerini küçükten büyüğe sıralayıp $k$. sıradaki değeri seçer. Çoklu yakın hedeflere karşı çok dayanıklıdır (sıralama maliyeti biraz daha yüksektir).
  - **GO-CFAR / SO-CFAR:** Sol ve sağ pencerenin büyüğünü (clutter kenarında yanlış alarmı önler) veya küçüğünü (yakın hedefleri ayırır) seçer.

```python
import numpy as np

def ca_cfar_1d(power, num_train=16, num_guard=4, pfa=1e-4):
    N = 2 * num_train
    alpha = N * (pfa ** (-1.0 / N) - 1.0)
    detections = np.zeros(len(power), dtype=bool)
    half = num_train + num_guard
    for i in range(half, len(power) - half):
        left  = power[i - half : i - num_guard]
        right = power[i + num_guard + 1 : i + half + 1]
        noise_est = (np.sum(left) + np.sum(right)) / N
        detections[i] = power[i] > alpha * noise_est
    return detections
```

> **Mülakat İpucu:** FPGA'da CA-CFAR'ın kayan pencere toplamı (running sum) ile $O(1)$ ekleme/çıkarma maliyetinde gerçeklenebileceğini ve eşik çarpımı $\alpha$'nın 2'nin kuvveti veya DSP48 ile yapıldığını ekle.

</details>

---

### Soru 21: Sayısal Filtre Tasarımı: FIR ve IIR filtreler arasındaki farklar nelerdir? Savunma DSP/FPGA projelerinde hangisini ne zaman seçersin?
**Etiketler:** `DSP` · `FPGA` · `Filtre Tasarımı`

<details>
<summary><strong>Cevabı Gör</strong></summary>

| Özellik | FIR (Finite Impulse Response) | IIR (Infinite Impulse Response) |
| :--- | :--- | :--- |
| **Geri Besleme (Feedback)** | Yok (yalnızca sıfırlar / all-zero) | Var (kutuplar + sıfırlar) |
| **Kararlılık (Stability)** | **Her zaman kararlıdır (BIBO stable)** | Kutuplar birim çember dışına taşarsa kararsız olur |
| **Faz Tepkisi** | Simetrik katsayılarla **tam doğrusal faz (Linear Phase)** sağlanır | Doğrusal olmayan faz (group delay bozulması) |
| **Hesaplama / Donanım Maliyeti** | Keskin geçiş bandı için yüksek derece (çok tap / DSP48) | Aynı keskinlik için çok daha düşük derece |
| **Fixed-Point (Sabit Nokta) Davranışı** | Kuantizasyona çok dayanıklı | Geri besleme nedeniyle **limit cycle** salınımları ve taşma riski |

**Savunma / FPGA Seçim Kuralları:**
- **Radar darbe sıkıştırma (matched filter), haberleşme (RRC filtresi) ve faz-kritik uygulamalar:** Mutlaka **FIR** seçilir; çünkü doğrusal olmayan faz, modüleli sinyalin sembol şeklini (ISI) ve radar menzil profilini bozar.
- **Düşük güç/kaynaklı gömülü MCU'da ses/titreşim/sensör yumuşatma veya keskin notch (çentik) filtresi:** **IIR** (ikinci dereceden **SOS — Second-Order Sections / Biquad** kaskadları halinde! Yüksek dereceli tek IIR doğrudan gerçeklenmez, kutuplar kuantizasyonda kayar).
- **Decimation / Interpolation:** FPGA'da yüksek oranlı örnekleme hızı değişimlerinde çarpıcısız **CIC (Cascaded Integrator-Comb)** + telafi edici **Polyphase FIR** mimarisi kullanılır.

> **Mülakat İpucu:** *"Yüksek dereceli IIR filtreyi asla Direct Form I/II olarak tek polinomda gerçeklemem; numerik kararlılık için mutlaka Second-Order Sections (Biquad) zincirine bölerim"* demek pratik DSP olgunluğunun net göstergesidir.

</details>

---

## 4. Sistem Tasarımı & Saha Senaryoları

### Soru 22: GNSS'in karıştırıldığı (Jamming) ve aldatıldığı (Spoofing) ortamda İHA / İDA konum kestirimi mimarisi nasıl kurulur?
**Etiketler:** `Sistem Tasarımı` · `GNSS-Denied` · `Navigasyon`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Savunma sahasında GNSS'e körü körüne güvenen bir platform ilk 30 saniyede görev dışı kalır. Tasarım iki aşamalıdır: **(1) Saldırıyı Tespit Et & İzole Et**, **(2) Çok Katmanlı Yedek (Fallback) Navigasyon**.

**1. Jamming ve Spoofing Tespiti (GNSS Health & Anti-Spoof):**
- **Jamming:** $C/N_0$ (taşıyıcı/gürültü oranı) ani düşüşü, AGC (Automatic Gain Control) kazancının dibe vurması, uydu kilit kaybı.
- **Spoofing (Daha Tehlikeli — Sahte ama Güçlü Sinyal):**
  - *Kinematik Tutarsızlık (Innovation Gate):* GNSS'in bildirdiği konum/hız sıçraması, IMU entegrasyonu ile $3\sigma$ sınırından fazla çelişiyorsa GNSS ölçümünü füzyondan çıkar.
  - *Sinyal Seviyesi:* Tüm uyduların $C/N_0$ değerinin aynı anda yapay olarak yükselmesi, saat kayması (clock drift) anomalisi, çift antenli sistemde gelen sinyallerin geliş açısının (AoA) tek bir yer istasyonundan gelmesi.
  - *Donanım Katmanı:* **CRPA (Controlled Reception Pattern Antenna)** ile karıştırıcı yönüne dijital sıfır (null-steering) oluşturma.

**2. GNSS-Denied Navigasyon Mimarisi:**
- **Omurga:** Düşük drift'li taktik sınıf IMU (MEMS/FOG) + EKF / Factor Graph (GTSAM).
- **İHA İçin Yardımcı Sensörler:**
  - **VIO (Visual-Inertial Odometry):** Global shutter kamera + IMU ile kısa/orta vadeli göreceli konum (düşük irtifada optik akış + lazer altimetre + barometre).
  - **Harita / Arazi Eşleştirme (Terrain / Satellite Map Matching):** Uzun menzilde VIO'nun kümülatif sürüklenmesini (drift) sıfırlamak için aşağı bakan kamerayı önceden yüklü uydu ortofoto haritasıyla eşleştirme (mutlak konum düzeltmesi).
- **İDA (Su Üstü/Su Altı) İçin:** DVL (Doppler Velocity Log) + Manyetik/Fiber Optik Pusula + Radar/Kıyı Haritası Eşleştirme.

> **Mülakat İpucu:** Her zaman **drift bütçesi** konuş: *"VIO %1–2 mesafe hatası yapar; yani 10 km sonunda 100–200 m sapar. Bu sapmayı sıfırlamak için periyodik mutlak düzeltme (Map Matching) şarttır."*

</details>

---

### Soru 23: Düşük bant genişlikli ve sık kopan (DDIL) taktik veri bağında telemetri + video mimarisi nasıl tasarlanır?
**Etiketler:** `Sistem Tasarımı` · `Taktik Link` · `Networking`

<details>
<summary><strong>Cevabı Gör</strong></summary>

DDIL (*Denied, Degraded, Intermittent, Limited*) bir taktik RF linkinde (ör. 500 kbps – 4 Mbps, yüksek paket kaybı, ani 5–15 saniyelik kopmalar) standart internet protokolleri çöker.

**1. Trafik Önceliklendirme (Strict QoS / DiffServ Kuyrukları):**
Bant genişliği daraldığında tüm akışlar eşit davranamaz; katı öncelik sırası kurulur:
1. **P0 — Komut & Kontrol (C2):** Görev iptali, acil yönlendirme (en düşük gecikme, tekrar iletim/ACK).
2. **P1 — Kritik Telemetri:** Konum, batarya, sağlık durumu (kompakt binary protokol — MAVLink / Protobuf; asla JSON değil!).
3. **P2 — Taktik Metaveri:** Edge-AI'ın ürettiği hedef tespitleri (sınıf + koordinat + güven skoru — saniyede birkaç KB).
4. **P3 — Canlı Video:** Kalan bant genişliğini kullanır; link daralınca ilk feragat edilen katmandır.

**2. Video ve Taşıma Katmanı Tasarımı:**
- **Neden TCP Değil?** Kopmalı/kayıplı kablosuz linkte TCP paket kaybını ağ tıkanıklığı sanır, congestion window'u sıfırlar ve head-of-line blocking ile canlı videoda saniyelerce donma yaratır.
- **Çözüm:** **UDP + Uygulama Katmanı FEC (Forward Error Correction — Reed-Solomon / RaptorQ)**. Kayıp %10–15 iken yeniden iletim (RTT) beklemeden paketler anında onarılır.
- **Codec Optimizasyonu:** H.265/HEVC, **Periodic Intra-Refresh** (büyük I-frame patlamalarının dar linki tıkamasını engeller), **ABR (Adaptive Bitrate)** ile link RSSI/paket kaybına göre çözünürlük/FPS düşürme (ör. 1080p@30 → 480p@10 → sadece tespit anında ROI kırpılmış yüksek kaliteli kare gönderimi).

**3. Link Kopması (Lost-Link) Davranışı:**
Link koptuğunda kritik loglar ve tespit görüntüleri yerel SSD/eMMC'de kuyruklanır (**Store-and-Forward**); platform önceden tanımlı otonom kuralla (ör. 30 sn sonra RTL veya göreve devam) güvenli biçimde hareket eder.

> **Mülakat İpucu:** *"Edge'de yapay zeka koşuyorsa, tüm ham videoyu yer istasyonuna basmak yerine yalnızca tespit edilen hedefin kırpılmış (crop) karesini + GPS koordinatını göndermek bant genişliği ihtiyacını %95 azaltır"* yaklaşımı savunma mimarlarının bayıldığı bir optimizasyondur.

</details>

---

### Soru 24: Sahada kilitlenen (hang) bir gömülü sistemde Watchdog + Blackbox (Kara Kutu) loglama mimarisi nasıl tasarlanır?
**Etiketler:** `Gömülü Sistemler` · `Reliability` · `Post-Mortem`

<details>
<summary><strong>Cevabı Gör</strong></summary>

**En Yaygın Hata:** Tek bir `Idle Task` veya `SysTick ISR` içinde `HAL_IWDG_Refresh()` çağırmak. Bu durumda ana kontrol görevi deadlock'a girse bile ISR/Idle çalışmaya devam ettiği için Watchdog **asla tetiklenmez** ve sistem sahada zombi gibi kilitli kalır!

**Doğru Watchdog Mimarisi (Task-Level Heartbeat Supervisor):**
1. Her kritik RTOS görevi (ör. Sensör, Kontrol, Haberleşme) kendi döngüsünü sağlıklı tamamladığında merkezi bir `uint32_t alive_mask` içinde kendi bitini set eder.
2. En yüksek öncelikli **Watchdog Supervisor** görevi periyodik uyanır; **tüm zorunlu bitler set edilmişse** donanımsal Watchdog'u besler ve maskeyi sıfırlar. Bir görev bile takıldıysa Watchdog bilerek beslenmez ve donanım reseti tetiklenir.
3. Mümkünse **Windowed Watchdog (WWDG)** (hem çok geç hem çok erken beslemeyi yakalar) ve kritik platformlarda harici bağımsız donanım watchdog IC kullanılır.

**Blackbox (Post-Mortem Crash Dump) Tasarımı:**
Reset atmak sistemi kurtarır ama *neden* kilitlendiğini bilmezsen aynı hata sahada tekrarlar:
- `HardFault_Handler` veya Watchdog ön-kesmesinde (Early Wakeup Interrupt):
  - CPU bağlamını (`PC`, `LR`, `SP`, `PSR`), ARM hata register'larını (`CFSR`, `HFSR`, `BFAR`, `MMFAR`) ve son çalışan task ID'sini yakala.
  - Linker script'te reset sırasında sıfırlanmayan **`.noinit` RAM** bölgesine (CRC32 + magic number ile) veya **FRAM / NOR Flash ring-buffer**'a yaz.
- Sistem tekrar açıldığında `RCC_CSR` (Reset Cause Register) okunur; eğer sebep `IWDG`/`WWDG` veya `HardFault` ise `.noinit` / Flash'taki kara kutu kaydı yer istasyonuna telemetri olarak raporlanır.

```c
typedef struct {
    uint32_t magic;       /* 0xDEADBEEF */
    uint32_t pc;          /* Hatanın oluştuğu komut adresi */
    uint32_t lr;          /* Çağıran fonksiyon adresi */
    uint32_t cfsr;        /* Configurable Fault Status Register */
    uint32_t task_mask;   /* Hangi görevler yanıt veriyordu */
    uint32_t crc32;
} CrashDump_t;

__attribute__((section(".noinit"))) static CrashDump_t g_crash_dump;
```

> **Mülakat İpucu:** `PC` ve `LR` adreslerini derleme çıktısı `.elf` dosyası üzerinde `arm-none-eabi-addr2line -e firmware.elf -a -f 0x08004A2C` ile doğrudan satır numarasına çevirdiğini anlat.

</details>

---

### Soru 25: Gerçek zamanlı görev bilgisayarında (Mission Computer) deterministik Failsafe ve Graceful Degradation mimarisi nasıl kurulur?
**Etiketler:** `Sistem Tasarımı` · `Failsafe` · `FSM`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Sahada bileşenler her zaman tamamen "ya çalışıyor ya ölü" olmaz; çoğu arıza kısmi bozulmadır (ör. EO kamera buğulanır, LiDAR'ın yarısı kirlenir, iki bataryadan biri düşer).

**Mimari Bileşenler:**
1. **Merkezi Health Monitor (Sağlık Matrisi):** Her alt sistem (IMU, GNSS, Kamera, Motor ESC, Link) belirli bir frekansta heartbeat ve durum (`OK`, `DEGRADED`, `FAULT`) yayınlar. Her kalem için **timeout** ve **histerezis (debounce)** tanımlanır (tek bir anlık paket düşüşünde hemen acil durum tetiklenmez).
2. **Açık Durum Makinesi (FSM / Behavior Tree):**
   - `INIT` → `PREFLIGHT_CHECK` → `ARMED` → `MISSION` → `DEGRADED_MISSION` → `FAILSAFE (RTL / Loiter)` → `EMERGENCY_TERMINATE`
   - Her geçiş (transition) tek bir deterministik kurallar tablosuyla tanımlanır; rastgele `if/else` bayrakları (boolean spaghetti) yasaktır.
3. **Graceful Degradation (Kademeli Düşüş):**
   - EO kamera giderse → Termal (LWIR) kameraya otomatik geçiş.
   - GNSS giderse → VIO + Harita Eşleştirme moduna geçiş ve görev yarıçapını daraltma.
   - Görev bilgisayarı (Jetson) kilitlenirse → Alt seviye uçuş kontrolcüsü (Pixhawk/STM32) heartbeat kaybını algılar ve kontrolü devralıp aracı eve döndürür (uçuş güvenliği asla yüksek seviye Linux bilgisayarının insafına bırakılmaz!).

> **Mülakat İpucu:** *"Yüksek seviye AI/Linux bilgisayarı (Non-Safety-Critical) ile alt seviye uçuş/hareket kontrolcüsünü (Safety-Critical RTOS) fiziksel ve mantıksal olarak ayırırım (Mixed-Criticality Architecture)"* ifadesi aviyonik/otonomi mülakatlarında çok güçlü bir sinyaldir.

</details>

---

### Soru 26: Taktik gömülü platformlarda Güvenli Önyükleme (Secure Boot) ve sahada güvenli firmware güncelleme (A/B Partition OTA) nasıl tasarlanır?
**Etiketler:** `Siber Güvenlik` · `Bootloader` · `Gömülü Sistemler`

<details>
<summary><strong>Cevabı Gör</strong></summary>

Sahada ele geçirilen veya siber saldırıya uğrayan bir platformun firmware'inin değiştirilmesini (tampering) ve güncelleme sırasında cihazın tuğlaya dönmesini (bricking) önlemek için iki mekanizma birlikte tasarlanır:

**1. Secure Boot (Güven Zinciri — Chain of Trust):**
- **Root of Trust (RoT):** Değiştirilemez dahili ROM bootloader ve **OTP / eFuse** içine yakılmış üretici **Public Key Hash**'i (veya HSM/TPM).
- Bootloader, bir sonraki aşamanın (Application Firmware) **SHA-256** özetini hesaplar ve **ECDSA / Ed25519** dijital imzasını doğrular. İmza geçersizse kod **asla çalıştırılmaz**.
- **Anti-Rollback Koruması:** Güvenlik açığı olan eski ama *imzalı* bir firmware'in tekrar yüklenmesini önlemek için sürüm numarası monotonik bir donanım sayacıyla (OTP/eFuse security counter) karşılaştırılır.
- **Debug Kilidi:** Üretim birimlerinde JTAG/SWD portları kapatılır (RDP Level 2 / Secure Debug authentication).

**2. A/B (Dual-Bank) Atomik Güncelleme:**
- Flash bellek iki eşit uygulama bölgesine bölünür: **Slot A (Aktif)** ve **Slot B (Pasif)**.
- Güncelleme inerken sistem Slot A'dan normal çalışmaya devam eder; yeni imaj Slot B'ye yazılır.
- Yazma bitince bütünlük (CRC + dijital imza) doğrulanır ve bootloader'a *"bir sonraki açılışta Slot B'yi **deneme (trial)** modunda başlat"* bayrağı konur.
- Slot B açıldıktan sonra kendi kendini test edip (self-test: sensörler + haberleşme ayakta) `confirm_update()` çağırarak kalıcı hale getirir. Eğer yeni sürüm açılışta çökerse Watchdog reset atar ve bootloader otomatik olarak **sağlıklı Slot A'ya geri döner (automatic rollback)**.

> **Mülakat İpucu:** MCUboot (Zephyr/FreeRTOS) veya RAUC/Mender (Embedded Linux) gibi sahada kanıtlanmış açık kaynak A/B mimarilerinden referans vermek uygulamalı tecrübe gösterir.

</details>

---

### Soru 27: Çok sensörlü bir platformda (Kamera + LiDAR + IMU + Radar) donanımsal zaman senkronizasyonu (Hardware Sync) nasıl kurulur?
**Etiketler:** `Sensör Füzyonu` · `PTP` · `Donanım Tasarımı`

<details>
<summary><strong>Cevabı Gör</strong></summary>

**Problem:** Yazılımsal zaman damgası (mesajın Linux kernel'e veya ROS2 callback'ine ulaştığı an), USB/Ethernet sürücü kuyrukları, işletim sistemi zamanlayıcısı ve sensör içi işleme yüzünden **5–40 ms arası değişken gecikme (jitter)** taşır. 50 m/s bağıl hızla hareket eden bir hedefte 20 ms'lik senkronizasyon kayması, LiDAR noktaları ile kamera piksellerinin **1 metre kayık** üst üste binmesine yol açar.

**Profesyonel Donanımsal Senkronizasyon Mimarisi:**
1. **Tek Ana Saat (Grandmaster Clock):** GNSS alıcısından gelen **1 PPS (Pulse Per Second)** elektrik darbesi + NMEA/UBX zaman mesajı (GNSS yoksa yüksek kararlılıklı lokal OCXO/TCXO).
2. **Ağ Üzerindeki Sensörler (LiDAR, Radar, Görev Bilgisayarı):** **IEEE 1588 PTP (Precision Time Protocol / `ptp4l`)** ve NIC üzerinde **Hardware Timestamping** ile tüm cihazların saatleri **mikrosaniye altı (< 1 µs)** hassasiyetle eşitlenir.
3. **Kamera Senkronizasyonu:**
   - **Global Shutter** kamera kullanılır (Rolling Shutter yüksek hız/titreşimde jöle etkisi yaratır ve her satırın zaman damgası farklıdır).
   - Kamera serbest koşmaz (free-run); bir MCU veya FPGA'dan üretilen hassas **External Hardware Trigger** (ör. 30 Hz TTL darbe) ile tetiklenir ve tetik anının tam zaman damgası (exposure midpoint = trigger + exposure/2) kaydedilir.
4. **IMU Eşleştirme:** IMU'nun `DATA_READY` (DRDY) kesme pini aynı zamanlayıcı MCU/FPGA tarafından yakalanır; böylece kamera karesi, LiDAR taraması ve IMU örneği **aynı fiziksel zaman ekseninde** birleşir.

> **Mülakat İpucu:** *"Exposure midpoint (pozlama ortası)"* detayını söylemek — özellikle düşük ışıkta 10 ms pozlama süresinde görüntünün tetik anını değil, tetik + 5 ms anını temsil ettiğini bilmek — görüntü işleme & füzyon mülakatlarında çok nadir görülen kıdemli bir ince ayardır.

</details>

---

## 🎯 Mülakat Öncesi Son 48 Saat Kontrol Listesi

- [ ] Kendi GitHub projelerinden **en az 2 tanesini** mimari diyagram, darboğaz ölçümü (latency/RAM/LUT) ve *"bugün baştan yazsam neyi değiştirirdim?"* perspektifiyle 5 dakikada anlatabilecek şekilde prova et.
- [ ] Kulvarındaki temel araçların çıktılarını okuyabildiğinden emin ol: `arm-none-eabi-size` / `.map` dosyası, `tegrastats` / `nsys`, `ros2 topic hz/bw/info --verbose`, Vivado `report_timing_summary` / `report_utilization`.
- [ ] Bilmediğin bir soruda **asla uydurma**: *"Bunu sahada birebir gerçeklemedim ama temel prensipten giderek şöyle yaklaşırım..."* demek, savunma mühendisliğinde güvenilirlik puanı kazandırır.

---

<p align="center">
  <a href="../../README.md">🏠 Ana Sayfa</a> •
  <a href="../rehber/teknik-lidere-ulasma.md">🚪 Teknik Lidere Ulaşma</a> •
  <a href="../rehber/teknik-yol-haritasi.md">🗺️ Teknik Yol Haritası</a> •
  <a href="../rehber/acik-kaynak-proje-fikirleri.md">💡 Açık Kaynak Proje Fikirleri</a>
</p>
