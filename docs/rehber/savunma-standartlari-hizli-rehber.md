# 🛡️ Savunma ve Havacılık Standartları Hızlı Rehberi

Savunma sanayiine geçerken mühendislerin en çok gözünü korkutan kelimeler **DO-178C, DO-254, MIL-STD-810, MIL-STD-461, MISRA-C, STANAG, AS9100** gibi kısaltmalardır. Dışarıdan bakıldığında sonsuz bürokrasi ve PDF yığını gibi görünürler.

Oysa sahadaki gerçek basittir: **Bu standartların her biri, geçmişte yanmış bir kartın, düşmüş bir uçağın, kitlenmiş bir veriyolunun veya testte çökmüş bir kodun dersidir.**

Teknokent alt yüklenicilerinde senden tüm standardı ezberlemen beklenmez; ama **"Bu standart kodda, PCB layout'unda ve test masasında somut olarak neyi değiştirir?"** sorusuna net cevap verebilmen, seni diğer adayların önüne geçirir.

> [!TIP]
> **Alt Yüklenici Gerçeği (Tailoring):** Büyük ana yüklenicilerde süreç ayrı kalite/sertifikasyon ekipleri tarafından ağır dokümantasyonla yürütülürken, 30–150 kişilik Teknokent alt yüklenicilerinde standartlar projeye göre **uyarlanır (tailoring)**. Aynı mühendisin hem kodu yazıp hem de MISRA/izlenebilirlik/EMI hijyenini baştan gözetmesi beklenir.

---

## 📊 Hızlı Karşılaştırma Tablosu

| Standart | Alan / Kapsam | Kimi Doğrudan Etkiler? | Kodda / Donanımda Temel Kural | En Sık Görülen Platform |
| :--- | :--- | :--- | :--- | :--- |
| **DO-178C** | Uçuş / Aviyonik Yazılım Güvencesi | Gömülü & Aviyonik Yazılım, Doğrulama | Gereksinim ↔ kod ↔ test izlenebilirliği, ölü kod yasağı, DAL'a göre kapsama (MC/DC) | İnsanlı hava araçları, büyük İHA'lar, uçuş bilgisayarı |
| **DO-254** | Havacılık Sayısal Donanım Güvencesi | FPGA / ASIC / Sayısal Tasarım | Deterministik FSM, CDC güvenliği, RTL kapsama + HIL/donanım doğrulaması | Görev bilgisayarı FPGA, motor/aktüatör kontrol kartları |
| **MISRA-C:2012/2023** | Güvenlik Kritik Gömülü C (ve C++) | Tüm Gömülü Yazılım Mühendisleri | Dinamik bellek (`malloc`) yok, örtük dönüşüm yok, sınırlandırılmış döngüler | Aviyonik, otomotiv, İHA/İDA/İKA kontrolcüleri |
| **MIL-STD-810** | Çevresel Koşullar ve Dayanım Testleri | Mekanik, PCB Tasarım, Donanım, Test | Şok/titreşimde kopmayan bileşen (staking/underfill), geniş sıcaklık, sızdırmazlık | Sahada çalışan her kara/deniz/hava platformu |
| **MIL-STD-461** | Elektromanyetik Girişim / Uyumluluk (EMI/EMC) | PCB Layout, Kablaj, Güç & RF | Kesintisiz ground plane, konnektörde pi-filtre/TVS, 360° ekranlama | Radar, EH, araç içi elektronik, yoğun RF kutuları |
| **MIL-STD-1553B** | Çift Yedekli Deterministik Aviyonik Veriyolu | Aviyonik Yazılım, FPGA, Donanım | 1 Mbps Manchester II, BC/RT/BM mimarisi, deterministik zaman çizelgesi | Savaş uçakları, helikopterler, mühimmat/pod arayüzleri |
| **ARINC 429** | Noktadan Çok Noktaya Aviyonik Veriyolu | Aviyonik Yazılım, FPGA, Donanım | Tek yönlü (simplex) 32-bit paket, sabit etiket (octal label) + parity | Sivil/askeri nakliye uçakları, helikopterler, seyrüsefer |
| **STANAG 4586 / 4569 / 4671** | NATO İHA Birlikte Çalışabilirlik, Zırh & Uçuşa Elverişlilik | Otonomi/GCS, Mekanik/Yapısal, Sistem | VSM/LOI protokol soyutlama (4586), balistik/mayın şok dayanımı (4569), İHA emniyeti (4671) | Taktik İHA yer istasyonları, zırhlı araçlar |
| **AS9100** | Havacılık, Uzay ve Savunma Kalite Yönetimi | Tüm Ekip (Özellikle Konfigürasyon, Üretim, Test) | Sürüm/konfigürasyon kilidi, sahte parça (counterfeit) önleme, FOD kontrolü | TUSAŞ/TEI/ASELSAN tedarik zincirindeki her firma |
| **ECSS** | Avrupa Uzay Standardizasyonu (Yazılım, Donanım, Kalite) | Uydu / Uzay Yazılım, FPGA, Güç, Test | FDIR, EDAC/ECC bellek koruması, vakumda ısıl yol (TVAC), outgassing sınırı | Küp uydular, gözlem/haberleşme uyduları, fırlatıcılar |

