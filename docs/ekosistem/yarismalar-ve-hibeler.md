# 🏆 Yarışmalar, Hibeler ve Öğrenciden Savunma Mühendisine Geçiş Köprüsü

Ana yüklenici devlerin işe alım portalları seni üniversite sıralaması veya GNO filtresinde eleyebilir; ancak **saha stresinde çalışan bir sistem teslim eden, gerçek bir sanayi problemini TÜBİTAK bütçesiyle çözen veya canlı bir CTF'te bayrak çeken** bir öğrenciyi hiçbir savunma sanayii CTO'su görmezden gelemez.

Bu rehber; **TEKNOFEST**, **TÜBİTAK 2209-A / 2209-B / 1512 BİGG**, **SSB Milli Yetkinlik Hamlesi (Savunma Kariyer)** ve **STM CTF / küresel siber güvenlik platformlarını** sadece "sertifika toplama" aracı olarak değil, **mezuniyetten önce savunma sanayiine giriş yapan yasal ve yüksek sinyalli bir "Arka Kapı" köprüsü** olarak nasıl kullanacağını adım adım anlatır.

```mermaid
flowchart LR
    A["Üniversite Öğrencisi"] --> B["TEKNOFEST / CTF<br/>(Saha Kanıtı)"]
    B --> C["TÜBİTAK 2209-B<br/>(Teknokent Sanayi Danışmanı)"]
    C --> D["Staj / Aday Mühendislik<br/>(Aynı Firmada)"]
    D --> E["Mezuniyet Öncesi<br/>Tam Zamanlı Teklif"]
```

---

## 1. Savunma CTO'larının Gerçekten Dikkatini Çeken Yarışmalar (ve Neden?)

Savunma teknolojileri geliştiren bir mühendislik lideri için tüm yarışmalar eşit değildir. Bir CTO'nun gözünde **en yüksek sinyali** şu ayrım belirler:

> **Altın Kural:** *Rüzgarlı bir pistte, RF gürültüsü altında veya su altında çalışan bir otonom sistem / donanım teslim etmek; jüri önünde kazanılmış on adet "fikir / slayt sunumu (pitch)" ödülünden daha değerlidir.*

### Neden "Çalışan Sistem" Yarışmaları Fark Yaratır?
- **Entegrasyon Acısı:** Kodun simülasyonda çalışması kolaydır; titreşim altında kopmayan UART bağlantısı, 15W güç bütçesinde 30+ FPS çalışan Edge-AI modeli veya su geçirmeyen konnektör tasarlamak gerçek mühendisliktir.
- **Zaman Baskısı ve Kriz Yönetimi:** Uçuş öncesi gece 03.00'te yanan ESC'yi veya çakılan ROS2 düğümünü teşhis edebilen öğrenci, şirkete girdiğinde saha testinde panik yapmaz.
- **Doğrulanabilir Çıktı:** ÖTR (Ön Tasarım Raporu), KTR (Kritik Tasarım Raporu), uçuş/atış telemetrisi ve GitHub commit geçmişi doğrudan teknik mülakat malzemesidir.

### TEKNOFEST: Savunma Sanayiine En Yakın 8 Kategori

