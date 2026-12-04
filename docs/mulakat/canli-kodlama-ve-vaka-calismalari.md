<p align="center">
  <img src="../../assets/banner-warroom-interview.svg" alt="Canlı Kodlama ve Saha Vaka Çalışmaları" width="100%" />
</p>

# ⚡ Canlı Kodlama ve Saha Vaka Çalışmaları (8 Laboratuvar)

Teorik mülakatı geçtikten sonra teknik liderlerin (*Team Lead / Principal Engineer*) masaya koyduğu ikinci aşama **canlı kodlama (*live coding*) ve beyaz tahta mimari vakalarıdır**. Savunma teknolojilerinde amaç LeetCode ezberlemek değil; **bellek güvenliği, deterministik zamanlama, donanım sınırları, taşma koruması ve arıza dayanıklılığı (*fault tolerance*)** altında çalışan temiz kod üretebilmektir.

Bu çalışma kitabı, **[Teknik Mülakat Soru Bankası (27 Soru)](teknik-mulakat-soru-bankasi.md)** dokümanının doğrudan uygulamalı devamıdır. Her vakada önce **Problem Tanımı** ile **Kısıt ve Sınır Durumlarını** oku, kendi çözümünü kağıda/editöre yaz, ardından `<details>` bloğunu açarak referans implementasyon, donanım notları ve mülakatçının tuzak sorularıyla karşılaştır.

> **Canlı Kodlamada Altın Kural:** İlk satırı yazmadan önce **3 şeyi sesli sor ve netleştir:**
> **(1)** Veri boyutu, frekans ve bellek/gecikme bütçesi nedir?
> **(2)** Dinamik bellek (`malloc`/`new`) yasak mı, hata durumunda sistem nasıl davranmalı?
> **(3)** Giriş verisi bozuk, parçalı veya eşzamanlı gelirse ne olur?

---

## 🧭 Hızlı Gezinme (4 Kulvar · 8 Uygulamalı Vaka)