```mermaid
flowchart TB
    SYS["Platform / Sistem Mühendisliği<br/>(STANAG 4586 · 4569 · 4671 · AS9100 · ECSS-M)"]
    SW["Uçuş & Görev Yazılımı<br/>(DO-178C · MISRA-C:2012/2023 · ECSS-E-ST-40C)"]
    HW["FPGA / ASIC & Sayısal Mantık<br/>(DO-254 · ECSS-Q-ST-60)"]
    BUS["Aviyonik Haberleşme Omurgası<br/>(MIL-STD-1553B · ARINC 429)"]
    ENV["PCB, Kutu, Kablaj & Saha Testi<br/>(MIL-STD-461 EMI/EMC · MIL-STD-810 Çevresel · ECSS-Q-ST-70)"]

    SYS --> SW
    SYS --> HW
    SW <--> BUS
    HW <--> BUS
    SW --> ENV
    HW --> ENV
```

---

## 1. DO-178C — Havacılık Yazılım Güvencesi

Sivil ve askeri hava araçlarında çalışan yazılımın "hata yaptığında ne olacağına" göre doğrulama derinliğini belirleyen temel standarttır.

### DAL (Design Assurance Level) Seviyeleri

| Seviye | Arıza Etkisi (Failure Condition) | Kod Kapsama (Coverage) Zorunluluğu | Tipik Örnek |
| :---: | :--- | :--- | :--- |
| **DAL A** | **Catastrophic** (Uçak kaybı / can kaybı) | Statement + Decision + **MC/DC** | Birincil uçuş kontrol (FBW), FADEC motor kontrol |
| **DAL B** | **Hazardous** (Ağır yaralanma / ciddi sistem kaybı) | Statement + **Decision (Branch)** | Otopilot güdüm, fren/iniş takımı kontrol |
| **DAL C** | **Major** (Pilot iş yükü artışı / görev iptali) | **Statement** | Taktik ekran, haberleşme/radyo yönetimi |
| **DAL D** | **Minor** (Küçük operasyonel rahatsızlık) | Gereksinim bazlı test (yapısal kapsama yok) | Bakım log arayüzü |
| **DAL E** | **No Effect** (Uçuş emniyetine etkisi yok) | DO-178C kapsamı dışında | Kabin içi eğlence / görev sonrası yer analizi |

### Kodda / PCB'de / Testte Ne Demek?
- **Çift Yönlü İzlenebilirlik (Bidirectional Traceability):** Kodda yazdığın her fonksiyonun bir **LLR (Low-Level Requirement)** ve **HLR (High-Level Requirement)** ID'sine bağlı olması gerekir. *"İleride lazım olur"* diye eklenen, gereksinimi olmayan tek bir yardımcı fonksiyon bile **Unintended / Dead Code** sayılır ve denetimden kalır.
- **MC/DC (Modified Condition/Decision Coverage):** DAL A'da `if (A && B)` gibi bir koşul için sadece `true/true` ve `false/false` test etmek yetmez. **Her bir alt koşulun (`A` ve `B`), diğerini sabit tutarak kararın sonucunu tek başına değiştirebildiğini** kanıtlayan test vektörleri gerekir (ör. `(T,T) -> T`, `(F,T) -> F`, `(T,F) -> F`).
- **Determinizm ve Kısıtlı Dil Alt Kümesi:** Derleme sonrası üretilen nesne kodun (object code) kaynak koda izlenebilmesi için karmaşık C++ şablonları, istisnalar (exceptions), dinamik bellek (`malloc`/`new`) ve özyineleme (recursion) kullanılmaz.
- **Araç Kalifikasyonu (DO-330):** Otomatik kod üreteci (ör. Simulink Embedded Coder) veya test koşturucu çıktılarına doğrudan güveneceksen, o aracın kendisinin de kalifiye edilmesi gerekir.

### Mülakatta Nasıl Sorulur?
1. *"DAL A ile DAL C arasındaki en kritik test farkı nedir? MC/DC'yi basit bir `if (a || b)` örneği üzerinde anlat."*
   - **Beklenen Cevap:** DAL C'de her satırın (statement) en az 1 kez çalışması yeterliyken, DAL A'da hem dallanmalar hem de her atomik koşulun sonuca bağımsız etkisi (MC/DC) kanıtlanır. `a || b` için `(F,F)->F`, `(T,F)->T`, `(F,T)->T` şeklinde $N+1 = 3$ test vektörü gerekir.
2. *"Savunma amaçlı yazdığın `if (ptr == NULL)` kontrolü normal testlerde hiç `true` olmuyorsa DO-178C açısından ne sorun çıkar?"*
   - **Beklenen Cevap:** Ölü / ulaşılamaz kod (dead/deactivated code) uyarısı verir ve kapsamayı %100 yapmanı engeller. Ya hata enjeksiyonu (fault injection) ile tetiklenmeli ya da mimari olarak ulaşılamaz olduğu gerekçelendirilip çıkarılmalıdır.