Güncel şartnameler ve başvuru takvimi için ana kapı: **[TEKNOFEST Resmi Sitesi](https://www.teknofest.org/tr/)** · **[Tüm Yarışmalar Dizini](https://www.teknofest.org/tr/yarismalar/)**

| Kategori | Resmi Bağlantı | CTO'nun Aradığı Somut Mühendislik Sinyali | Doğrudan Eşleşen Alt Yüklenici Kulvarı |
| :--- | :--- | :--- | :--- |
| **Savaşan İHA** | [teknofest.org/tr/yarismalar/savasan-iha-yarismasi](https://www.teknofest.org/tr/yarismalar/savasan-iha-yarismasi/) | Otonom kalkış/iniş, gerçek zamanlı hedef tespiti & kilitlenme (TensorRT/Jetson), PX4/ArduPilot + MAVLink güdüm döngüsü, yer kontrol istasyonu telemetrisi | Edge-AI & Otonomi (Titra, DASAL, OpenZeka, Büyütech) |
| **Sürü İHA** | [teknofest.org/tr/yarismalar/suru-iha-yarismasi](https://www.teknofest.org/tr/yarismalar/suru-iha-yarismasi/) | Çoklu ajan görev paylaşımı, çarpışma önleme, dağıtık haberleşme (ROS2/DDS), simülasyondan gerçek sahaya (Sim-to-Real) geçiş | Otonomi & Sürü Algoritmaları (Titra, Milvus, Kuartis) |
| **İnsansız Su Altı Sistemleri** | [teknofest.org/tr/yarismalar/insansiz-su-alti-sistemleri-yarismasi](https://www.teknofest.org/tr/yarismalar/insansiz-su-alti-sistemleri-yarismasi/) | 6-DOF kontrol, derinlik/basınç sensör füzyonu, su altı görüntü işleme, sızdırmaz mekanik & güç dağıtım kartı (PCB) tasarımı | Deniz Sistemleri & Gömülü (Desistek, KoçSavunma, YALTES) |
| **İnsansız Deniz Aracı (İDA)** | [teknofest.org/tr/yarismalar/insansiz-deniz-araci-yarismasi](https://www.teknofest.org/tr/yarismalar/insansiz-deniz-araci-yarismasi/) | Deniz ortamında GNSS/IMU/LiDAR/Kamera füzyonu, engel sakınma, COLREG uyumlu otonom seyir, uzun menzilli RF veri bağı | İDA & Otonomi (Kuartis, YALTES, MilSOFT) |
| **Roket Yarışması** | [TEKNOFEST Yarışmalar](https://www.teknofest.org/tr/yarismalar/) | Çift yedekli aviyonik kart (STM32/FreeRTOS), Kalman filtreli apogee tespiti, LoRa/RF telemetri, kurtarma algoritması ve MIL-benzeri test disiplini | Aviyonik & Gömülü (Pavotek, Savronik, AYESAŞ, SDT) |
| **Çip Tasarım Yarışması** | [teknofest.org/tr/yarismalar/cip-tasarim-yarismasi](https://www.teknofest.org/tr/yarismalar/cip-tasarim-yarismasi/) | Verilog/SystemVerilog RTL tasarımı, RISC-V çekirdek/çevre birimi, sentez, zamanlama analizi (STA), doğrulama (UVM/Cocotb) ve ASIC/FPGA akışı | FPGA & ASIC Tasarım (ElectraIC, Yongatek, Mikro-Tasarım) |
| **Hava Savunma Sistemleri** | [TEKNOFEST Yarışmalar](https://www.teknofest.org/tr/yarismalar/) | Düşük gecikmeli hedef tespit/takip, elektro-optik/radar sensör entegrasyonu, pan-tilt/taret kapalı çevrim kontrol (PID/LQR), komuta-kontrol arayüzü | Radar, EH & Kontrol (SDT, Meteksan, ASİSGUARD, ESEN) |
| **HackMasters (Siber Güvenlik)** | [TEKNOFEST Yarışmalar](https://www.teknofest.org/tr/yarismalar/) | Tersine mühendislik (Reverse Engineering), binary exploitation (pwn), kriptografi, ağ/web güvenliği ve zaman baskısında analiz hızı | Siber & Kripto (Labris, Procenne, STM, HAVELSAN ekosistemi) |

> **Kaçınman Gereken Tuzak:** Sadece iş fikri sunumu, hazır no-code araçlarla yapılan arayüz yarışmaları veya "yapay zeka ile X fikri" konsept yarışmaları savunma AR-GE ekiplerinde düşük sinyal üretir. Kodun derlendiği, kartın ısındığı, sensörün gürültü ürettiği kategorileri seç.

---

### Siber Güvenlik ve CTF Kulvarı: Diplomayı En Hızlı Baypas Eden Alan

Siber güvenlik, tersine mühendislik ve gömülü güvenlik (firmware analizi, RF/SDR protokol inceleme) alanlarında **gerçek yetkinlik gizlenemez ve taklit edilemez**. Savunma siber ekiplerinin yakından izlediği resmi platformlar:

| Platform / Yarışma | Resmi Bağlantı | Nasıl Kullanmalısın? |
| :--- | :--- | :--- |
| **STM CTF** | [ctf.stm.com.tr](https://ctf.stm.com.tr) · [stm.com.tr](https://stm.com.tr) | Türkiye'nin en köklü savunma odaklı CTF'lerinden biridir. Finale kalmak veya dereceye girmek doğrudan teknik mülakat ve staj kapısı açar. |
| **CTFtime** | [ctftime.org](https://ctftime.org) | Uluslararası CTF takvimini takip et; üniversite takımınla yıl boyu düzenli yarışarak doğrulanabilir takım sıralaması ve **write-up** arşivi oluştur. |
| **HackTheBox (HTB)** | [hackthebox.com](https://www.hackthebox.com) · [ctf.hackthebox.com](https://ctf.hackthebox.com) | Orta/ileri seviye makine çözümleri, Active Directory, binary exploitation ve kurumsal ağ senaryoları için en güçlü pratik kanıtı. |
| **TryHackMe** | [tryhackme.com](https://tryhackme.com) | Sıfırdan temel ağ, Linux, web ve SOC/DFIR disiplinlerini sistematik kurmak için başlangıç rampası. |

**CTF'i İş Teklifine Çevirme Formülü:** Çözüm yazıları (**write-up**) yayınla. Özellikle *Reverse Engineering*, *Pwn (ELF/ARM binary)*, *Hardware/Firmware* veya *RF/Signal* sorularının adım adım analizini kendi GitHub bloğunda paylaşmak, Labris, Procenne veya STM gibi firmaların teknik liderlerine doğrudan "bu kişi düşük seviyede ne yaptığını biliyor" mesajı verir.

---

## 2. En Güçlü Yasal "Arka Kapı": TÜBİTAK 2209-B ile Teknokentten Sanayi Danışmanı Bağlamak

Türkiye'de bir lisans öğrencisinin elindeki en az bilinen ama **en yüksek dönüşüm oranlı** araç **TÜBİTAK 2209-B** programıdır. Çoğu öğrenci sadece akademisyen danışmanlı **2209-A**'ya başvurur; oysa **2209-B**, bir sanayi kuruluşundan (örneğin ODTÜ Teknokent, Teknopark İstanbul, Bilkent Cyberpark veya YTÜ Teknopark'taki bir savunma alt yüklenicisinden) **resmi bir Sanayi Danışmanı** ile 12 ay boyunca gerçek bir sanayi problemini çözmeni ve malzeme/donanım bütçesini TÜBİTAK'tan almanı sağlar.

### TÜBİTAK Öğrenci & Girişimcilik Programları Karşılaştırması

| Program | Resmi Sayfa | Başvuru Portalı | Temel Fark & Stratejik Kullanım |
| :--- | :--- | :--- | :--- |
| **TÜBİTAK 2209-A** *(Üniversite Öğrencileri Araştırma Projeleri)* | [tubitak.gov.tr — 2209-A](https://www.tubitak.gov.tr/tr/destekler/bideb/ulusal-destek-programlari/2209-a-universite-ogrencileri-arastirma-projeleri-destekleme-programi) | [TYBS](https://tybs.tubitak.gov.tr/) / [E-BİDEB](https://e-bideb.tubitak.gov.tr/) | Akademik danışman yeterlidir. 2. veya 3. sınıfta ilk donanım/algoritma prototipini (Jetson, STM32, SDR vb.) bütçelendirmek için idealdir. |
| **TÜBİTAK 2209-B** *(Sanayiye Yönelik Araştırma Projeleri)* | [tubitak.gov.tr — 2209-B](https://www.tubitak.gov.tr/tr/destekler/bideb/ulusal-destek-programlari/2209-b-universite-ogrencileri-sanayiye-yonelik-arastirma-projeleri-destegi-programi) | [TYBS](https://tybs.tubitak.gov.tr/) / [E-BİDEB](https://e-bideb.tubitak.gov.tr/) | **En güçlü arka kapıdır.** Hem akademik hem **sanayi danışmanı** gerektirir. Bir savunma firmasıyla 12 ay resmi ortak Ar-Ge yapmanı ve içeriden tanınmanı sağlar. |
| **TÜBİTAK 1512 BİGG** *(Girişimcilik Destek Programı)* | [tubitak.gov.tr — 1512 BİGG](https://www.tubitak.gov.tr/tr/destekler/girisimcilik/ulusal-destek-programlari/1512-girisimcilik-destek-programi-bigg) | [PRODİS](https://eteydeb.tubitak.gov.tr/) *(Uygulayıcı Kuruluşlar üzerinden)* | Mezuniyet aşamasında veya yüksek lisansta kendi niş teknolojini (ör. özel bir RF modülü, otonomi yazılımı, test düzeneği) şirketleştirip Teknokent tedarik zincirine girmek için. |

*(Güncel çağrı takvimi ve üst bütçe limitleri her dönem değiştiği için başvuru öncesi mutlaka [tubitak.gov.tr](https://www.tubitak.gov.tr) duyurularını kontrol et.)*

---

### Adım Adım 2209-B ile Savunma Firmasına Girme Taktiği

1. **Hedef Firma Listesi Çıkar (5–8 Şirket):**
   [Tüm Şirketler Kataloğu](../tum-sirketler.md) üzerinden 30–150 kişilik, kendi teknik kulvarına (Edge-AI, Gömülü/FPGA, RF/EH) uyan ve aktif Ar-Ge yapan Teknokent firmalarını seç. Dev ana yükleniciler yerine **çevik alt yükleniciler** çok daha hızlı dönüş yapar.
2. **Gerçekçi Bir Alt Problem Öner:**
   Şirketin ürün sayfasını ve mühendislerinin LinkedIn/GitHub paylaşımlarını incele. Şirketin ana gizli projesini değil, **yan/destekleyici bir mühendislik problemini** hedefle:
   - *Örnek 1 (Edge-AI):* "Termal/RGB füzyonlu küçük hedef tespit modelinin Jetson Orin üzerinde INT8 TensorRT optimizasyonu ve benchmark düzeneği"
   - *Örnek 2 (Gömülü/FPGA):* "STM32H7 veya Zynq üzerinde CAN-FD / MAVLink protokolü için deterministik donanım-döngüde (HIL) test simülatörü"
   - *Örnek 3 (RF/SDR):* "Yazılım tanımlı radyo (SDR) ile düşük maliyetli GNSS karıştırma/aldatma (jamming/spoofing) tespit algoritması prototipi"
3. **Teknik Lidere / Ar-Ge Müdürüne Soğuk Ulaşım Yap:**
   Şirkete **0 TL maliyetle**, TÜBİTAK fonuyla 12 ay boyunca bir problemi araştıracak motive bir öğrenci teklifi reddedilmesi zor bir değer önerisidir.

#### Hazır 2209-B Sanayi Danışmanı Talep Şablonu (LinkedIn / E-posta)

```text
Konu: TÜBİTAK 2209-B Projesi İçin Sanayi Danışmanlığı Talebi — [Kısa Teknik Konu]

Merhaba [İsim] Bey/Hanım,

[Üniversite / Bölüm] [Sınıf]. sınıf öğrencisiyim. [Gömülü C++ / ROS2 / FPGA / RF] alanında
çalışıyorum; güncel projelerim ve demolarım GitHub profilimde yer alıyor: [GitHub Linki].

Önümüzdeki TÜBİTAK 2209-B (Sanayiye Yönelik Lisans Araştırma Projeleri) çağrısına
"[1 cümlelik somut problem tanımı]" konusunda başvurmak istiyorum. [Şirket Adı]'nın
[ürün/çözüm alanı] alanındaki çalışmalarını yakından takip ediyorum.

Projenin donanım/malzeme bütçesi TÜBİTAK tarafından karşılanacak olup şirketinizden
herhangi bir maddi beklentim yoktur; amacım gerçek bir saha problemine odaklanmak ve
ayda 1–2 kez teknik geri bildirim alabileceğim bir sanayi danışmanı ile ilerlemektir.

Eğer uygun görürseniz 1 sayfalık teknik özeti paylaşmak ve 10 dakikalık kısa bir görüşme
yapmak isterim.

Saygılarımla,
[Ad Soyad] | [GitHub] | [LinkedIn]
```

4. **12 Aylık Süreci Fiili Mülakata Dönüştür:**
   - Danışmanına **2 haftada bir 5 maddelik teknik ilerleme özeti** (ne çalıştı, ne takıldı, ölçüm tablosu, demo videosu) gönder.
   - 4. veya 6. ayda çalışan ilk prototipi gösterdikten sonra **"Yaz stajımı / dönem içi aday mühendisliğimi bu modülü şirketin gerçek ortamına entegre ederek yapabilir miyim?"** sorusunu sor. Bu noktada İK filtresini çoktan aşmış olursun.

---

## 3. SSB Ekosistemi: Milli Yetkinlik Hamlesi, Savunma Kariyer ve Savunma Gelişim

T.C. Cumhurbaşkanlığı Savunma Sanayii Başkanlığı (**SSB**) koordinesindeki **Milli Yetkinlik Hamlesi**, daha önce **Vizyoner Genç** adıyla bilinen kariyer platformunu daha kapsamlı bir yapıya dönüştürmüştür:

- **[Savunma Kariyer (savunmakariyer.com)](https://www.savunmakariyer.com):** Eski *Vizyoner Genç* altyapısının evrildiği resmi iş, staj ve yetenek programı (KÖK vb.) portalı.
- **[Savunma Gelişim (savunmagelisim.com)](https://www.savunmagelisim.com):** Savunma sanayiine yönelik teknik eğitim, sertifika ve yetkinlik geliştirme platformu.
- **[SSB Resmi Web Sitesi (ssb.gov.tr)](https://www.ssb.gov.tr):** Ulusal program duyuruları, Ar-Ge çağrıları ve stratejik projeler.

### Bu Portalları Akıllıca Kullanma Stratejisi
- **Sadece ana yüklenici ilanlarına bakma:** Portalda alt yüklenici firmaların ve KOBİ ölçekli savunma şirketlerinin staj/aday mühendis çağrıları da açılır; filtrelerini geniş tut.
- **Profilini GitHub ve TEKNOFEST/TÜBİTAK kanıtlarıyla doldur:** Özgeçmiş alanına sadece ders adlarını değil, çalışan proje linklerini, TEKNOFEST rapor/derece bilgilerini ve 2209-B sanayi danışmanlığı tecrübeni yaz.
- **Eğitim + Uygulama Eşleşmesi:** Savunma Gelişim üzerinden aldığın bir eğitimi (ör. sistem mühendisliği, aviyonik standartlar veya siber güvenlik) mutlaka kendi GitHub projende uygula; sertifika tek başına zayıf, **sertifika + çalışan kod** güçlüdür.

---

## 4. TEKNOFEST Takım Rolünü Mezuniyet Öncesi Mülakata Nasıl Çevirirsin?

Binlerce öğrenci özgeçmişine *"TEKNOFEST Savaşan İHA Takımı Üyesi"* yazar. Teknik liderler bu satırı okuduğunda tek bir şey sorar: **"Kablo mu tuttun, yoksa otonomi/kart/algoritma çekirdeğini sen mi yazdın?"**

### A. Bireysel Sahiplik (Individual Ownership) Kanıtı Çıkar
Takım projesinden kendi emeğini net biçimde ayrıştır ve belgele:
- **Kod / Donanım İzolasyonu:** Kendi yazdığın modülü (ör. MAVLink telemetri ayrıştırıcı, Kalman filtresi, TensorRT çıkarım düğümü, 4 katmanlı STM32 güç/aviyonik PCB) takımın gizli/rekabetçi strateji verilerini temizleyerek açık kaynak bir portfolyo reposuna veya teknik blog yazısına dönüştür. *(Detaylı README şablonu için: [Portfolyo ve GitHub Rehberi](../rehber/portfolyo-ve-github-rehberi.md))*
- **Ölçülebilir Metrik Kullan:**
  - ❌ *"Görüntü işleme ekibinde çalıştım."*
  - ✅ *"YOLOv8n modelini Jetson Orin Nano üzerinde TensorRT FP16 ile optimize ederek gecikmeyi 68 ms'den 14 ms'ye (71 FPS) düşürdüm; 12 uçuş testinde kilitlenme kararlılığını logladım."*

> **OPSEC ve Takım Etiği Notu:** Takımının aktif yarışma stratejisini, sponsor firmaların NDA kapsamındaki belgelerini veya ekip arkadaşlarının izni olmadan ortak kaynak kodun tamamını herkese açık paylaşma. Kendi yazdığın genel amaçlı mühendislik bileşenlerini ve temiz-oda (clean-room) demolarını paylaş.

### B. Paddock / Saha Diplomasisi (Yarışma Alanında Networking)
TEKNOFEST final alanı, yıl içinde savunma sanayii mühendislerinin ve teknik yöneticilerinin tek bir çadırın altında en yoğun bulunduğu yerdir.
- **Stand Gezme Değil, Teknik Sohbet:** Sponsor veya gözlemci mühendis çadırına uğradığında "staj var mı?" diye sorma. Bunun yerine **canlı telemetri ekranını, PCB şemanı veya çözdüğün bir saha arızasını** göster ve 2 dakikalık teknik soru sor (ör. *"Yüksek titreşimde IMU sapmasını önlemek için siz sahada hangi mekanik/yazılımsal izolasyonu tercih ediyorsunuz?"*).
- **QR Kodlu Teknik Kart:** Telefon kilit ekranında veya yaka kartının arkasında doğrudan GitHub profiline (veya 60 saniyelik sistem demo videona) giden bir QR kod bulundur.

### C. Yarışma Sonrası "72 Saat Kuralı"
Yarışma bittikten sonraki 3 gün içinde heyecan ve hafıza tazeyken şunları yap:
1. **Teknik Post-Mortem Yazısı Yayınla:** *"Savaşan İHA'da Uçuş Testi Sırasında Karşılaştığımız 3 Kritik Gecikme Sorunu ve Çözümleri"* gibi dürüst, mühendislik derinliği olan bir yazı paylaş (LinkedIn + Medium/GitHub). Hataları nasıl teşhis ettiğini anlatmak, "1. olduk" yazmaktan daha çok CTO çeker.
2. **Sahada Tanıştığın Mühendislere Takip Mesajı At:** *"Çadırda X konusunu konuşmuştuk, bahsettiğim log/demo analizini şu repoda paylaştım"* mesajı, soğuk başvuruyu sıcak referansa çevirir. *(Mesaj şablonları için: [Teknik Lidere Ulaşma & Mülakat Rehberi](../rehber/teknik-lidere-ulasma.md))*

---

## 5. Öğrenciden Savunma Mühendisine: 12 Aylık Eylem Takvimi

Aşağıdaki takvim, 3. veya 4. sınıftaki bir öğrencinin mezuniyetten önce **en az 2 doğrulanabilir saha çıktısı + 1 sanayi bağlantısı** kurması için tasarlanmıştır:

| Dönem | Odak Alanı | Somut Eylem ve Çıktı |
| :--- | :--- | :--- |
| **Eylül – Ekim** | **Hedef & Takım Kurulumu** | Teknik kulvarını seç (Edge-AI / Gömülü-FPGA / RF-Siber). TEKNOFEST takımında **çekirdek teknik rol** (otonomi, aviyonik, RTL, siber) üstlen. GitHub profilini temizle. |
| **Kasım – Aralık** | **TÜBİTAK 2209-B Köprüsü** | [Tüm Şirketler Kataloğu](../tum-sirketler.md) üzerinden 5–8 Teknokent firmasına 2209-B sanayi danışmanlığı teklifi gönder. Çağrı döneminde TYBS üzerinden başvurunu tamamla. |
| **Ocak – Şubat** | **Şartname, ÖTR & CTF Ritmi** | TEKNOFEST güncel şartnamesi açıklandığında kendi alt sisteminin mimarisini (ÖTR) yaz. Siber kulvardaysan HTB/CTFtime üzerinde ayda en az 2 yarışma + 2 write-up çıkar. |
| **Mart – Nisan** | **Prototip & Staj Penceresi** | İlk donanım/yazılım prototipini çalıştır, benchmark ve HIL test videosu çek. [Savunma Kariyer](https://www.savunmakariyer.com) ve hedef alt yüklenicilerin yaz stajı pencerelerine portfolyo linkinle başvur. |
| **Mayıs – Haziran** | **KTR, Saha Testi & 2209-B Ara Çıktı** | Gerçek saha/uçuş/havuz testlerini yap ve telemetri loglarını topla. 2209-B sanayi danışmanına çalışan demoyu sunup yaz stajı veya dönem içi aday mühendislik talep et. |
| **Temmuz – Ağustos** | **Final, Paddock & Mülakat Dönüşümü** | TEKNOFEST finalleri veya STM CTF sürecinde aktif saha diplomasisi yürüt. Yarışma sonrası 72 saat içinde teknik post-mortem yayınla ve 10 hedef teknik lidere doğrudan ulaş. |

### Mezuniyet Öncesi Çıkış Kontrol Listesi (10 Somut Tik)

- [ ] GitHub profilinde demo GIF/videolu, benchmark tablolu en az **3 derin mühendislik reposu** sabitli.
- [ ] TEKNOFEST (veya eşdeğer saha yarışması) projesinde **bireysel olarak sahiplendiğin** en az 1 çalışan alt sistem belgelenmiş.
- [ ] En az **1 kez TÜBİTAK 2209-B** (tercihen Teknokent sanayi danışmanlı) veya **2209-A** projesi yürütülmüş.
- [ ] Siber kulvardaysan **STM CTF / HackMasters / CTFtime** profili ve en az **5 teknik write-up** yayında.
- [ ] **Savunma Kariyer** (`savunmakariyer.com`) profili güncel ve proje linkleriyle zenginleştirilmiş.
- [ ] Yarışma sonrası veya proje geliştirme sürecinden **en az 2 derin teknik post-mortem / blog yazısı** yayınlanmış.
- [ ] Hedef 5–10 Teknokent alt yüklenicisinin teknik liderleriyle (CTO / Team Lead) LinkedIn veya GitHub üzerinden somut teknik temas kurulmuş.
- [ ] Özgeçmiş tek sayfa, jargonsuz ve her maddesi **ölçülebilir metrik + kanıt linki** içeriyor.
- [ ] NDA / OPSEC sınırlarına tam uyum sağlanmış (gizli/kurumsal veri yok, temiz-oda açık kaynak kanıt var).
- [ ] Mezuniyet dönemine girerken **staj veya aday mühendislik** üzerinden en az 1 aktif sanayi referansın hazır.

---

## 🔗 Resmi Kaynaklar ve İlgili Rehberler

### Doğrulanmış Resmi Platformlar
- **TEKNOFEST:** [teknofest.org/tr](https://www.teknofest.org/tr/) · [Yarışmalar](https://www.teknofest.org/tr/yarismalar/)
- **TÜBİTAK Öğrenci & Girişimcilik:** [2209-A](https://www.tubitak.gov.tr/tr/destekler/bideb/ulusal-destek-programlari/2209-a-universite-ogrencileri-arastirma-projeleri-destekleme-programi) · [2209-B](https://www.tubitak.gov.tr/tr/destekler/bideb/ulusal-destek-programlari/2209-b-universite-ogrencileri-sanayiye-yonelik-arastirma-projeleri-destegi-programi) · [1512 BİGG](https://www.tubitak.gov.tr/tr/destekler/girisimcilik/ulusal-destek-programlari/1512-girisimcilik-destek-programi-bigg) · [TYBS](https://tybs.tubitak.gov.tr/) · [PRODİS](https://eteydeb.tubitak.gov.tr/)
- **SSB Milli Yetkinlik Hamlesi:** [Savunma Kariyer](https://www.savunmakariyer.com) · [Savunma Gelişim](https://www.savunmagelisim.com) · [SSB](https://www.ssb.gov.tr)
- **Siber Güvenlik & CTF:** [STM CTF](https://ctf.stm.com.tr) · [HackTheBox](https://www.hackthebox.com) · [TryHackMe](https://tryhackme.com) · [CTFtime](https://ctftime.org)

### Depo İçi İlgili Rehberler
- [📂 Portfolyo ve GitHub Rehberi](../rehber/portfolyo-ve-github-rehberi.md) — Yarışma kodlarını 30 saniyede etkileyen teknik vitrine çevirme.
- [🎯 Teknik Lidere Ulaşma & Mülakat](../rehber/teknik-lidere-ulasma.md) — Teknokent CTO/Team Lead'lerine soğuk mesaj ve mülakat hazırlığı.
- [💡 Açık Kaynak Proje Fikirleri](../rehber/acik-kaynak-proje-fikirleri.md) — 2209-A/2209-B veya bireysel portfolyo için 12 somut savunma proje planı.
- [📋 Tüm Şirketler Kataloğu](../tum-sirketler.md) — 2209-B sanayi danışmanı ve staj hedefleri için 45 doğrulanmış alt yüklenici.