| Vaka | Kulvar | Dil / Teknoloji | Odaklandığı Gerçek Saha Problemi |
| :---: | :--- | :--- | :--- |
| **[1](#vaka-1-lock-free-spsc-ring-buffer-c20--c11)** | Gömülü & RTOS | `C++20` / `C11` | ISR–Task veya DMA–Thread arası mutex'siz veri aktarımı & false sharing |
| **[2](#vaka-2-binary-telemetry-frame-parser--crc-16ccitt-c)** | Haberleşme & Protokol | `C99/C11` | Parçalı UART/DMA tamponlarında senkronizasyon, gürültü ve CRC doğrulaması |
| **[3](#vaka-3-fixed-point-q15-fir-digital-filter-c-fpusuz)** | DSP & Aviyonik | `C99` (Sabit Nokta) | FPU'suz MCU'da `Q15` FIR süzgeç, 64-bit MAC ve doyma (*saturation*) koruması |
| **[4](#vaka-4-bitwise-mmio-register-ve-bit-alanı-manipülasyonu-c)** | Donanım Sürücü | `C11` (`MMIO`) | UB'siz register okuma-yazma, atomik RMW ve `W1C` bayrak tuzağı |
| **[5](#vaka-5-gürültülü-irtifamesafe-sensörleri-için-1d-kalman-süzgeci-python)** | Otonomi & Füzyon | `Python` | Barometre/Radar altimetre füzyonu, Joseph formu ve aykırı değer kapılaması |
| **[6](#vaka-6-1d-ca-cfar-radar-hedef-tespit-algoritması-python--numpy)** | Radar & Elektronik Harp | `Python` / `NumPy` | Koruma/eğitim hücreleri, $P_{\text{fa}}$ eşiği ve kenar hücre bozulmalarını önleme |
| **[7](#vaka-7-ros2-heartbeat-watchdog-ve-failsafe-düğüm-iskeleti-c20-rclcpp)** | ROS2 & Görev Bilgisayarı | `C++20` / `rclcpp` | Monotonik saatle link kopması tespiti, QoS uyumu ve histerezisli toparlanma |
| **[8](#vaka-8-glitch-free-tetikleme-senkronizörü-ve-yükselen-kenar-algılayıcı-verilog)** | FPGA & Sayısal Tasarım | `Verilog-2001` | 2-FF CDC metastabilite koruması, debounce sayacı ve tek çevrimlik darbe çıkışı |

---

## Vaka 1: Lock-Free SPSC Ring Buffer (`C++20` / `C11`)

**Kulvar:** `C++20` · `C11 <stdatomic.h>` · `RTOS / ISR` · `Cache Coherency`

### Problem Tanımı
Bir **kesme servis rutini (ISR / DMA Callback)** veya yüksek öncelikli sensör okuma iş parçacığı (**tek üretici — Single Producer**), gelen telemetri örneklerini bir işçi iş parçacığına (**tek tüketici — Single Consumer**) aktaracaktır. Sistemde `mutex` kullanımı yasaktır (ISR içinde kilit alınamaz ve priority inversion riski vardır).

Sabit kapasiteli, dinamik bellek ayırmayan, `push` ve `pop` işlemlerinde **lock-free / wait-free** çalışan bir **SPSC (Single-Producer Single-Consumer) Ring Buffer** yaz.

### Kısıtlar ve Sınır Durumları
1. **Kapasite:** Derleme zamanında `2^N` (ikinin kuvveti) olarak sabitlenmelidir (`Capacity >= 2`). Modulo (`%`) operatörü yerine bit maskeleme (`& (Capacity - 1)`) kullanılmalıdır.
2. **Tam Kapasite Kullanımı vs. 1 Boş Slot:** Monoton artan işaretsiz indisler (`size_t head`, `tail`) kullanıldığında tüm `Capacity` slotları kullanılabilir; ancak `size_t` taşmasında (*wrap-around*) dolu/boş kontrolü bozulmamalıdır.
3. **Bellek Sıralaması (*Memory Ordering*):** `memory_order_seq_cst` kullanma; yalnızca doğru `acquire` / `release` / `relaxed` semantiğini uygula.
4. **False Sharing Koruması:** Çok çekirdekli (SMP) sistemlerde üreticinin yazdığı `head_` ile tüketicinin yazdığı `tail_` aynı 64-byte L1 cache satırına düşmemelidir.

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`C++20`)

```cpp
#include <array>
#include <atomic>
#include <cstddef>
#include <type_traits>

template <typename T, std::size_t Capacity>
class SpscRingBuffer {
    static_assert(Capacity >= 2U, "Capacity must be at least 2");
    static_assert((Capacity & (Capacity - 1U)) == 0U,
                  "Capacity must be a power of two");
    static_assert(std::is_trivially_copyable_v<T>,
                  "T must be trivially copyable for lock-free deterministic transfer");

public:
    SpscRingBuffer() = default;
    SpscRingBuffer(const SpscRingBuffer&) = delete;
    SpscRingBuffer& operator=(const SpscRingBuffer&) = delete;

    // Yalnızca Producer tarafından çağrılmalıdır.
    [[nodiscard]] bool push(const T& item) noexcept {
        const std::size_t head = head_.load(std::memory_order_relaxed);
        const std::size_t tail = tail_.load(std::memory_order_acquire);

        // İşaretsiz modüler çıkarma: head veya tail taşsa bile (Capacity <= SIZE_MAX/2)
        // aradaki fark her zaman tam eleman sayısını verir.
        if (static_cast<std::size_t>(head - tail) >= Capacity) {
            return false; // Tampon dolu
        }

        buffer_[head & kMask] = item;

        // Release: buffer_ yazımının, güncellenmiş head_ görünmeden önce
        // bellek alt sisteminde tamamlanmasını garanti eder.
        head_.store(head + 1U, std::memory_order_release);
        return true;
    }

    // Yalnızca Consumer tarafından çağrılmalıdır.
    [[nodiscard]] bool pop(T& out) noexcept {
        const std::size_t tail = tail_.load(std::memory_order_relaxed);
        const std::size_t head = head_.load(std::memory_order_acquire);

        if (head == tail) {
            return false; // Tampon boş
        }

        out = buffer_[tail & kMask];

        // Release: buffer_ okumasının tamamlandığını producer'a bildirir;
        // böylece producer aynı slotun üzerine erkenden yazamaz.
        tail_.store(tail + 1U, std::memory_order_release);
        return true;
    }

    [[nodiscard]] std::size_t size_approx() const noexcept {
        const std::size_t head = head_.load(std::memory_order_acquire);
        const std::size_t tail = tail_.load(std::memory_order_acquire);
        return static_cast<std::size_t>(head - tail);
    }

private:
    static constexpr std::size_t kMask = Capacity - 1U;
    static constexpr std::size_t kCacheLineBytes = 64U;

    // head_ ve tail_ ayrı cache satırlarına yerleştirilerek False Sharing önlenir.
    alignas(kCacheLineBytes) std::atomic<std::size_t> head_{0U};
    alignas(kCacheLineBytes) std::atomic<std::size_t> tail_{0U};
    alignas(kCacheLineBytes) std::array<T, Capacity> buffer_{};
};
```

> **C11 (`<stdatomic.h>`) Karşılığı Notu:** Saf C projelerinde aynı mantık `_Alignas(64) atomic_size_t head, tail;` ve `atomic_load_explicit(..., memory_order_acquire)` / `atomic_store_explicit(..., memory_order_release)` çağrılarıyla birebir kurulur.

### Karmaşıklık ve Donanım Notları
- **Zaman Karmaşıklığı:** `push` ve `pop` her ikisi de kesin **O(1)** (döngü yok, CAS retry yok — yani sadece *lock-free* değil aynı zamanda **wait-free**!).
- **Bellek Karmaşıklığı:** Statik **O(Capacity)**, sıfır heap tahsisi.
- **Donanım Gerçeği (ARMv7/v8 vs x86_64):** x86_64 TSO (Total Store Order) bellek modelinde `acquire`/`release` derleyici barrier'ına derlenir; ancak **ARM Cortex-A / Cortex-R** gibi *weakly-ordered* mimarilerde donanım `LDAR` / `STLR` (veya `DMB ISH`) talimatları üretir. `head_.store` üzerinde `relaxed` kullanılsaydı, CPU `head_` artışını `buffer_` yazımından öne çekebilir ve tüketici yarı-yazılmış bozuk veri okurdu.
- **False Sharing:** `alignas(64)` olmasaydı `head_` ve `tail_` aynı cache line'da oturur, her `push` ve `pop` diğer çekirdeğin L1 cache satırını *MESI invalidation* ile boşa düşürürdü (yüksek frekanslı telemetride %40–%70 throughput kaybı).

### Mülakatçının Tuzak Takip Soruları
1. *"Bu yapı 2 üretici + 1 tüketici için neden bozulur?"*
   - İki üretici aynı anda aynı `head` değerini `relaxed` okuyup aynı slota yazabilir (**data race**). MPMC için `compare_exchange_weak` (CAS) ve slot bazlı sıra numarası (*sequence counter*) gerekir.
2. *"Tek çekirdekli Cortex-M4 üzerinde `alignas(64)` gerekli mi?"*
   - Tek çekirdekte cache coherency trafiği (false sharing) yoktur; ancak 64-byte padding RAM'i şişirir. `#ifdef SMP` veya hedef mimariye göre cache line hizalaması koşullu yapılmalıdır.
3. *"Cortex-M0+ üzerinde `std::atomic<size_t>` gerçekten lock-free midir?"*
   - Cortex-M0+'ta `LDREX`/`STREX` yoktur; ancak saf load/store (`head_.load`/`store`) 32-bit hizalı adreslerde donanımsal olarak tek döngüde atomiktir (`std::atomic<uint32_t>::is_always_lock_free == true` olsa da `fetch_add`/`exchange` libatomic kilidine düşebilir; SPSC sadece load/store kullandığı için M0+'ta bile güvenlidir).

</details>

---

## Vaka 2: Binary Telemetry Frame Parser + CRC-16/CCITT (`C`)

**Kulvar:** `C99/C11` · `UART / DMA` · `Protokol Tasarımı` · `Durum Makinesi (FSM)`

### Problem Tanımı
Bir İHA/İDA yer kontrol istasyonu ile uçuş bilgisayarı arasındaki UART veya radyo modem hattından aşağıdaki ikili (*binary*) çerçeve akmaktadır:

```text
+--------+--------+--------+--------+------------------+--------+--------+
| SYNC1  | SYNC2  | MSG_ID |  LEN   |     PAYLOAD      | CRC_HI | CRC_LO |
| (0xAA) | (0x55) | (1 B)  | (1 B)  | (0 .. MAX_LEN B) | (1 B)  | (1 B)  |
+--------+--------+--------+--------+------------------+--------+--------+
                                    \__________ CRC-16/CCITT-FALSE ________/
```

Veriler DMA veya seri porttan **parça parça (ör. 1 byte, 3 byte veya 17 byte'lık rastgele kesintili bloklar)** halinde gelmektedir ve hatta gürültü (hatalı başlangıç byte'ları, kopuk paketler) vardır. Çerçeveleri sıfır dinamik bellekle ayrıştıran, **CRC-16/CCITT-FALSE** (`poly = 0x1021`, `init = 0xFFFF`, `MSG_ID + LEN + PAYLOAD` üzerinden) doğrulayan bir **C durum makinesi (FSM)** yaz.

### Kısıtlar ve Sınır Durumları
1. **Çift `SYNC1` Tuzağı (`0xAA 0xAA 0x55`):** `SYNC2` beklenirken tekrar `0xAA` gelirse parser başa (`WAIT_SYNC1`) dönmemeli, `WAIT_SYNC2` durumunda kalmalıdır; aksi halde hemen arkasından gelen `0x55` kaçırılır.
2. **Aşırı Uzunluk Koruması:** `LEN > TELEM_MAX_PAYLOAD` ise paket reddedilmeli ve yeni başlık aramaya hemen dönülmelidir (buffer overflow engellenmeli).
3. **Sıfır Uzunluklu Payload (`LEN == 0`):** Kalp atışı (heartbeat) veya ACK paketlerinde `LEN == 0` geçerlidir; FSM doğrudan `CRC_HI` aşamasına atlamalıdır.
4. **Payload İçinde `0xAA 0x55` Geçmesi:** Parser `PAYLOAD` durumundayken veri içindeki `0xAA 0x55` dizisini yeni paket başlangıcı sanmamalıdır.

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`C99/C11`)

```c
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

#define TELEM_SYNC1       ((uint8_t)0xAAU)
#define TELEM_SYNC2       ((uint8_t)0x55U)
#define TELEM_MAX_PAYLOAD (128U)

typedef enum {
    PARSER_WAIT_SYNC1 = 0,
    PARSER_WAIT_SYNC2,
    PARSER_MSG_ID,
    PARSER_LEN,
    PARSER_PAYLOAD,
    PARSER_CRC_HI,
    PARSER_CRC_LO
} ParserState_t;

typedef struct {
    uint8_t msg_id;
    uint8_t len;
    uint8_t payload[TELEM_MAX_PAYLOAD];
} TelemFrame_t;

typedef void (*TelemFrameCallback_t)(const TelemFrame_t *frame, void *ctx);

typedef struct {
    ParserState_t        state;
    TelemFrame_t         frame;
    uint8_t              payload_idx;
    uint16_t             crc_calc;
    uint16_t             crc_rx;
    uint32_t             crc_errors;
    uint32_t             len_errors;
    TelemFrameCallback_t on_frame;
    void                *ctx;
} TelemParser_t;

static uint16_t crc16_ccitt_step(uint16_t crc, uint8_t byte) {
    crc ^= (uint16_t)((uint16_t)byte << 8U);
    for (uint8_t bit = 0U; bit < 8U; ++bit) {
        if ((crc & 0x8000U) != 0U) {
            crc = (uint16_t)((crc << 1U) ^ 0x1021U);
        } else {
            crc = (uint16_t)(crc << 1U);
        }
    }
    return crc;
}

void telem_parser_init(TelemParser_t *p, TelemFrameCallback_t cb, void *ctx) {
    if (p == NULL) {
        return;
    }
    p->state       = PARSER_WAIT_SYNC1;
    p->payload_idx = 0U;
    p->crc_calc    = 0xFFFFU;
    p->crc_rx      = 0U;
    p->crc_errors  = 0U;
    p->len_errors  = 0U;
    p->on_frame    = cb;
    p->ctx         = ctx;
}

static void parser_feed_byte(TelemParser_t *p, uint8_t b) {
    switch (p->state) {
    case PARSER_WAIT_SYNC1:
        if (b == TELEM_SYNC1) {
            p->state = PARSER_WAIT_SYNC2;
        }
        break;

    case PARSER_WAIT_SYNC2:
        if (b == TELEM_SYNC2) {
            p->crc_calc = 0xFFFFU;
            p->state    = PARSER_MSG_ID;
        } else if (b != TELEM_SYNC1) {
            /* 0xAA gelirse WAIT_SYNC2'de kal; 0xAA 0xAA 0x55 dizisini yakala */
            p->state = PARSER_WAIT_SYNC1;
        }
        break;

    case PARSER_MSG_ID:
        p->frame.msg_id = b;
        p->crc_calc     = crc16_ccitt_step(p->crc_calc, b);
        p->state        = PARSER_LEN;
        break;

    case PARSER_LEN:
        if (b > TELEM_MAX_PAYLOAD) {
            p->len_errors++;
            p->state = PARSER_WAIT_SYNC1;
            break;
        }
        p->frame.len   = b;
        p->payload_idx = 0U;
        p->crc_calc    = crc16_ccitt_step(p->crc_calc, b);
        p->state       = (b == 0U) ? PARSER_CRC_HI : PARSER_PAYLOAD;
        break;

    case PARSER_PAYLOAD:
        p->frame.payload[p->payload_idx++] = b;
        p->crc_calc = crc16_ccitt_step(p->crc_calc, b);
        if (p->payload_idx >= p->frame.len) {
            p->state = PARSER_CRC_HI;
        }
        break;

    case PARSER_CRC_HI:
        p->crc_rx = (uint16_t)((uint16_t)b << 8U);
        p->state  = PARSER_CRC_LO;
        break;

    case PARSER_CRC_LO:
        p->crc_rx |= (uint16_t)b;
        if (p->crc_rx == p->crc_calc) {
            if (p->on_frame != NULL) {
                p->on_frame(&p->frame, p->ctx);
            }
        } else {
            p->crc_errors++;
        }
        p->state = PARSER_WAIT_SYNC1;
        break;

    default:
        p->state = PARSER_WAIT_SYNC1;
        break;
    }
}

void telem_parser_feed(TelemParser_t *p, const uint8_t *buf, size_t len) {
    if ((p == NULL) || (buf == NULL)) {
        return;
    }
    for (size_t i = 0U; i < len; ++i) {
        parser_feed_byte(p, buf[i]);
    }
}
```

### Karmaşıklık ve Donanım Notları
- **Zaman Karmaşıklığı:** Byte başına **O(1)** (bit-by-bit CRC döngüsü sabit 8 iterasyon; yüksek hızlı linklerde 256×2 byte'lık `const uint16_t crc_lut[256]` tablosu ile tek tablo erişimine indirgenebilir).
- **Bellek Karmaşıklığı:** Sabit **O(TELEM_MAX_PAYLOAD)** (~140–160 byte), dinamik bellek sıfır.
- **Donanım Gerçeği:** Bazı STM32/GD32 MCU'larda donanımsal CRC ünitesi bulunur; ancak standart STM32F4 CRC birimi yalnızca CRC-32 Ethernet polinomu desteklerken, STM32G4/H7 serisi programlanabilir CRC-16 polinomunu donanımda hesaplayabilir.

### Mülakatçının Tuzak Takip Soruları
1. *"Gürültü yüzünden `LEN` byte'ı `0x05` yerine `0x7F` (127) olarak bozulursa ne olur?"*
   - Parser 127 byte boyunca `PAYLOAD` durumuna kilitlenir ve o sırada gelen **bir sonraki gerçek çerçeveyi yutar**! **Çözüm:** (a) Byte arası zaman aşımı (*inter-byte timeout*, ör. 10 ms sessizlikte FSM'i `WAIT_SYNC1`'e sıfırla) veya (b) **COBS (Consistent Overhead Byte Stuffing)** kullanarak çerçeve ayırıcı `0x00` byte'ının payload içinde asla geçmemesini garanti etmek (böylece her `0x00` anında yeni senkronizasyon noktası olur).
2. *"Callback içinde çok uzun iş yapılırsa UART RX DMA buffer'ı taşar mı?"*
   - Evet! `on_frame` callback'i yalnızca ayrıştırılmış `TelemFrame_t` yapısını Vaka 1'deki gibi bir SPSC kuyruğuna atmalı, ağır işi düşük öncelikli görev yapmalıdır.

</details>

---

## Vaka 3: Fixed-Point Q15 FIR Digital Filter (`C`, FPU'suz)

**Kulvar:** `C99` · `DSP` · `Sabit Noktalı (Fixed-Point)` · `ARM Cortex-M0+/M3`

### Problem Tanımı
FPU (*Floating Point Unit*) içermeyen düşük maliyetli/düşük güçlü bir mikrodenetleyicide (ör. Cortex-M0+ veya sabit noktalı sensör arayüzü) `float`/`double` kullanmak yazılım emülasyonu (*soft-float*) nedeniyle onlarca kat CPU çevrimi harcar.

`Q1.15` (`int16_t`) formatında giriş örnekleri ve `Q1.15` katsayıları alan, $N$-tap'lı dairesel tampon (*circular delay line*) kullanan, **taşmasız ve doyma (*saturation*) korumalı** bir FIR (Finite Impulse Response) süzgeç fonksiyonu yaz:
$$y[n] = \sum_{k=0}^{N-1} h[k] \cdot x[n - k]$$

### Kısıtlar ve Sınır Durumları
1. **Q1.15 Temsili:** `int16_t` değeri $[-32768, +32767]$, matematiksel olarak $[-1.0, 1.0 - 2^{-15}]$ aralığını temsil eder ($1.0 \leftrightarrow 32768$).
2. **Akümülatör Taşması (Kritik!):** İki `Q15` sayının çarpımı `Q2.30` üretir (`(-32768) * (-32768) = +2^30`). Eğer `int32_t` akümülatör kullanılırsa sadece 2 tap toplamında `2^31` oluşur ve **Signed Integer Overflow (UB)** meydana gelir!
3. **Yuvarlama (*Rounding*):** Yalnızca sağa kaydırmak (*truncation*) DC sapmaya (negatif bias) yol açar; en yakın tam sayıya yuvarlama (`+ (1 << 14)`) eklenmelidir.
4. **Doyma (*Saturation*):** Geçici aşım (*overshoot*) sonucu çıkış `32767`'yi aşar veya `-32768`'in altına düşerse wrap-around (ses/kontrol işaretinde ani işaret değişimi!) yerine `INT16_MAX` / `INT16_MIN`'a kilitlenmelidir.

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`C99`)

```c
#include <limits.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef int16_t q15_t;

#define FIR_MAX_TAPS 64U

typedef struct {
    const q15_t *coeffs;              /* Q1.15 katsayı dizisi (length = num_taps) */
    q15_t        delay[FIR_MAX_TAPS]; /* Dairesel örnek geçmişi */
    size_t       num_taps;
    size_t       head;                /* En yeni örneğin yazıldığı indis */
} FirQ15_t;

static inline q15_t sat_q15_from_q30(int64_t acc_q30) {
    /* En yakın Q15'e simetrik yuvarlama: +0.5 LSB (2^14).
       Negatif değerlerde bölme/yuvarlama tutarlılığı için işaret farkı gözetilir. */
    const int64_t rounded = (acc_q30 >= 0)
                                ? ((acc_q30 + (1LL << 14)) / (1LL << 15))
                                : ((acc_q30 - (1LL << 14)) / (1LL << 15));

    if (rounded > (int64_t)INT16_MAX) {
        return INT16_MAX;
    }
    if (rounded < (int64_t)INT16_MIN) {
        return INT16_MIN;
    }
    return (q15_t)rounded;
}

bool fir_q15_init(FirQ15_t *f, const q15_t *coeffs, size_t num_taps) {
    if ((f == NULL) || (coeffs == NULL) ||
        (num_taps == 0U) || (num_taps > FIR_MAX_TAPS)) {
        return false;
    }
    f->coeffs   = coeffs;
    f->num_taps = num_taps;
    f->head     = 0U;
    for (size_t i = 0U; i < num_taps; ++i) {
        f->delay[i] = 0;
    }
    return true;
}

q15_t fir_q15_step(FirQ15_t *f, q15_t x_in) {
    /* Yeni örneği dairesel tampona yaz */
    f->delay[f->head] = x_in;

    int64_t acc = 0; /* Q33.30 geniş akümülatör: 64+ tap'ta bile taşmaz */
    size_t idx  = f->head;

    for (size_t k = 0U; k < f->num_taps; ++k) {
        acc += (int64_t)f->coeffs[k] * (int64_t)f->delay[idx];

        /* Geriye doğru dairesel indeksleme (mod % kullanmadan) */
        idx = (idx == 0U) ? (f->num_taps - 1U) : (idx - 1U);
    }

    /* Bir sonraki adım için head'i ilerlet */
    f->head = (f->head + 1U >= f->num_taps) ? 0U : (f->head + 1U);

    return sat_q15_from_q30(acc);
}
```

### Karmaşıklık ve Donanım Notları
- **Zaman Karmaşıklığı:** Örnek başına **O(N_taps)** çarpma-toplama (MAC).
- **Bellek Karmaşıklığı:** **O(FIR_MAX_TAPS)**, kaydırma (*memmove*) yok; dairesel tampon `O(1)` güncelleme sağlar.
- **Donanım Gerçeği (Cortex-M4/M7 DSP Uzantısı):** ARM Cortex-M4F/M7'de `SMLAD` (Dual 16-bit MAC) ve `SSAT` (Signed Saturate) tek çevrimlik donanım komutları vardır; `CMSIS-DSP` (`arm_fir_q15`) bu komutları kullanarak aynı döngüyü yaklaşık 2–4 kat hızlandırır. Ancak MISRA-C / saf C taşınabilirliğinde yukarıdaki `int64_t` akümülatör hem UB'sizdir hem de negatif bölmede `>> 15` belirsizliğinden kaçar (derleyici sabit 2'nin kuvvetine bölmeyi tek `ASR`/aritmetik kaydırma sekansına optimize eder).

### Mülakatçının Tuzak Takip Soruları
1. *"Katsayı toplamı $\sum |h[k]| > 1.0$ olan bir yüksek geçiren/bant geçiren süzgeçte katsayıları `Q15`'e nasıl sığdırırsın?"*
   - Katsayıları önce $2^S$ ile ölçekleyip (`Q15` aralığına sığdırıp) çarpım sonunda çıktıyı `15 - S` kadar kaydırarak **Q-format ölçekleme** yapılır (`arm_fir_q15` gibi `postShift` parametresi eklenir).
2. *"Neden IIR yerine FIR seçtin?"*
   - FIR **doğrusal faz (linear phase)** sağlar (radar/sonar darbe şekli bozulmaz), **koşulsuz kararlıdır (unconditionally stable)** ve sabit nokta limit-cycle salınımları üretmez.

</details>

---

## Vaka 4: Bitwise MMIO Register ve Bit Alanı Manipülasyonu (`C`)

**Kulvar:** `C11` · `MMIO` · `Bare-Metal / Driver` · `Undefined Behavior`

### Problem Tanımı
Bir radar/aviyonik kartındaki 32-bit çevre birimi kontrol register'ında (`CTRL_REG`, adres `0x40020000`) ve durum register'ında (`STAT_REG`, adres `0x40020004`) şu bit alanları tanımlıdır:

- `CTRL_REG`:
  - `[2:0]` `MODE` (3 bit, R/W)
  - `[3]` `DMA_EN` (1 bit, R/W)
  - `[31]` `SOFT_RST` (1 bit, R/W)
- `STAT_REG`:
  - `[0]` `RX_RDY` (**W1C — Write 1 to Clear**)
  - `[1]` `OVR_ERR` (**W1C — Write 1 to Clear**)

C `struct` bitfield (`uint32_t mode : 3;`) kullanmadan, **Undefined Behavior (UB) üretmeden**, kesme güvenli (*ISR-safe*) ve taşınabilir bir MMIO sürücü katmanı yaz.

### Kısıtlar ve Sınır Durumları
1. **C Bitfield Yasağı:** `struct { uint32_t mode : 3; }` bellek yerleşimi ve erişim genişliği (derleyicinin 8-bit `LDRB` üretmesi) derleyiciye bağlıdır; bazı çevre birimi bus'ları yalnızca 32-bit erişimde çalışır, aksi halde **BusFault** oluşur.
2. **Signed Shift UB:** `1 << 31` C standardında **Undefined Behavior**'dır (`int` 32-bit ise işaret bitine taşar). Her zaman `UINT32_C(1) << 31` veya `1UL << 31` kullanılmalıdır.
3. **RMW Atomikliği:** Ana thread `CTRL_REG` üzerinde `MODE` alanını değiştirirken aynı anda bir ISR `DMA_EN` bitini değiştirirse klasik Read-Modify-Write (`reg = (reg & ~mask) | val`) yarışı (*race condition*) oluşur.
4. **W1C Tuzağı:** `STAT_REG` üzerindeki `OVR_ERR` bitini temizlemek için **asla** `STAT_REG |= OVR_ERR` yapılmamalıdır!

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`C11`)

```c
#include <stdint.h>

/* Taşınabilir bit maskesi ve alan makroları (tamamı unsigned 32-bit) */
#define BIT32(pos)                 (UINT32_C(1) << (pos))
#define FIELD_MASK32(pos, width)   (((UINT32_C(1) << (width)) - UINT32_C(1)) << (pos))
#define FIELD_PREP32(pos, width, v) \
    ((((uint32_t)(v)) << (pos)) & FIELD_MASK32((pos), (width)))

/* Örnek Register Tanımları */
#define PERIPH_BASE_ADDR   (0x40020000UL)
#define CTRL_REG_ADDR      (PERIPH_BASE_ADDR + 0x00UL)
#define STAT_REG_ADDR      (PERIPH_BASE_ADDR + 0x04UL)

#define CTRL_MODE_POS      (0U)
#define CTRL_MODE_WIDTH    (3U)
#define CTRL_MODE_MASK     FIELD_MASK32(CTRL_MODE_POS, CTRL_MODE_WIDTH)
#define CTRL_DMA_EN        BIT32(3U)
#define CTRL_SOFT_RST      BIT32(31U) /* UB yok: UINT32_C(1) << 31 */

#define STAT_RX_RDY_W1C    BIT32(0U)
#define STAT_OVR_ERR_W1C   BIT32(1U)

/* Hedef mimariye göre gerçek PRIMASK kaydet/geri yükle fonksiyonları */
static inline uint32_t irq_save_disable(void) {
    uint32_t primask = 0U;
    /* ARM Cortex-M örneği:
       __asm__ volatile ("mrs %0, primask\n cpsid i\n" : "=r"(primask) :: "memory"); */
    return primask;
}

static inline void irq_restore(uint32_t primask) {
    (void)primask;
    /* __asm__ volatile ("msr primask, %0\n" :: "r"(primask) : "memory"); */
}

static inline uint32_t mmio_read32(uintptr_t addr) {
    return *(const volatile uint32_t *)addr;
}

static inline void mmio_write32(uintptr_t addr, uint32_t val) {
    *(volatile uint32_t *)addr = val;
}

/* Atomik Read-Modify-Write (ISR-safe) */
void mmio_modify_bits32(uintptr_t addr, uint32_t clear_mask, uint32_t set_mask) {
    const uint32_t key = irq_save_disable();
    uint32_t reg       = mmio_read32(addr);
    reg                = (reg & ~clear_mask) | (set_mask & clear_mask);
    mmio_write32(addr, reg);
    irq_restore(key);
}

/* Kullanım 1: MODE bitlerini (2:0) güvenli şekilde 5 yap ve DMA'yı aç */
void periph_configure_mode(uint8_t mode) {
    const uint32_t clear_mask = CTRL_MODE_MASK | CTRL_DMA_EN;
    const uint32_t set_mask   = FIELD_PREP32(CTRL_MODE_POS, CTRL_MODE_WIDTH, mode) | CTRL_DMA_EN;
    mmio_modify_bits32(CTRL_REG_ADDR, clear_mask, set_mask);
}

/* Kullanım 2: W1C (Write-1-to-Clear) durum bayrağını DOĞRU temizleme */
void periph_clear_overrun_flag(void) {
    /* DOĞRU: Yalnızca temizlemek istediğin bite 1 yaz, diğerlerine 0 yaz.
       YANLIŞ: mmio_modify_bits32(...) veya |= kullanmak diğer aktif W1C
       bayraklarını (ör. RX_RDY) da okuyup geri 1 yazarak SİLER! */
    mmio_write32(STAT_REG_ADDR, STAT_OVR_ERR_W1C);
}
```

### Karmaşıklık ve Donanım Notları
- **Zaman & Bellek:** Her MMIO erişimi deterministik tek bus transferi (`O(1)`).
- **W1C (Write-1-to-Clear) Kritik Dersi:** `STAT_REG |= STAT_OVR_ERR_W1C` yazarsan ve o sırada `RX_RDY` de `1` ise, okuma değeri `0x03` olur ve donanıma `0x03` geri yazılır; böylece **hiç işlemediğin `RX_RDY` kesmesini de sessizce silmiş olursun** (sahada yakalanması en zor hayalet veri kaybı hatalarından biri!).
- **Memory Barrier (`DSB` / `DMB`):** DMA başlatmadan önce tampon belleğe yazdığın descriptor'ların RAM'e ulaştığından emin olmak için MMIO yazımından hemen önce `DMB` (Data Memory Barrier), kesme bayrağı temizledikten sonra ISR'dan çıkmadan önce (`tail-chaining` ile aynı kesmenin tekrar tetiklenmemesi için) `DSB` (Data Synchronization Barrier) gerekir.

### Mülakatçının Tuzak Takip Soruları
1. *"GPIO çıkışı set/reset ederken neden kritik bölge bile açmadan `BSRR` register'ı kullanılır?"*
   - STM32 gibi MCU'larda `BSRR` (*Bit Set/Reset Register*) yalnızca yazılan `1` bitini etkiler (`0` yazılan bitler donanımda yok sayılır). Bu sayede RMW döngüsü olmadan **tek bir `STR` komutuyla donanımsal atomiklik** sağlanır.
2. *"Derleyici `-O3` seviyesinde `*(volatile uint32_t *)addr` okumasını normal RAM yazmasıyla yer değiştirebilir mi?"*
   - İki `volatile` erişimin kendi aralarındaki sırası C standardınca korunur; ancak `volatile` olmayan normal RAM erişimleri (ör. DMA descriptor dizisi) `volatile` yazmanın ötesine yeniden sıralanabilir! Bunun için compiler barrier (`__asm__ volatile ("" ::: "memory")`) ve CPU `DMB` birlikte gerekir.

</details>

---

## Vaka 5: Gürültülü İrtifa/Mesafe Sensörleri İçin 1D Kalman Süzgeci (`Python`)

**Kulvar:** `Python` · `Sensör Füzyonu` · `Otonomi` · `Sayısal Kararlılık`

### Problem Tanımı
Bir İHA üzerinde dikey eksende çalışan gürültülü bir barometre/radar altimetre sensörü (`z_meas`) ile dikey hız kestirimi/kontrol girdisi (`u_vz`, ör. IMU entegrasyonundan veya tahrik modelinden gelen dikey hız) bulunmaktadır. Zaman zaman sensörden multipath veya yansıma kaynaklı **aşırı sıçrama (*outlier / spike*)** ölçümleri gelmektedir.

Sadece standart kütüphane (`math`) kullanarak, **tahmin (*predict*) + ölçüm güncellemesi (*update*) + istatistiksel aykırı değer kapılaması (*Innovation / Mahalanobis Gating*)** içeren bir `KalmanFilter1D` sınıfı yaz.

### Kısıtlar ve Sınır Durumları
1. **Zaman Adımı (`dt <= 0`):** Geçersiz veya sıfır `dt` geldiğinde filtre çökmemeli / `P` negatif olmamalıdır.
2. **Sayısal Kararlılık (Joseph Formu):** Klasik `P = (1 - K) * P` ifadesi uzun çalışma sürelerinde kayan nokta yuvarlama hatalarıyla `P`'nin negatif veya NaN olmasına yol açabilir. 1D için tam **Joseph Formu** `P = (1 - K)^2 * P + K^2 * R` kullanılmalıdır.
3. **Outlier / Jamming Koruması:** İnovasyon $y = z - \hat{x}$ ve inovasyon varyansı $S = P + R$ olmak üzere, $|y| > k \cdot \sqrt{S}$ (ör. $3\sigma$ kapısı) ise ölçüm reddedilmeli ve güncelleme atlanmalıdır; ancak üst üste çok fazla reddedilme olursa sistem gerçek bir irtifa değişimine kilitlenip kalmamalıdır (*gating counter* uyarısı).

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`Python 3`)

```python
import math
from dataclasses import dataclass


@dataclass
class FilterDiagnostics:
    estimate: float
    variance: float
    innovation: float
    kalman_gain: float
    accepted: bool


class KalmanFilter1D:
    """Sayısal kararlı (Joseph formlu) ve innovation-gated 1D Kalman Süzgeci."""

    def __init__(self, initial_x: float, initial_p: float) -> None:
        if initial_p <= 0.0:
            raise ValueError("initial_p pozitif olmalıdır.")
        self.x: float = float(initial_x)
        self.p: float = float(initial_p)
        self.consecutive_rejects: int = 0

    def predict(self, u_vel: float, dt: float, process_var_per_sec: float) -> None:
        """Sabit girişli (hız entegrasyonlu) zaman güncellemesi."""
        if dt <= 0.0:
            return
        if process_var_per_sec < 0.0:
            raise ValueError("process_var_per_sec negatif olamaz.")

        # x_k|k-1 = x_k-1 + u * dt
        self.x += u_vel * dt
        # P_k|k-1 = P_k-1 + Q (Q = sigma_q^2 * dt)
        self.p += process_var_per_sec * dt

    def update(
        self,
        z_meas: float,
        meas_var: float,
        gate_sigma: float = 3.5,
        max_consecutive_rejects: int = 5,
    ) -> FilterDiagnostics:
        """Ölçüm güncellemesi (outlier gating + Joseph kovaryans güncellemesi)."""
        if meas_var <= 0.0 or not math.isfinite(z_meas):
            return FilterDiagnostics(self.x, self.p, 0.0, 0.0, False)

        innovation = z_meas - self.x
        innovation_var = self.p + meas_var  # S = HPH^T + R (burada H = 1)
        innovation_std = math.sqrt(innovation_var)

        # İstatistiksel kapılama (Mahalanobis mesafesi = |y| / sqrt(S))
        # Eğer üst üste çok fazla red varsa sensör gerçek yeni bir basamağa geçmiş olabilir -> kabul et.
        if (
            abs(innovation) > gate_sigma * innovation_std
            and self.consecutive_rejects < max_consecutive_rejects
        ):
            self.consecutive_rejects += 1
            return FilterDiagnostics(self.x, self.p, innovation, 0.0, False)

        self.consecutive_rejects = 0

        # Kalman Kazancı: K = P / (P + R)
        k_gain = self.p / innovation_var

        # Durum güncellemesi: x = x + K * y
        self.x += k_gain * innovation

        # Joseph formu (her zaman >= 0 garantili): P = (1 - K)^2 * P + K^2 * R
        one_minus_k = 1.0 - k_gain
        self.p = (one_minus_k * one_minus_k * self.p) + (k_gain * k_gain * meas_var)

        return FilterDiagnostics(self.x, self.p, innovation, k_gain, True)


if __name__ == "__main__":
    kf = KalmanFilter1D(initial_x=100.0, initial_p=4.0)
    # Örnek senaryo: 50 Hz (dt=0.02 s), 1.0 m/s tırmanış, ortada sahte +50m multipath spike
    measurements = [100.1, 100.05, 100.08, 150.0, 100.12, 100.15]
    for idx, z in enumerate(measurements):
        kf.predict(u_vel=1.0, dt=0.02, process_var_per_sec=0.5)
        diag = kf.update(z_meas=z, meas_var=0.25)
        print(f"step={idx} z={z:6.2f} est={diag.estimate:6.2f} std={math.sqrt(diag.variance):.3f} accepted={diag.accepted}")
```

### Karmaşıklık ve Donanım Notları
- **Zaman & Bellek:** Adım başına **O(1)** skaler aritmetik; sıfır matris inversiyonu. C/C++ tarafına doğrudan `float`/`double` ile birebir çevrilip STM32 üzerinde < 1 µs'de koşabilir.
- **`max_consecutive_rejects` Neden Şart?** İHA aniden bir binanın veya yamacın üzerinden geçtiğinde radar altimetre gerçek irtifa basamağı (*step change*) görür. Eğer kapılama sonsuza kadar reddederse filtre sonsuza kadar eski irtifada kör kalır (*filter divergence*)!

### Mülakatçının Tuzak Takip Soruları
1. *"Bunu `[irtifa, dikey_hız]` şeklinde 2-durumlu (*Constant Velocity*) hale getirsen `F` ve `Q` matrisleri ne olurdu?"*
   - Durum vektörü $\mathbf{x} = [z, v_z]^T$, geçiş matrisi $F = \begin{bmatrix} 1 & \Delta t \\ 0 & 1 \end{bmatrix}$ ve sürekli beyaz ivme gürültüsü altında süreç kovaryansı $Q = \sigma_a^2 \begin{bmatrix} \Delta t^4/4 & \Delta t^3/2 \\ \Delta t^3/2 & \Delta t^2 \end{bmatrix}$ olur.
2. *"Barometre 50 Hz, LiDAR 20 Hz ve farklı gecikmelerle (out-of-sequence) geliyorsa ne yaparsın?"*
   - Her sensör kendi ölçüm varyansı ($R_{\text{baro}}, R_{\text{lidar}}$) ile asenkron `update` çağırır. Gecikmeli paketler (*Out-of-Sequence Measurements*) için son $N$ adımın durum/ölçüm geçmişi tutulup ölçümün gerçek zaman damgasından itibaren yeniden ileri oynatılır (*re-propagation*).

</details>

---

## Vaka 6: 1D CA-CFAR Radar Target Detector (`Python` / `NumPy`)

**Kulvar:** `Radar & Elektronik Harp` · `DSP` · `Python / NumPy`

### Problem Tanımı
Bir darbe-Doppler veya FMCW radar alıcısından çıkan 1 boyutlu menzil güç profili (*range power profile*, lineer ölçekte $x[n] = |s[n]|^2 \ge 0$) üzerinde sabit yanlış alarm olasılığı ($P_{\text{fa}}$) sağlayacak **1D CA-CFAR (Cell-Averaging Constant False Alarm Rate)** hedef tespit fonksiyonu yaz.

### Kısıtlar ve Sınır Durumları
1. **Koruma Hücreleri (`num_guard`):** Test edilen hücrenin (**CUT — Cell Under Test**) hemen sağındaki ve solundaki `num_guard` hücre eğitim ortalamasına **katılmamalıdır** (hedef enerjisi yan hücrelere sızıp gürültü tabanını şişirir ve hedef kendi kendini maskeler — *self-masking*).
2. **Eğitim Hücreleri (`num_train`):** Her iki tarafta `num_train` adet eğitim hücresi kullanılır.
3. **Eşik Çarpanı ($\alpha$):** Lineer güç profilinde (karmaşık Gauss gürültüsü $\to$ üstel güç dağılımı) $N_{\text{eff}}$ bağımsız eğitim hücresi için:
   $$\alpha = N_{\text{eff}} \cdot \left(P_{\text{fa}}^{-1 / N_{\text{eff}}} - 1\right)$$
4. **Sınır Hücreleri (Kenar Yönetimi):** Dizinin ilk ve son hücrelerinde tam pencere sığmaz. **Zero-padding (sıfır doldurma) kesinlikle yasaktır!** Sıfır doldurma kenarlarda ortalama gücü yapay olarak düşürür ve sahte hedef patlamasına yol açar. Bunun yerine yalnızca dizi sınırları içinde kalan **mevcut eğitim hücreleri** toplanmalı ve $\alpha$ değeri o hücredeki gerçek $N_{\text{eff}}$ sayısına göre hesaplanmalıdır.

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`Python / NumPy`)

```python
import numpy as np


def ca_cfar_1d(
    power_profile: np.ndarray,
    num_train: int,
    num_guard: int,
    p_fa: float,
) -> tuple[np.ndarray, np.ndarray]:
    """
    1D Cell-Averaging CFAR dedektörü (lineer güç profili üzerinde).

    Döner:
        detections: bool dizisi (True -> hedef tespit edildi)
        thresholds: float64 dizisi (her menzil hücresi için adaptif eşik)
    """
    power = np.asarray(power_profile, dtype=np.float64)
    if power.ndim != 1 or power.size == 0:
        raise ValueError("power_profile boş olmayan 1D bir dizi olmalıdır.")
    if num_train <= 0 or num_guard < 0:
        raise ValueError("num_train > 0 ve num_guard >= 0 olmalıdır.")
    if not (0.0 < p_fa < 1.0):
        raise ValueError("p_fa (0, 1) aralığında olmalıdır.")

    n_cells = power.size
    # O(N) pencere toplamları için prefix-sum (kümülatif toplam) dizisi
    prefix = np.concatenate(([0.0], np.cumsum(power)))

    thresholds = np.empty(n_cells, dtype=np.float64)
    detections = np.zeros(n_cells, dtype=bool)

    for i in range(n_cells):
        # Sol (leading) eğitim penceresi: [left_start, left_end)
        left_end = max(0, i - num_guard)
        left_start = max(0, left_end - num_train)
        left_count = left_end - left_start
        left_sum = prefix[left_end] - prefix[left_start]

        # Sağ (lagging) eğitim penceresi: [right_start, right_end)
        right_start = min(n_cells, i + num_guard + 1)
        right_end = min(n_cells, right_start + num_train)
        right_count = right_end - right_start
        right_sum = prefix[right_end] - prefix[right_start]

        n_eff = left_count + right_count
        if n_eff == 0:
            thresholds[i] = np.inf
            continue

        noise_est = (left_sum + right_sum) / float(n_eff)
        alpha = float(n_eff) * (p_fa ** (-1.0 / float(n_eff)) - 1.0)
        thresholds[i] = alpha * noise_est
        detections[i] = power[i] > thresholds[i]

    return detections, thresholds


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    # Karmaşık Gauss gürültüsü -> birim ortalama üstel güç dağılımı
    noise = 0.5 * (rng.normal(size=256) ** 2 + rng.normal(size=256) ** 2)
    noise[40] = 25.0   # Güçlü hedef
    noise[250] = 18.0  # Kenara yakın hedef
    det, thr = ca_cfar_1d(noise, num_train=12, num_guard=3, p_fa=1e-4)
    print("Tespit edilen menzil hücreleri:", np.flatnonzero(det).tolist())
```

### Karmaşıklık ve Donanım Notları
- **Zaman Karmaşıklığı:** *Prefix-sum* (kümülatif toplam) kullanıldığı için pencere genişliğinden bağımsız **O(N)**; saf iç içe döngüyle `O(N * num_train)` yerine 10–50 kat daha hızlıdır. (İsteğe bağlı olarak iç bölgede `np.convolve` ile tamamen vektörleştirilebilir.)
- **dB vs. Lineer Ölçek Tuzağı:** Eğer giriş dizisi dB (`10 * log10(...)`) cinsindense önce $10^{\text{dB}/10}$ ile lineer güce çevrilmelidir; logaritmik uzayda aritmetik ortalama geometrik ortalamaya dönüşür ve $\alpha$ formülü tamamen değişir!

### Mülakatçının Tuzak Takip Soruları
1. *"Biri çok güçlü iki hedef birbirine çok yakınsa (veya deniz/kara clutter sınırı varsa) CA-CFAR neden körleşir?"*
   - Güçlü hedefin enerjisi veya yüksek clutter bölgesi eğitim hücrelerinin ortalamasını aşırı yükseltir ve yanındaki zayıf hedef eşiğin altında kalır (**target masking**). Çözüm: **OS-CFAR (Ordered-Statistic CFAR)** ile eğitim hücrelerini sıralayıp ör. %75'lik sıra istatistiğini seçmek veya clutter kenarlarında **GO-CFAR (Greatest-Of)** / **SO-CFAR (Smallest-Of)** kullanmaktır.
2. *"Tek bir büyük hedef 3–4 ardışık menzil hücresinde eşiği geçtiyse bunu 4 ayrı hedef olarak mı raporlarsın?"*
   - Hayır; tespit sonrası **1D/2D Non-Maximum Suppression (NMS)** veya bağlı bileşen kümeleme (*clustering*) uygulanarak yalnızca yerel tepe noktası (ve parabolik interpolasyonla alt-hücre menzili) çıkarılır.

</details>

---

## Vaka 7: ROS2 Heartbeat Watchdog ve Failsafe Düğüm İskeleti (`C++20` `rclcpp`)

**Kulvar:** `ROS2` · `C++20` · `Otonomi & Emniyet` · `QoS`

### Problem Tanımı
Bir insansız platformun yüksek seviye görev bilgisayarı (ör. Jetson üzerinde çalışan rota planlayıcı / görüntü işleme düğümü), belirli frekansta (`/planner/heartbeat`) yaşam sinyali yayınlamaktadır. Görev bilgisayarı donduğunda, OOM (*Out-of-Memory*) ile öldüğünde veya DDS ağı koptuğunda araç son hız komutuyla ilerlemeye devam etmemelidir.

C++20 ve `rclcpp` kullanarak; heartbeat mesajlarını izleyen, zaman aşımında deterministik olarak `FAILSAFE` durumuna geçip sıfır hız / güvenli durum komutu basan bir **Watchdog & Failsafe** düğümü iskeleti yaz.

### Kısıtlar ve Sınır Durumları
1. **Saat Kaynağı Tuzağı:** `this->now()` varsayılan olarak `ROS_TIME` kullanır; `/clock` yayını durduğunda veya NTP saat sıçraması olduğunda süre hesabı bozulur! Watchdog zaman aşımı mutlaka **monotonik saat (`RCL_STEADY_TIME` veya `std::chrono::steady_clock`)** ile ölçülmelidir.
2. **Başlangıç Toleransı (`INIT` Durumu):** Düğüm açıldığı milisaniyede henüz ilk heartbeat gelmeden sahte `FAILSAFE` üretmemelidir (ancak ilk heartbeat hiç gelmezse `startup_grace_ms` sonunda alarm vermelidir).
3. **Histerezisli Toparlanma (*Recovery Debounce*):** `FAILSAFE` moduna düştükten sonra tek bir tesadüfi paket geldi diye anında `ACTIVE` moduna geçilmemelidir; arka arkaya `recovery_count` adet sağlıklı heartbeat gelmelidir (veya manuel servis onayı istenmelidir).
4. **QoS Uyumsuzluğu:** Yayıncı `BestEffort` iken abone `Reliable` olursa ROS2'de hiç mesaj alınmaz! Watchdog tarafında `BestEffort` + `KeepLast(1)` (veya yayıncıyla uyumlu QoS) ve callback'ler arası yarışsız zamanlayıcı seçilmelidir.

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`C++20 / rclcpp`)

```cpp
#include <chrono>
#include <cstdint>
#include <memory>

#include <geometry_msgs/msg/twist.hpp>
#include <rclcpp/rclcpp.hpp>
#include <std_msgs/msg/header.hpp>
#include <std_msgs/msg/uint8.hpp>

using namespace std::chrono_literals;

enum class SystemState : uint8_t {
    INIT     = 0U,
    ACTIVE   = 1U,
    FAILSAFE = 2U
};

class HeartbeatWatchdogNode : public rclcpp::Node {
public:
    HeartbeatWatchdogNode()
        : Node("heartbeat_watchdog_node"),
          steady_clock_(RCL_STEADY_TIME),
          start_time_(steady_clock_.now()),
          last_heartbeat_(start_time_) {
        // Parametreler
        timeout_ns_ = this->declare_parameter<int64_t>("timeout_ms", 250) * 1'000'000LL;
        startup_grace_ns_ = this->declare_parameter<int64_t>("startup_grace_ms", 2000) * 1'000'000LL;
        recovery_threshold_ = static_cast<uint32_t>(
            this->declare_parameter<int64_t>("recovery_count", 5));

        // SensorDataQoS (BestEffort, KeepLast(5)): Hem Reliable hem BestEffort
        // yayıncılardan mesaj alabilir (ROS2 DDS uyumluluk kuralı).
        auto hb_qos = rclcpp::SensorDataQoS().keep_last(1);
        hb_sub_ = this->create_subscription<std_msgs::msg::Header>(
            "/planner/heartbeat",
            hb_qos,
            [this](const std_msgs::msg::Header::SharedPtr msg) {
                this->on_heartbeat(msg);
            });

        // Komut & Durum yayıncıları: güvenli durum mesajı güvenilir iletilmeli
        safe_cmd_pub_ = this->create_publisher<geometry_msgs::msg::Twist>(
            "/cmd_vel_failsafe", rclcpp::QoS(1).reliable());
        state_pub_ = this->create_publisher<std_msgs::msg::UInt8>(
            "/watchdog/state", rclcpp::QoS(1).reliable().transient_local());

        // 20 ms (50 Hz) deterministik kontrol döngüsü
        timer_ = this->create_wall_timer(20ms, [this]() { this->on_timer(); });
        publish_state();
    }

private:
    void on_heartbeat(const std_msgs::msg::Header::SharedPtr /*msg*/) {
        // Zaman damgasını mesajın kendi header'ından değil, yerel monotonik saatten al!
        last_heartbeat_ = steady_clock_.now();
        has_received_hb_ = true;

        if (state_ == SystemState::INIT) {
            transition_to(SystemState::ACTIVE, "İlk heartbeat alındı");
        } else if (state_ == SystemState::FAILSAFE) {
            healthy_streak_++;
            if (healthy_streak_ >= recovery_threshold_) {
                healthy_streak_ = 0U;
                transition_to(SystemState::ACTIVE, "Histerezis eşiği aşıldı, toparlanma tamam");
            }
        }
    }

    void on_timer() {
        const rclcpp::Time now = steady_clock_.now();

        if (state_ == SystemState::INIT) {
            if (!has_received_hb_ && (now - start_time_).nanoseconds() > startup_grace_ns_) {
                transition_to(SystemState::FAILSAFE, "Başlangıç süresi içinde heartbeat gelmedi");
            }
            return;
        }

        if (state_ == SystemState::ACTIVE) {
            const int64_t elapsed_ns = (now - last_heartbeat_).nanoseconds();
            if (elapsed_ns > timeout_ns_) {
                healthy_streak_ = 0U;
                transition_to(SystemState::FAILSAFE, "Heartbeat zaman aşımı!");
            }
        }

        if (state_ == SystemState::FAILSAFE) {
            // Failsafe durumundayken sıfır hız / güvenli komut sürekli periyodik basılır
            geometry_msgs::msg::Twist zero_cmd;
            safe_cmd_pub_->publish(zero_cmd);
        }
    }

    void transition_to(SystemState next, const char* reason) {
        if (state_ == next) {
            return;
        }
        state_ = next;
        RCLCPP_WARN(this->get_logger(), "Durum geçişi -> %u (%s)",
                    static_cast<unsigned>(state_), reason);
        publish_state();
    }

    void publish_state() {
        std_msgs::msg::UInt8 msg;
        msg.data = static_cast<uint8_t>(state_);
        state_pub_->publish(msg);
    }

    rclcpp::Clock steady_clock_;
    rclcpp::Time start_time_;
    rclcpp::Time last_heartbeat_;
    int64_t timeout_ns_{0};
    int64_t startup_grace_ns_{0};
    uint32_t recovery_threshold_{5U};
    uint32_t healthy_streak_{0U};
    bool has_received_hb_{false};
    SystemState state_{SystemState::INIT};

    rclcpp::Subscription<std_msgs::msg::Header>::SharedPtr hb_sub_;
    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr safe_cmd_pub_;
    rclcpp::Publisher<std_msgs::msg::UInt8>::SharedPtr state_pub_;
    rclcpp::TimerBase::SharedPtr timer_;
};
```

### Karmaşıklık ve Donanım Notları
- **Tek Thread Executor vs. MultiThreadedExecutor:** Standart `SingleThreadedExecutor` içinde `on_heartbeat` ve `on_timer` aynı thread'de sırayla çalışır; ek `std::mutex` gerekmez. Eğer `MultiThreadedExecutor` kullanılacaksa `last_heartbeat_` ve `state_` mutlaka atomik/kilitli korunmalıdır.
- **Yayın (*Transient Local*):** `/watchdog/state` yayıncısında `.transient_local()` kullanılması, sisteme sonradan bağlanan bir telemetry/UI düğümünün en son `FAILSAFE` durumunu anında görmesini sağlar.

### Mülakatçının Tuzak Takip Soruları
1. *"Bu Watchdog düğümünün kendisi (veya tüm Linux bilgisayarı) kernel panic ile donarsa aracı kim kurtarır?"*
   - Yüksek seviye Linux/ROS2 bilgisayarı **asla** tek başına emniyet kritik değildir (*Mixed-Criticality Architecture*). Gerçek failsafe son halkası, alt seviye RTOS uçuş/hareket kontrolcüsünde (Pixhawk/STM32) ve donanımsal **Hardware Watchdog Timer (IWDG/WWDG)** üzerindedir; Linux donduğunda motor sürücü doğrudan güvenli konuma çekilir.
2. *"Neden mesajın içindeki `msg->header.stamp` yerine yerel `steady_clock_.now()` kullandın?"*
   - Gönderici ile alıcı bilgisayar arasında saat senkronizasyonu (PTP/NTP) kaymış olabilir veya gönderici düğüm eski bir zaman damgasını tekrar gönderiyor olabilir; biz *"mesaj ne zaman üretildi?"* kadar *"hat üzerinden taze paket fiziksel olarak şimdi ulaştı mı?"* sorusunu da denetliyoruz (ayrıca tekrarlanan sabit `stamp` donmasını yakalamak için bir önceki `seq`/`stamp` ile değişim kontrolü eklenir).

</details>

---

## Vaka 8: Glitch-Free Tetikleme Senkronizörü ve Yükselen Kenar Algılayıcı (`Verilog`)

**Kulvar:** `FPGA / ASIC` · `CDC (Clock Domain Crossing)` · `Verilog-2001`

### Problem Tanımı
FPGA'ya dış dünyadan (ör. mekanik buton, optik sensör veya farklı bir saat bölgesindeki harici tetikleme hattından) `async_trig_in` adında asenkron ve gürültülü (*glitchy*) bir sinyal girmektedir.

Sistem saatine (`clk`, ör. 100 MHz) göre çalışan, **metastabilite korumalı (2-FF CDC)**, gürültü darbelerini süzen (**debounce sayacı**) ve kararlı yükselen kenar algılandığında **tam 1 saat çevrimi süren glitch'siz bir `trig_pulse_out` darbesi** üreten sentezlenebilir bir `Verilog-2001` modülü yaz.

### Kısıtlar ve Sınır Durumları
1. **Metastabilite Koruması:** Asenkron giriş doğrudan kombinasyonel mantığa veya sayaca sokulmamalı; en az **2 ardışık Flip-Flop** üzerinden geçirilmelidir. Sentez aracının (Vivado/Quartus) bu FF'leri fiziksel olarak uzaklaştırmaması için `(* ASYNC_REG = "TRUE" *)` niteliği eklenmelidir.
2. **Sıfır Glitch Çıkış:** `trig_pulse_out` doğrudan kombinasyonel `stable_q & ~async_in` olmamalı, **kayıtlı (registered) FF çıkışı** olarak üretilmelidir.
3. **Parametrik Debounce:** `DEBOUNCE_CYCLES` parametresi `0` veya `1` verildiğinde `$clog2` bit genişliği `0` bit olmamalı (sentez hatası/uyarısı önlenmeli).
4. **Reset:** Senkron aktif-düşük (`rst_n`) sıfırlama ile başlangıçta sahte darbe oluşmamalıdır.

<details>
<summary><strong>Çözümü ve Analizi Gör</strong></summary>

### Referans İmplementasyon (`Verilog-2001`)

```verilog
`timescale 1ns / 1ps

module trigger_sync_debounce #(
    parameter integer DEBOUNCE_CYCLES = 1000  // Örn: 100 MHz'de 10 us filtreleme
) (
    input  wire clk,
    input  wire rst_n,          // Aktif-düşük senkron reset
    input  wire async_trig_in,  // Harici asenkron ve gürültülü giriş
    output reg  stable_level,   // Debounce edilmiş kararlı seviye
    output reg  trig_pulse_out  // Kararlı yükselen kenarda tam 1 clk darbesi
);

    // DEBOUNCE_CYCLES <= 1 olsa bile en az 1 bitlik sayaç genişliği garantisi
    localparam integer CNT_W = (DEBOUNCE_CYCLES > 1) ? $clog2(DEBOUNCE_CYCLES) : 1;
    localparam [CNT_W-1:0] DEB_MAX = DEBOUNCE_CYCLES - 1;

    // 2-FF CDC Senkronizörü: Vivado/Quartus'ta aynı slice/yakın yerleşim için ASYNC_REG
    (* ASYNC_REG = "TRUE" *) reg sync_ff1;
    (* ASYNC_REG = "TRUE" *) reg sync_ff2;

    reg [CNT_W-1:0] deb_cnt;
    reg             stable_d1;

    always @(posedge clk) begin
        if (!rst_n) begin
            sync_ff1       <= 1'b0;
            sync_ff2       <= 1'b0;
            deb_cnt        <= {CNT_W{1'b0}};
            stable_level   <= 1'b0;
            stable_d1      <= 1'b0;
            trig_pulse_out <= 1'b0;
        end else begin
            // 1. Aşama: 2-FF Metastabilite Senkronizasyonu
            sync_ff1 <= async_trig_in;
            sync_ff2 <= sync_ff1;

            // 2. Aşama: Glitch / Debounce Filtresi
            if (DEBOUNCE_CYCLES <= 1) begin
                stable_level <= sync_ff2;
            end else if (sync_ff2 == stable_level) begin
                // Giriş mevcut kararlı durumla aynı -> sayacı sıfırla
                deb_cnt <= {CNT_W{1'b0}};
            end else begin
                // Farklı seviye kesintisiz DEBOUNCE_CYCLES kadar sürerse kabul et
                if (deb_cnt == DEB_MAX) begin
                    stable_level <= sync_ff2;
                    deb_cnt      <= {CNT_W{1'b0}};
                end else begin
                    deb_cnt <= deb_cnt + {{(CNT_W-1){1'b0}}, 1'b1};
                end
            end

            // 3. Aşama: Kayıtlı (Glitch-Free) Yükselen Kenar Algılama
            stable_d1      <= stable_level;
            trig_pulse_out <= stable_level & ~stable_d1;
        end
    end

endmodule
```

### Karmaşıklık ve Donanım Notları
- **Kaynak Kullanımı:** 4 adet kontrol FF'i + `ceil(log2(DEBOUNCE_CYCLES))` bitlik tek sayaç (100 MHz'de 10 ms için 20-bit sayaç $\approx 20$ FF + ~10 LUT).
- **Gecikme (*Latency*):** `2` saat çevrimi (CDC) + `DEBOUNCE_CYCLES` + `1` saat çevrimi (kenar FF).
- **Xilinx/Vivado Timing Kısıtı (.xdc):** Sentetik CDC yolu üzerinde sahte timing ihlali almamak için `set_false_path -to [get_cells -hier -filter {NAME =~ *sync_ff1_reg}]` (veya `set_max_delay -datapath_only`) tanımlanmalıdır; **ancak** `sync_ff1 -> sync_ff2` arasına asla `false_path` konmamalıdır — MTBF formülündeki çözülme süresi bu yolun gecikmesine bağlıdır!

### Mülakatçının Tuzak Takip Soruları
1. *"Giriş sinyali hızlı bir başka saat bölgesinden (ör. 250 MHz) gelen **tek saat çevrimlik (4 ns)** bir darbe olsaydı ve hedef saat 100 MHz (10 ns) olsaydı bu 2-FF senkronizör ne yapardı?"*
   - Darbeyi **kaçırabilir!** 2-FF senkronizörü yalnızca hedef saat periyodunun en az ~1.5–2 katı uzunluktaki sinyallerde çalışır. Hızlıdan yavaşa tek çevrimlik darbe aktarımı için **Toggle Synchronizer** (darbe geldiğinde bir T-FF'i çevir, hedef saatte 2-FF geçirip XOR ile kenar çıkar) veya **Req/Ack Handshake** gerekir.
2. *"Neden tek bit yerine çok bitli (ör. 16-bit sayaç) bir veriyolunu 2-FF ile geçiremeyiz?"*
   - Her bitin yönlendirme (*routing*) gecikmesi farklıdır (*skew*). Tam geçiş anında bazı bitler eski, bazıları yeni değerden yakalanır ve arada **saçma ara değerler** (*data incoherency*) oluşur. Çok bitli CDC için **Gray-code + Async FIFO** veya **Handshake + Enable** kullanılır.

</details>

---

## 🎯 Canlı Kodlama Sonrası Öz Değerlendirme Matrisi

Her vakayı çözdükten sonra kodunu şu 5 savunma mühendisliği kriterinden geçir:

- [ ] **Sıfır Dinamik Bellek (*Static Allocation*):** Gömülü/RTOS vakalarında (Vaka 1–4) `malloc`/`new`/`std::vector` yok mu?
- [ ] **Taşma ve UB Koruması:** İşaretli taşma, hizasız erişim, işaretli bit kaydırma (`1 << 31`) ve `P < 0` sayısal sürüklenme ihtimali kapatıldı mı?
- [ ] **Kenar Durumları (*Edge Cases*):** Boş girdi, aşırı uzunluk (`LEN > MAX`), sıfır bölme, kenar pikseller/hücreler ve başlangıç gecikmeleri test edildi mi?
- [ ] **Donanım & Bellek Modeli:** Cache line (false sharing), memory barrier (`acquire`/`release`), W1C register davranışı ve CDC/MTBF gereksinimleri doğru kuruldu mu?
- [ ] **Arıza Kurtarma (*Fail-Safe*):** Bir sensör koptuğunda, CRC bozulduğunda veya düğüm donduğunda sistem güvenli moda geçip kontrollü toparlanabiliyor mu?

---

<p align="center">
  <a href="../../README.md">🏠 Ana Sayfa</a> •
  <a href="teknik-mulakat-soru-bankasi.md">⚔️ Teknik Mülakat Soru Bankası (27 Soru)</a> •
  <a href="../rehber/acik-kaynak-proje-fikirleri.md">💡 Açık Kaynak Proje Fikirleri</a> •
  <a href="../rehber/teknik-yol-haritasi.md">🗺️ Teknik Yol Haritası</a>
</p>