---

## 2. DO-254 — FPGA ve ASIC Donanım Tasarım Güvencesi

DO-178C yazılım için neyse, **DO-254** de hava aracındaki sayısal elektronik donanımlar (FPGA, ASIC, CPLD) için odur. Modern savunma projelerinde özellikle Zynq/Artix/Kintex FPGA tasarımcılarının karşısına çıkar.

### Kodda / PCB'de / Testte Ne Demek?
- **RTL'de Güvenli Durum Makineleri (Safe FSM):** Tek bit hatası (SEU veya glitch) FSM'i tanımsız bir state'e düşürürse sistem kilitlenmemeli; `default` dalı mutlaka güvenli bir kurtarma durumuna dönmelidir. Sentez aracının "unreachable" diyerek `default` dalını optimize edip silmesini engelleyen sentez direktifleri (`safe_state`, `syn_encoding`) bilinir.
- **Saat Alanı Geçişleri (CDC) ve Determinizm:** Asenkron saat geçişlerinde 2-FF senkronizatör veya Gray-kodlu Async FIFO kullanılmaması metastabiliteye yol açar; DO-254 incelemesinde (Design Review) ilk bakılan yer CDC raporudur.
- **İki Katmanlı Doğrulama:** Yalnızca davranışsal (behavioral) simülasyon yetmez. **Code Coverage** (statement/branch/toggle/FSM) yanında **Requirements-Based Simulation**, sentez sonrası zamanlama simülasyonu (Post-Place & Route Timing Sim) ve gerçek kart üzerinde **HIL / donanım testi** gerekir.
- **COTS IP ve Silikon Errata Takibi:** FPGA içinde kullandığın hazır IP çekirdeklerinin (ör. AXI DMA, Ethernet MAC) ve çipin kendi **Silicon Errata** belgelerinin incelenip etkilenen hata senaryolarının kapatılması gerekir.

### Mülakatta Nasıl Sorulur?
1. *"FPGA tasarımında simülasyon %100 geçti ama DO-254 doğrulaması neden bitmiş sayılmaz?"*
   - **Beklenen Cevap:** Simülasyon sadece testbench'in yazdığı senaryoları sınar. Gereksinim bazlı doğrulama matrisi, yapısal/fonksiyonel kapsama (code coverage), gerçek saat/sıcaklık/voltaj altında **statik zamanlama kapanışı (STA)** ve donanım üzerinde fiziksel test (board-level test) olmadan donanım güvencesi tamamlanmaz.
2. *"Bir Verilog FSM'de `default` state yazman neden tek başına güvenli kurtarma garantisi vermez?"*
   - **Beklenen Cevap:** Sentez araçları tüm yasal durumlar kapsandığında `default` dalını "ölü mantık" sayıp optimize edebilir; özellikle one-hot encoding'de birden fazla bitin `1` olduğu yasa dışı durumlara karşı özel koruma veya güvenli sentez özniteliği gerekir.

---

## 3. MISRA-C:2012 / 2023 — Deterministik Gömülü C

DO-178C veya savunma projesi olsun olmasın, Türkiye'deki neredeyse tüm gömülü yazılım ekiplerinde (Kuartis, Savronik, Pavotek, SDT, ASELSAN alt yüklenicileri) kod incelemesinin ve CI hattının omurgası **MISRA-C**'dir. *(C++ tarafında güncel karşılığı **MISRA C++:2023**'tür).*

Kurallar üç sınıfa ayrılır: **Mandatory** (sapma kabul edilmez), **Required** (yazılı teknik gerekçe / deviation gerekir), **Advisory** (önerilir).

### Kodda / PCB'de / Testte Ne Demek?

```c
/* ❌ MISRA İhlalleri: dinamik bellek, örtük tip dönüşümü, süslü parantezsiz if, büyülü sayı */
void process_sensor(int raw) {
    uint16_t *buf = (uint16_t *)malloc(10 * sizeof(uint16_t));
    if (raw > 100)
        buf[0] = raw; /* Signed -> unsigned örtük daralma + NULL check yok */
}

/* ✅ MISRA-C Uyumlu Yaklaşım: statik bellek, sabit genişlik, açık cast, süslü parantez */
#define SENSOR_BUF_LEN (10U)
#define RAW_THRESHOLD  (100)

static uint16_t s_sensor_buf[SENSOR_BUF_LEN];

void process_sensor_safe(int32_t raw) {
    if ((raw > RAW_THRESHOLD) && (raw <= (int32_t)UINT16_MAX)) {
        s_sensor_buf[0U] = (uint16_t)raw;
    }
}
```

Pratikte her gün karşına çıkacak 5 temel yasak:
1. **Başlatma sonrası `malloc` / `calloc` / `free` yok:** Heap fragmentasyonu ve belirsiz tahsis süresi uçuş ortasında sistemi kilitler.
2. **Özyineleme (Recursion) yok:** Stack taşmasını statik olarak hesaplayabilmek (Worst-Case Stack Usage) için çağrı grafiği döngüsüz olmalıdır.
3. **Sınırlandırılmamış `while(1)` döngüsü yok (ana görev döngüsü hariç):** Donanım register beklerken mutlaka timeout sayacı konur (`while (!ready && (timeout > 0U))`).
4. **Örtük tip ve işaret dönüşümleri yasak:** `int` ile `uint32_t` karşılaştırması veya `32-bit -> 8-bit` sessiz kırpma statik analizde anında yakalanır.
5. **Statik Analiz Zorunluluğu:** `cppcheck --addon=misra`, `clang-tidy`, PC-lint Plus veya Polyspace CI hattına bağlanır.

### Mülakatta Nasıl Sorulur?
1. *"MISRA-C'de `malloc()` neden yasaktır ve hiç dinamik bellek kullanmadan değişken boyutlu paketleri nasıl yönetirsin?"*
   - **Beklenen Cevap:** Heap parçalanması (fragmentation), bellek sızıntısı riski ve $O(1)$ olmayan tahsis süresi gerçek zamanlı determinizmi bozar. Çözüm: En kötü durum kapasitesine göre derleme zamanında ayrılmış **statik bellek havuzları (Memory Pool)** veya sabit boyutlu ring buffer kullanmaktır.
2. *"`uint8_t a = 200U; uint8_t b = 100U; if ((a + b) > 250U)` ifadesinde C'nin integer promotion kuralları ve MISRA açısından ne olur?"*
   - **Beklenen Cevap:** C'de `a + b` işlemi önce `int`'e terfi ettirilir (300); taşmaz ama 8-bit MCU'da veya sonucun tekrar `uint8_t`'ye atanmasında sessiz kırpma (truncation) oluşur. MISRA temel tip (essential type) modeline göre açık genişletme/cast gerekir.

---

## 4. MIL-STD-810 (810G / 810H) — Çevresel Dayanım Testleri

Laboratuvar masasında 25°C'de çalışan cihaz; zırhlı aracın içinde 65°C'de, helikopter gövdesinde sürekli titreşimde veya -30°C yüksek irtifada patlamamalıdır. MIL-STD-810, "her cihaz şu testi geçsin" diyen kör bir liste değil, cihazın görev profiline göre **uyarlanan (tailoring)** bir test yöntemleri standardıdır.

Sık görülen metotlar: **501** (Yüksek Sıcaklık), **502** (Düşük Sıcaklık), **503** (Sıcaklık Şoku), **506** (Yağmur), **507** (Nem), **510** (Kum/Toz), **514** (Titreşim), **516** (Mekanik Şok).

### Kodda / PCB'de / Testte Ne Demek?
- **PCB ve Mekanik Tasarım:**
  - Ağır komponentler (büyük bobinler, elektrolitik kondansatörler, kristal osilatörler) titreşim testinde (Method 514) lehim pad'ini koparır -> **RTV silikon / epoksi sabitleme (staking)** ve **BGA underfill** uygulanır.
  - PCB vida deliklerinin yerleşimi rastgele konmaz; modal analizle kartın doğal rezonans frekansı araç titreşim bandının üzerine çıkarılır.
  - Standart pin header'lar sahada çıkar -> Kilitlemeli konnektörler (Molex PicoLock, MIL-DTL-38999) ve kablaj gerilim giderici (strain relief) kullanılır.
  - Nem ve yoğuşmaya (Method 507) karşı PCB'ye **Conformal Coating** (akrilik/üretan/silikon kaplama) atılır.
  - Ticari (`0°C..70°C`) değil, endüstriyel/askeri sıcaklık sınıfı (`-40°C..+85°C` veya `+125°C`) komponent seçilir.
- **Kod ve Testte:**
  - Sıcaklık şokunda kristal frekansı ve ADC/IMU ofsetleri kayar; firmware tarafında **sıcaklık kompanzasyonu (LUT/kalibrasyon)** ve akım sınırlama/thermal throttling gerekir.
  - Titreşim testinde cihaz **çalışır durumdayken (operational vibration)** UART/CAN/Ethernet paket kaybı ve SD kart/konnektör temassızlığı anlık loglanır.

### Mülakatta Nasıl Sorulur?
1. *"Tasarladığın PCB ofiste sorunsuz çalışıyor ama MIL-STD-810 Method 514 titreşim testine girecek. Kart üzerinde hangi 3 mekanik/elektriksel önlemi alırsın?"*
   - **Beklenen Cevap:** (1) Büyük/ağır komponentlere staking ve BGA'lara underfill, (2) kilitlemeli/vidalı konnektörler ve kablo bağı ile gerilim giderme, (3) PCB montaj vidalarını rezonans modunu yüksek frekansa itecek şekilde simetrik ve sık yerleştirme + test sırasında canlı haberleşme/RAM CRC kontrolü koşturma.
2. *"MIL-STD-810 uyumlu ürün ne demektir? Tek bir standart test profili var mıdır?"*
   - **Beklenen Cevap:** Hayır. MIL-STD-810 tek bir geçer/kalır eşiği vermez; platforma (sabit kanat İHA, paletli kara aracı, deniz platformu) göre test profilinin uyarlanmasını (tailoring) ister. "810H uyumlu" iddiası mutlaka **hangi metotlara ve hangi profile göre** test edildiğiyle anlamlıdır.

---

## 5. MIL-STD-461 (461G) — EMI / EMC (Elektromanyetik Uyumluluk)

Savunma platformunda güç elektroniği, yüksek hızlı işlemci, radar ve telsiz aynı dar metal kutuda yaşar. MIL-STD-461, cihazının **"etrafı gürültüyle kör etmemesini (Emissions)"** ve **"dışarıdan gelen güçlü RF/darbe altında çökmemesini (Susceptibility)"** garanti eder.

En kritik 4 test kodu:
- **CE102:** Güç kablosundan dışarı kaçan iletilen emisyon (Conducted Emissions).
- **RE102:** Havadan yayılan elektromanyetik gürültü (Radiated Emissions — en çok kalınan test).
- **CS114:** Kablo demetine kelepçe ile yüksek akım RF enjeksiyonu (Bulk Current Injection).
- **RS103:** Cihaza doğrudan yüksek alan şiddetli (V/m) RF dalgası tutularak bağışıklık testi.

### Kodda / PCB'de / Testte Ne Demek?
- **PCB Layout:**
  - Yüksek hızlı saat/veri hatlarının altında **kesintisiz bir referans/ground plane** bırakılır; dönüş akımı (return path) split plane üzerinden dolaştırılırsa büyük bir loop anten oluşur ve RE102 patlar.
  - Katman değişen her hızlı sinyal viasının hemen yanına **ground stitching via** konur.
  - Güç girişinde ve tüm harici I/O hatlarında konnektörün hemen dibine **Common-Mode Choke + Pi-filtre + TVS diyot** yerleştirilir.
  - Analog/RF ve dijital güç katları ayrılır, kristal osilatörler kart kenarından uzağa ve guard ring içine alınır.
- **Kablaj ve Mekanik:**
  - Ekranlı (shielded) kablo örgüsü konnektörde **pigtail (tek tel bükümü) yapılmaz**, metal backshell üzerinden **360 derece** şaseye bağlanır.
  - Kutu kapak birleşimlerinde boyasız iletken temas veya **EMI gasket** kullanılır; aksi halde kapak aralığı slot antene dönüşür.
- **Firmware:**
  - Mümkünse GPIO/SPI/PWM kenar hızları (**slew rate**) gereksiz yüksek tutulmaz; SPI saat hattına seri sönümleme direnci konur.
  - CS114/RS103 sırasında geçici glitch ile kilitlenen I2C/SPI çevre birimleri için **bus recovery** ve watchdog kurtarması yazılır.

### Mülakatta Nasıl Sorulur?
1. *"Kartın RE102 testinde 120 MHz ve katlarında sınırın üstüne çıktı. İlk olarak PCB ve kablajda nereye bakarsın?"*
   - **Beklenen Cevap:** 120 MHz harmonik kaynağı büyük ihtimalle MCU/FPGA clock'u, Ethernet PHY veya DC-DC anahtarlama harmonikleridir. Referans düzlemi kesintisi (split plane crossing), yetersiz decoupling kapasitörü, konnektörden filtresiz çıkan kablo demeti (ortak mod akımı) ve ekranlı kablo pigtail sonlandırması ilk kontrol noktalarıdır.
2. *"Konnektör girişinde neden hem Common-Mode Choke hem de TVS diyot kullanılır? İkisi aynı işi mi yapar?"*
   - **Beklenen Cevap:** Hayır. TVS diyot yüksek voltajlı hızlı geçici darbeleri (ESD/lightning surge) şaseye kırpar; Common-Mode Choke ise kabloya binen yüksek frekanslı ortak mod RF gürültüsünü (CE102/CS114) yüksek empedansla engeller.

---

## 6. MIL-STD-1553B ve ARINC 429 — Deterministik Aviyonik Veriyolları

Ethernet veya standart UART/CAN neden doğrudan her uçak içi kritik veriyolunda kullanılmaz? Çünkü aviyonikte temel şart **deterministik gecikme ve çarpışmasız zamanlama**dır.

| Özellik | MIL-STD-1553B | ARINC 429 |
| :--- | :--- | :--- |
| **Topoloji** | Çok noktalı veriyolu (Bus) — 1 BC, en fazla 31 RT | Noktadan çok noktaya (1 Verici, en fazla 20 Alıcı) |
| **Yön** | Yarı çift yönlü (Half-Duplex), çift yedekli (Bus A + Bus B) | Tek yönlü (**Simplex** — çift yön için 2 ayrı kablo çifti) |
| **Hız ve Kodlama** | **1 Mbps**, Manchester II Bi-phase | **12.5 kbps** (low) veya **100 kbps** (high), Bipolar RZ |
| **Çerçeve Yapısı** | 20-bit kelimeler (3-bit Sync + 16-bit Data/Cmd + 1-bit Parity) | Sabit **32-bit kelime** (8-bit Label + 2-bit SDI + 19-bit Data + 2-bit SSM + 1-bit Parity) |
| **Kontrol Modeli** | Merkezi Komut/Yanıt (**Bus Controller** her transferi başlatır) | Verici kendi periyodunda sürekli basar (komut/onay yok) |

### Kodda / PCB'de / Testte Ne Demek?
- **MIL-STD-1553B'de:**
  - Veriyolunda yalnızca **Bus Controller (BC)** konuşma izni verir; **Remote Terminal (RT)** kendi başına asla paket basamaz. **Bus Monitor (BM)** sadece dinler/loglar.
  - Yazılımda iletişim, **Major Frame / Minor Frame** (ör. 20 ms'lik minör çerçeveler) şeklinde statik bir zaman tablosuna dökülür; hangi mesajın hangi milisaniyede gideceği derleme zamanında bellidir.
  - Donanımda transceiver çıkışları **izolasyon trafosu** ve **78 ohm twinax** kablo üzerinden bağlanır; RT adresi (0–30) genellikle konnektör pinlerinden strapping ile okunur ve **tekil eşlik (odd parity) pini** tutmazsa kart 1553'ü devreye almaz!
- **ARINC 429'da:**
  - En klasik yazılımcı tuzağı: **8-bit Label (etiket) bit sırası ters (LSB-first) gönderilir** ve dokümanlarda **oktal (8'lik taban)** yazılır! Örneğin oktal `205` etiketini normal MSB sırasıyla basarsan alıcı seni duymaz.
  - Donanımda diferansiyel +10V / 0V / -10V bipolar RZ seviyeleri kullanılır; MCU'ya doğrudan bağlanmaz, Holt `HI-3585`/`HI-3220` gibi hat sürücüleri veya FPGA IP çekirdeği gerekir.

### Mülakatta Nasıl Sorulur?
1. *"MIL-STD-1553B ağında iki Remote Terminal doğrudan kendi arasında veri paylaşacaksa ne olur? RT kendi başına acil durum mesajı gönderebilir mi?"*
   - **Beklenen Cevap:** Hayır, RT asla tek başına bus'a çıkamaz. İki RT arası transferde bile **BC** önce alıcı RT'ye "dinle", gönderici RT'ye "gönder" komutu verir (RT-to-RT transfer). Acil durum için RT, Status Word içindeki **Service Request** bitini set eder; BC periyodik yoklamada bunu görünce ilgili veriyi çeker.
2. *"ARINC 429'da neden çift yönlü tek hat yerine tek yönlü çoklu kablo kullanılır?"*
   - **Beklenen Cevap:** Hata izolasyonu ve determinizm için. Bir vericinin arızalanması (babbling transmitter) yalnızca kendi bağlı olduğu tek yönlü hattı etkiler; diğer sensörlerin uçuş bilgisayarına veri akışını bozamaz ve bus tahkimine (arbitration) gerek kalmaz.

---

## 7. STANAG 4586 / 4569 / 4671 — NATO Platform Standartları

NATO STANAG'ları farklı ülkelerin ve farklı firmaların ürettiği sistemlerin sahada birlikte çalışabilmesini ve ortak koruma/emniyet seviyelerini konuşmasını sağlar.

| STANAG | Tam Konu | Mühendislik Özeti |
| :--- | :--- | :--- |
| **STANAG 4586** | İHA Kontrol Sistemi (UCS) Birlikte Çalışabilirliği | Bir Yer Kontrol İstasyonunun (GCS) farklı üreticilerin İHA'larını kontrol edebilmesi için ortak arayüz |
| **STANAG 4569** | Lojistik ve Hafif Zırhlı Araç Koruma Seviyeleri | Kinetik enerji (Level 1–6), topçu şarapneli ve **mayın/EYP patlama** (Level 1a/1b – 4a/4b) dayanımı |
| **STANAG 4671** | İnsansız Hava Araçları Uçuşa Elverişlilik (USAR) | Sabit kanatlı askeri İHA'lar (>150 kg) için sivil EASA CS-23 uyarlaması emniyet şartları |

### Kodda / PCB'de / Testte Ne Demek?
- **STANAG 4586'da (Yazılım & Otonomi):**
  - Mimaride 3 bileşen vardır: **CUCS** (Core UCS yazılımı), **DLI** (Data Link Interface) ve **VSM** (Vehicle Specific Module).
  - İHA'nın özel protokolünü (ör. MAVLink veya tescilli telemetri) doğrudan arayüze gömmek yerine, bu protokolü standart 4586 mesajlarına çeviren bir **VSM adaptör katmanı** yazarsın.
  - **LOI (Level of Interoperability 1–5):** Sadece faydalı yük görüntüsü alma (LOI 2), faydalı yükü yönlendirme (LOI 3), uçuş kontrolünü devralma (LOI 4) ve kalkış-iniş dahil tam kontrol (LOI 5) arasında **yetki devri (handover) durum makinesi** hatasız yönetilmelidir.
- **STANAG 4569'da (Zırhlı Araç Elektroniği & Mekanik):**
  - Balistik korumanın ötesinde, mayın patlaması (`a`: tekerlek/palet altı, `b`: gövde altı) sırasında araç içinde **yüzlerce g mertebesinde çok kısa süreli şok ivmesi** oluşur. Araç içi görev bilgisayarı, ekranlar ve kablaj şasiye rijit vidalanırsa patlamada yerinden kopup mürettebata şarapnel olur -> **tel halatlı şok izolatörleri (wire-rope isolators)** ve kopma testi gerektirir.
- **STANAG 4671'de (İHA Emniyeti):**
  - Tek nokta arızasının (Single Point of Failure) uçağı düşürmemesi için yedekli uçuş bilgisayarı/aktüatör ayrımı, birbirinden fiziksel olarak ayrılmış kablaj yolları ve bağımsız **Flight Termination / Emergency Recovery** sistemi tasarlanır.

### Mülakatta Nasıl Sorulur?
1. *"STANAG 4586 mimarisinde VSM (Vehicle Specific Module) tam olarak ne iş yapar ve neden tüm mesajları doğrudan CUCS içinde çözmüyoruz?"*
   - **Beklenen Cevap:** VSM, platforma özgü veri bağını/otopilota özel protokolü standart STANAG 4586 mesajlarına çeviren soyutlama katmanıdır. Bu sayede aynı yer kontrol istasyonu (CUCS), çekirdek yazılımı değiştirmeden yalnızca ilgili VSM'i ekleyerek farklı üreticilerin İHA'larını veya faydalı yüklerini kontrol edebilir.
2. *"STANAG 4569 Level 3b sadece zırh kalınlığıyla ilgili midir? Gömülü donanım ekibini nasıl etkiler?"*
   - **Beklenen Cevap:** Hayır, `3b` gövde altı yüksek patlayıcı mayın patlamasını ifade eder (8 kg TNT eşdeğeri sınıfı). Elektronik ekibi için anlamı: yüksek şok ivmesi altında cihazların yerinden fırlamaması, ekran camının dağılmaması ve güç kesintisi olmadan sistemin çalışmaya devam etmesidir.

---

## 8. AS9100 (Rev D) — Havacılık ve Savunma Kalite Yönetimi

ISO 9001'in üzerine havacılık, uzay ve savunma sektörünün kritik risklerini ekleyen kalite yönetim standardıdır. Bir Teknokent firmasının TUSAŞ, TEI veya ASELSAN'a doğrudan parça/alt sistem satabilmesinin ön biletidir.

### Kodda / PCB'de / Testte Ne Demek?
- **Konfigürasyon Yönetimi:** "Dün sahada uçan kartta hangi FPGA bitstream'i, hangi firmware commit'i ve hangi BOM revizyonu vardı?" sorusunun cevabı her zaman tekil ve kesin olmalıdır. Git tag + derleme ortamı (Docker/toolchain sürüm kilidi) + donanım seri numarası eşleştirilir.
- **Sahte Parça (Counterfeit Parts) Önleme:** Gri pazardan veya belirsiz satıcıdan alınan çip karta lehimlenemez; tüm kritik IC'ler yetkili distribütörden izlenebilir lot numarasıyla tedarik edilir.
- **FOD (Foreign Object Debris) Kontrolü:** Atölye/montaj alanında unutulan küçücük bir lehim topu, kablo kesik ucu veya vida; titreşimde kısa devre yapıp platform düşürür. Temiz tezgah ve alet sayımı disiplini uygulanır.
- **ECO / ECN ve FAI (AS9102):** Üretilmiş bir PCB'de "şuraya bir jump teli atalım" kafana göre yapılmaz; Mühendislik Değişiklik Bildirimi (ECO) açılır ve ilk seri üründe **İlk Ürün Muayenesi (FAI)** yapılır.

### Mülakatta Nasıl Sorulur?
1. *"Geliştirme aşamasındaki bir karta acil bir direnç değeri değişikliği yapman gerekti. AS9100 çalışan bir ekipte süreci nasıl yönetirsin?"*
   - **Beklenen Cevap:** Doğrudan sahadaki/teslim edilen karta izinsiz müdahale edilmez; değişiklik gerekçesi, etki analizi ve güncellenmiş şema/BOM revizyonuyla **ECO/ECN** açılır, test doğrulaması sonrası yeni revizyon numarasıyla konfigürasyona işlenir.

---

## 9. ECSS — Avrupa Uzay Standardizasyonu

Türkiye'deki uydu ve uzay projelerinde (TÜRKSAT, İMECE, RASAT geleneği, uzay alt yüklenicileri) kullanılan temel standart ailesidir. 3 ana dala ayrılır: **ECSS-E** (Mühendislik), **ECSS-Q** (Ürün Güvencesi / Kalite) ve **ECSS-M** (Proje Yönetimi).

Mühendislerin en sık karşılaştığı belgeler:
- **ECSS-E-ST-40C & ECSS-Q-ST-80C:** Uzay yazılımı mühendisliği ve yazılım ürün güvencesi (Kritiklik Kategorisi A–D; DO-178C'nin uzay dünyasındaki karşılığı).
- **ECSS-Q-ST-70 serisi:** Uzay sınıfı PCB üretimi, lehimleme (ör. 70-08 / 70-38) ve malzeme **outgassing** (vakumda gaz çıkışı) kuralları.
- **ECSS-E-ST-10-03C:** Çevresel ve fonksiyonel uzay testleri (**TVAC** — Termal Vakum, akustik, fırlatma rastgele titreşim/şok).

### Kodda / PCB'de / Testte Ne Demek?
- **Yazılımda FDIR ve Radyasyon Dayanımı:** Uyduda "reset tuşuna basacak" insan yoktur. **FDIR (Fault Detection, Isolation and Recovery)** mimarisi kurulur: donanım/yazılım watchdog'ları, yedekli moda otomatik geçiş, komut zaman aşımları ve **Single Event Upset (SEU)** bit çevirmelerine karşı **EDAC / ECC bellek düzeltme + periyodik memory scrubbing** uygulanır.
- **FPGA'da TMR:** Kritik durum makineleri ve kontrol register'ları **Triple Modular Redundancy (TMR)** ile üçlenip oylanır (voter).
- **PCB ve Mekanikte Vakum Gerçeği:**
  - Uzayda hava olmadığı için **konveksiyonla soğuma yoktur!** Bütün ısı yalnızca iletim (bakır düzlemler, termal ped, alüminyum şasi) ve ışınımla atılır. Havada çalışan regülatör vakumda dakikalar içinde yanar.
  - Standart plastikler, yapıştırıcılar ve bazı lehim pastaları vakumda gaz çıkarır (**outgassing**: TML < %1.0, CVCM < %0.1 sınırı) ve bu gaz optik kameraların lensine yapışıp uyduyu kör eder.

### Mülakatta Nasıl Sorulur?
1. *"Dünyada MIL-STD-810 testinden geçen bir görev bilgisayarı PCB'sini neden doğrudan alçak dünya yörüngesi (LEO) uydusuna koyamayız?"*
   - **Beklenen Cevap:** Üç temel sebepten: (1) Vakumda konveksiyon soğutma olmadığı için termal tasarım tamamen iletime göre yeniden yapılmalıdır (TVAC testi), (2) vakumda malzeme outgassing'i optik/sensör yüzeylerini kirletir, (3) kozmik radyasyon (TID ve SEU/SEL) standart ticari silikonlarda bit çevirmesine ve kalıcı latch-up yanmasına yol açar; EDAC/TMR ve latch-up akım koruması gerekir.
2. *"Uzay yazılımlarında FDIR (Fault Detection, Isolation and Recovery) kavramını bir örnekle açıkla."*
   - **Beklenen Cevap:** Örn. bir yıldız izleyici (star tracker) geçersiz/bozuk paket veya aşırı akım verdiğinde yazılım önce bunu tespit eder (Detection), ilgili birimi veri füzyonundan çıkarıp yedek sensöre/IMU moduna geçer (Isolation), ardından güç döngüsü veya reset ile birimi kurtarmaya çalışır (Recovery).

---

## ✅ Mülakata Girmeden Önce 60 Saniyelik Özet Kontrol Listesi

- [ ] **"Standart = Bürokrasi" tuzağına düşme:** Her standardı bir fiziksel/mantıksal arıza senaryosuyla anlat.
- [ ] **Kendi alanının 2 standardını derinleştir:**
  - *Gömülü/Aviyonik:* **MISRA-C + DO-178C (DAL & MC/DC) + 1553B/ARINC 429**
  - *FPGA:* **DO-254 + CDC/Safe FSM + ECSS (TMR/EDAC)**
  - *Donanım/PCB:* **MIL-STD-461 (Return path/Filtre) + MIL-STD-810 (Staking/Termal)**
  - *Otonomi/GCS:* **STANAG 4586 (VSM/LOI) + STANAG 4671**
- [ ] **GitHub reponda sinyal ver:** Kendi STM32/ROS2/FPGA reponda `cppcheck` (MISRA kuralları), gereksinim-test izlenebilirlik tablosu veya basit bir test kapsama raporu göstermek seni adayların %95'inden ayırır.

---

### 🔗 İlgili Rehberler
- [⚔️ Teknik Mülakat Soru Bankası](../mulakat/teknik-mulakat-soru-bankasi.md) — C/C++, RTOS, FPGA ve RF üzerine 27 derin teknik soru.
- [🧭 Teknik Yol Haritası](./teknik-yol-haritasi.md) — Gömülü, Edge-AI ve RF/EH için adım adım öğrenme planı.
- [💡 Açık Kaynak Proje Fikirleri](./acik-kaynak-proje-fikirleri.md) — MISRA-C, Verilator/cocotb ve uçuş bilgisayarı mimarisi içeren 12 proje.
- [💼 Kariyer, Ücret Yapısı ve Güvenlik Soruşturması](./kariyer-maas-ve-guvenlik-sorusturmasi.md) — Alt yüklenici vs. ana yüklenici gerçekleri.
