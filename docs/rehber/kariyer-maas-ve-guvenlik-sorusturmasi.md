# 💼 Kariyer, Ücret Yapısı ve Güvenlik Soruşturması (KGB) Gerçekleri Rehberi

Portfolyonu hazırladın, teknik lidere doğrudan ulaştın, mülakatları geçtin ve masada bir iş teklifi var. Tebrikler — ancak savunma sanayiinde **kapıdan içeri girmek sadece ilk aşamadır.**

Teknokent koridorlarındaki bir alt yükleniciden gelen teklifi nasıl okuyacaksın? Brüt/net ve Teknokent vergi istisnası eline geçen parayı nasıl etkiler? Sözleşmedeki rekabet yasağı (non-compete) ve fikri mülkiyet (IP) maddelerinde nelere dikkat etmelisin? Kişi Güvenlik Belgesi (KGB) süreci iş değiştirme takvimini nasıl etkiler? Ve en önemlisi: **2–3 yıl sonra buradan nereye sıçrayabilirsin?**

Bu rehber, kulaktan dolma efsaneler yerine **gerçekçi, şeffaf ve tamamen halka açık bilgilere dayalı** bir karar çerçevesi sunar.

> [!IMPORTANT]
> **OPSEC ve Sorumluluk Notu:** Bu rehberdeki tüm bilgiler yalnızca **halka açık yasal çerçevelere** (ör. 4691 sayılı Teknoloji Geliştirme Bölgeleri Kanunu, 5202 sayılı Savunma Sanayii Güvenliği Kanunu genel esasları) ve açık sektör dinamiklerine dayanır. Hiçbir kurumun gizli veya iç prosedürü paylaşılmamıştır. Vergi, bordro ve iş sözleşmesi maddeleri için hukuki/mali danışmanlık yerine geçmez; kritik imza kararlarında gerektiğinde bir iş hukuku veya mali müşavir uzmanına danışın.

---

## 1. Alt Yüklenici vs. Ana Yüklenici: Gerçekçi Karşılaştırma

Savunma sanayiinde sık yapılan hata, alt yüklenicileri "ikinci sınıf alternatif" olarak görmektir. Oysa iki yapının **optimizasyon hedefleri farklıdır**. Bir mühendis olarak kariyerinin hangi evresinde olduğuna göre hangisinin sana daha yüksek kaldıraç sağlayacağını net görmelisin.

| Kriter | Alt Yüklenici / Teknokent Firması (30–250 Kişi) | Ana Yüklenici Devler (2.000+ Kişi) |
| :--- | :--- | :--- |
| **Giriş Filtresi** | GitHub, çalışan prototip, mülakat performansı, saha tecrübesi. | Yeni mezunlarda katı YKS sıralaması, üniversite ve 3.00+ GNO filtreleri. |
| **Sorumluluk Hızı** | **Çok yüksek.** İlk 3–6 ayda uçtan uca bir alt sistemin (kart, düğüm, sürücü, algılama hattı) sahibi olursun. | **Daha yavaş.** İlk 1–2 yıl geniş bir sistemin dar bir modülü, test/dokümantasyon veya süreç adımlarıyla başlar. |
| **Teknoloji Yığını Esnekliği** | **Yüksek.** Modern C++20, ROS2, TensorRT, Python, Linux RT, güncel FPGA araçları daha hızlı benimsenir. | **Daha katı.** Uzun ömürlü programlar nedeniyle eski araç zincirleri ve katı onay süreçleri yaygındır (ancak sertifikasyon derinliği yüksektir). |
| **Süreç ve Standartlar** | Çevik ve ürün odaklı; kritik projelerde MIL-STD/DO-178C/DO-254 süreçleri uygulanır ama bürokrasi daha hafiftir. | V-Model, yoğun sistem mühendisliği dokümantasyonu, kapsamlı kalite ve konfigürasyon yönetimi. |
| **Ücret ve Yan Hak Dengesi** | **Teknokent vergi istisnası** sayesinde net maaş rekabetçidir; kritik rol üstlenen mühendiste maaş sıçraması hızlıdır. Kurumsal yan haklar daha sadedir. | Standartlaşmış ücret bantları, 13–16 maaş (ikramiye) yapıları, güçlü kurumsal yan haklar (kreş, servis ağı, yüksek ÖSS kapsamı). |
| **Saha ve Ürün Görünürlüğü** | Geliştirdiğin kodun/donanımın sahada uçtuğunu, yüzdüğünü veya çalıştığını bizzat test ekibinde görürsün. | Büyük platformun belirli bir parçasında çalışırsın; tüm sistemi uçtan uca görmek yıllar alabilir. |
| **Yan Proje ve Açık Kaynak** | Şirket politikasına göre daha esnek olabilir; ancak sözleşmedeki IP/NDA sınırları mutlaka yazılı netleştirilmelidir. | Genellikle katı kurumsal politikalar ve ön onay mekanizmaları bulunur. |

### Teknokent Gelir Vergisi İstisnası Avantajı (4691 Sayılı Kanun)

Türkiye'deki savunma sanayii alt yüklenicilerinin büyük çoğunluğu **ODTÜ Teknokent, Bilkent Cyberpark, Hacettepe Teknokent, Teknopark İstanbul, İTÜ ARI Teknokent, Yıldız Teknopark** gibi Teknoloji Geliştirme Bölgeleri (TGB) içinde yer alır.

Halka açık mevzuat (4691 sayılı Kanun) kapsamında Ar-Ge, tasarım ve yazılım personelinin bölge içindeki çalışmalarına yönelik **gelir vergisi stopaj teşviki ve damga vergisi istisnası** uygulanır. Bunun mühendis açısından pratik anlamı şudur:

1. **Daha Yüksek Brüt-Net Verimi:** Teknokent dışındaki bir şirkette yılın ikinci yarısında artan gelir vergisi dilimleri (ör. %27, %35) brüt anlaşmalarda eline geçen net maaşı ciddi oranda eritirken, Teknokent teşviki kapsamındaki Ar-Ge personeli için vergi yükü çok daha avantajlıdır.
2. **Brüt vs. Net Kıyaslama Tuzağı:** Teknokent dışından gelen daha yüksek bir *brüt* teklif, yıl ortalamasında Teknokent içindeki bir tekliften daha düşük *net* gelir bırakabilir. Kıyaslamayı her zaman **12 aylık toplam net nakit** üzerinden yap.
3. **Uzaktan Çalışma Oranı Gerçeği:** Teknokent vergi teşviklerinden yararlanabilmek için mevzuat gereği belirli oranlarda **bölge içinde (ofiste)** çalışma şartı aranır (buna savunma projelerindeki donanım laboratuvarı ve kapalı ağ gereksinimleri de eklenir). Bu yüzden Teknokent savunma firmalarının çoğu tam ofis veya haftada 1–2 gün evden hibrit çalışır.

### Yan Proje ve Açık Kaynak Katkısı Dinamikleri

Açık kaynak projelerinle işe girdin; peki işe başladıktan sonra GitHub'a kod atmaya devam edebilir misin?

- **Temiz Oda (Clean-Room) Kuralı:** İş bilgisayarında, iş saatlerinde veya işteki projelerden edinilen mimari/veri/kod parçalarıyla kişisel repo **asla** geliştirme.
- **Şirket İçi Açık Kaynak Kültürü:** Bazı çevik alt yükleniciler (özellikle ROS2, PX4, Zephyr, Linux çekirdeği kullananlar) mühendislerinin açık kaynak ekosistemine katkı sunmasını destekler. Mülakatta bunu doğrudan sor: *"Mesai dışında, şirketin ürün alanıyla çakışmayan açık kaynak projelere katkı sunma konusunda yaklaşımınız nedir?"*
- **Önceki Çalışmalar (Prior Inventions):** İşe girmeden önce geliştirdiğin halka açık GitHub repolarını kayıt altında tut; sözleşmede belirsizlik varsa bunların işe başlamadan önce üretildiğini yazılı olarak belirtmek en sağlıklı yoldur.

---

## 2. Ücret ve Teklif Değerlendirme Kontrol Listesi

Bir teklifi sadece "aylık maaş" satırına bakarak kabul etme veya reddetme. Savunma sanayiinde gerçek paket; **yıllık toplam net gelir + yan haklar + teknik büyüme hızı + sözleşme riskleri** toplamıdır.

### A. Ücret ve Bordro Yapısı

- **Brüt mü, Net mi?** Teklif brüt ise, yılın ilk ayı ile son ayı arasında vergi dilimi nedeniyle ne kadar fark oluşacağını (Teknokent istisnası uygulanıp uygulanmadığını) sor. En sağlıklı soru: *"Bu teklif kapsamında 12 ayda elime geçecek toplam ortalama net tutar nedir?"*
- **Maaş Sayısı ve İkramiye:** Teklif 12 maaş mı, yoksa yılda 13, 14 veya 16 maaş (çift maaş / ikramiye) şeklinde mi? Kıyaslarken tüm tutarı 12'ye bölerek aylık efektif geliri hesapla.
- **Prim Mekanizması:** "Proje primi / yıl sonu performans primi var" deniyorsa bunun sözleşmede yazılı kriterlere mi bağlı olduğunu yoksa tamamen yönetim inisiyatifinde mi olduğunu öğren. Yazılı olmayan primi kesin gelir hesabına katma.
- **Zam ve Enflasyon Güncelleme Periyodu:** Ücret artışları yılda 1 kez mi (Ocak), 2 kez mi (Ocak & Temmuz) yapılıyor?
- **Resmi Bordro Şeffaflığı (Kritik Kırmızı Bayrak):** Maaşının tamamının resmi bordroda gösterildiğinden emin ol. *"Asgari ücret resmi, kalanı elden/prim"* tarzı kayıt dışı uygulamalar hem hukuken sakıncalıdır hem de kıdem tazminatı, emeklilik, kredi ve kurumsal güvenilirlik açısından **kesin ret sebebidir**.

### B. Yan Haklar ve Çalışma Koşulları

- **Çalışma Modeli:** Tam ofis mi, hibrit mi? Hibritse haftada kaç gün uzaktan çalışma hakkı var ve bu hak deneme süresinden sonra mı başlıyor?
- **Ulaşım ve Yemek:** Teknokent servis ağı evine yakın geçiyor mu? Servis yoksa yol/yakıt desteği var mı? Yemekhane veya günlük yemek kartı tutarı güncel piyasa koşullarıyla uyumlu mu?
- **Sağlık Sigortası:** Özel Sağlık Sigortası (ÖSS) veya Tamamlayıcı Sağlık Sigortası (TSS) sunuluyor mu? Ne zaman başlıyor (ilk gün mü, deneme süresi sonrası mı)?
- **Eğitim, Konferans ve Yüksek Lisans Desteği:** Teknik kurs, sertifika, konferans veya kitap bütçesi var mı? Özellikle kampüs içi Teknokent firmalarında **yüksek lisans / doktora ders izni** (haftada yarım/tam gün) çok değerli bir yan haktır.
- **Saha Testi, Mesai ve Harcırah:** Savunma projelerinde şehir dışı poligon, deniz veya uçuş testlerine gidilebilir. Saha günlerinde günlük harcırah, konaklama standardı ve hafta sonu çalışmalarında **fazla mesai ücreti veya telafi izni** nasıl işliyor?

### C. Sözleşme Maddeleri: Rekabet Yasağı, IP ve Cezai Şart

Teklif kabul aşamasında heyecanla sözleşmeyi okumadan imzalama. İş sözleşmesini en az 24–48 saat önceden incelemek istemek tamamen profesyonel ve doğal bir haktır.

- **Rekabet Yasağı (Non-Compete):** Türk Borçlar Kanunu çerçevesinde rekabet yasağı maddelerinin geçerliliği yer, süre ve konu bakımından makul sınırlarla ilişkilidir. Ancak pratikte bazı sözleşmelerde *"Ayrıldıktan sonra 2 yıl boyunca Türkiye'deki hiçbir savunma şirketinde çalışamaz"* gibi aşırı geniş ifadeler bulunabilir. Böyle bir madde görürsen, kapsamın sadece doğrudan çalıştığın dar ürün/müşteri alanıyla sınırlandırılmasını talep et; gerekirse bir hukukçuya danış.
- **Fikri Mülkiyet (IP) Maddeleri:** Şirket kaynakları ve mesai saatleriyle ürettiğin her şeyin şirkete ait olması standarttır. Ancak *"Çalışanın mesai dışında kendi imkanlarıyla ürettiği tüm yazılımlar da şirkete aittir"* gibi aşırı kapsayıcı maddelere dikkat et. Mevcut açık kaynak projelerini sözleşme öncesi şeffafça paylaş.
- **Gizlilik Sözleşmesi (NDA):** Savunma sektöründe NDA **zorunlu ve doğaldır**. NDA, şirketin ve projelerin gizli bilgisini korur; senin sektörde başka bir yerde çalışmanı engellemez. NDA ile rekabet yasağını birbirine karıştırma.
- **Minimum Çalışma Süresi / Eğitim Cezai Şartı:** Yurtdışı veya yüksek maliyetli sertifikalı bir eğitim verilmediği halde tek taraflı ağır tazminat içeren "X yıl ayrılamazsın" maddelerine karşı temkinli ol.

### ✅ İmza Öncesi Hızlı Kontrol Listesi

- [ ] 12 aylık toplam net nakit (maaş + yazılı ikramiye) ve Teknokent vergi durumu netleştirildi.
- [ ] Zam periyodu (yılda 1 veya 2 kez) ve performans değerlendirme süreci öğrenildi.
- [ ] Maaşın tamamının resmi bordro üzerinden yatırılacağı teyit edildi.
- [ ] Hibrit/ofis düzeni, yemek, servis/yol ve sağlık sigortası (ÖSS/TSS) detayları yazılı teklifte yer alıyor.
- [ ] Saha testi harcırahı, mesai/telafi izni ve yüksek lisans/eğitim desteği konuşuldu.
- [ ] Sözleşme taslağı imza öncesi okundu; rekabet yasağı (non-compete), IP ve cezai şart maddeleri kontrol edildi.
- [ ] Deneme süresi (genellikle 2 ay) ve ihbar süreleri net olarak anlaşıldı.

---

## 3. Güvenlik Soruşturması ve Kişi Güvenlik Belgesi (KGB) — Halka Açık Temel Bilgiler

Savunma sanayiine ilk kez girecek mühendislerin kafasındaki en gizemli ve kaygı yaratan konulardan biri **Güvenlik Soruşturması** ve **Kişi Güvenlik Belgesi (KGB)** süreçleridir. Bu konuyu abartmadan, panik yapmadan ama hafife de almadan **halka açık temel çerçevesiyle** anlamak iş geçiş planlamanı korur.

### Neden Var?

Savunma sanayii projeleri ulusal güvenlik açısından kritik teknolojiler, gizlilik dereceli dokümanlar, askeri standartlar ve kontrollü tesisler içerir. Türkiye'de **5202 sayılı Savunma Sanayii Güvenliği Kanunu** ve ilgili mevzuatın genel çerçevesi uyarınca; gizlilik dereceli projelerde görev alacak veya Tesis Güvenlik Belgesi (TGB) kapsamındaki kontrollü alanlara erişecek personel için **Kişi Güvenlik Belgesi (KGB)** ve yasal prosedürler çerçevesinde güvenlik soruşturması / arşiv araştırması süreçleri işletilir.

> [!TIP]
> **Her alt yüklenici veya her pozisyon KGB gerektirmez.** Pek çok Teknokent firması çift-kullanımlı (dual-use) teknolojiler, ticari robotik/otonomi veya gizlilik derecesiz alt modüller geliştirir. KGB genellikle yalnızca gizlilik dereceli proje veya tesis erişimi gerektiğinde devreye girer. Mülakatta *"Bu pozisyon için KGB süreci gerekiyor mu ve süreç işe girişten önce mi sonra mı başlatılıyor?"* diye sormak son derece normaldir.

### Süreç Ne Kadar Sürebilir? (İşe Başlama ve Geçiş Planlaması)

Halka açık sektör tecrübelerine göre en önemli gerçek şudur: **Bu süreç şirketlerin kontrolünde değildir; yetkili resmi kurumların inceleme ve iş yükü takvimine bağlıdır.**

- Süreç kimi zaman **birkaç hafta** içinde sonuçlanabildiği gibi, başvuru yoğunluğuna bağlı olarak **2 ila 6 ay** (bazen daha uzun) sürebilir.
- Şirketler bu bekleme dönemini genellikle iki modelden biriyle yönetir:
  1. **Önce Onay, Sonra Başlangıç:** Teklif verilir, süreç başlatılır ve sonuç gelene kadar iş başı yapılmaz.
  2. **Gizlilik Derecesiz Alanda Başlangıç:** Aday hemen işe başlar; onay çıkana kadar açık/ticari Ar-Ge, simülasyon, test altyapısı veya gizlilik derecesiz modüllerde çalışır.

> [!WARNING]
> **Altın İstifa Kuralı:** Eğer hâlihazırda bir işin varsa ve yeni şirket *"onay gelmeden giriş yapmıyoruz"* modelini uyguluyorsa, **kesinleşmiş yazılı teklif ve net işe başlama onayı almadan mevcut işinden istifa etme.** İş değişikliği veya yeni mezun geçişinde olası 1–3 aylık bekleme penceresine karşı nakit tamponunu (acil durum bütçeni) önceden planla.

### Dijital Ayak İzi ve Belge Doğruluğu Farkındalığı

Gizli veya kurumsal iç kriterler hakkında spekülasyon yapmak doğru değildir; ancak her mühendisin kontrol edebileceği **iki temel profesyonel hijyen kuralı** vardır:

1. **Belge ve Beyan Doğruluğu:**
   - CV'nde, başvuru formlarında ve resmi beyanlarında eğitim tarihlerin, önceki iş/staj sürelerin, adres ve kimlik bilgilerin **birebir tutarlı ve eksiksiz** olsun.
   - Küçük görünen tarih uyuşmazlıkları, eksik adres bilgileri veya unutulan kayıtlar sürecin gereksiz yere uzamasına yol açabilir.
   - Özgeçmişinde "abartılmış" pozisyon, sahte süre veya yapmadığın bir proje bulunmasın.

2. **Dijital Ayak İzi ve OPSEC Alışkanlığı:**
   - Savunma sektöründe çalışmayı hedefleyen bir mühendis olarak herkese açık platformlarda (GitHub, LinkedIn, X/Twitter, forumlar, bloglar) **profesyonel ve hukuka uygun** bir iz bırak.
   - Daha önce staj yaptığın veya çalıştığın yerlere ait **iç ağ ekran görüntüleri, proje kod adları, tesis fotoğrafları, NDA kapsamındaki kod veya donanım şemalarını** kesinlikle paylaşma.
   - Kişisel GitHub, e-posta ve LinkedIn hesaplarında **2FA (İki Faktörlü Doğrulama)** ve parola yöneticisi kullan; hesap güvenliği mühendislik disiplininin parçasıdır.

---

## 4. Kariyer Sıçrama Stratejisi: 2–3 Yıllık Yol Haritası

Savunma alt yüklenicisine girmek bir "son durak" değil, **en yüksek öğrenme eğrisine sahip fırlatma rampasıdır.** İlk 2–3 yılını bilinçli yönetirsen, üçüncü yılın sonunda önünde üç çok güçlü kariyer yolu açılır.

```mermaid
flowchart TD
    A["Yıl 0: Arka Kapı Giriş — Alt Yüklenici / Teknokent Firması"] --> B["Yıl 0–1: İlk Sistem Sahipliği — Uçtan Uca Modül ve Saha Testleri"]
    B --> C["Yıl 1–2: Derin Uzmanlık — Kritik Alt Sistem Lideri ve Standartlar"]
    C --> D["Yol A: Alt Yüklenicide Sıçrama (Kıdemli / Teknik Lider / Sistem Mimarı)"]
    C --> E["Yol B: Ana Yükleniciye Deneyimli Geçiş (YKS ve GNO Filtresi Artık Yok)"]
    C --> F["Yol C: Kendi Niş Girişimin (TÜBİTAK 1512 BİGG / Teknogirişim)"]
```

### Faz 1 (Yıl 0–1): Hızlı Öğrenme ve İlk Sistem Sahipliği

- **Sadece ticket kapatma, sistemi anla:** Kendi yazdığın C++ düğümünün veya PCB sürücüsünün öncesindeki sensörü ve sonrasındaki aktüatörü de öğren.
- **Saha testlerine gönüllü ol:** Masa başında çalışan kodun sahada sıcaklık, titreşim, RF paraziti veya paket kaybı altında nasıl kırıldığını gören mühendis, sadece ofiste kalan mühendisten 3 kat hızlı olgunlaşır.
- **Kişisel Mühendislik Günlüğü (Brag Document) Tut:** Gizli bilgi, kod adı veya müşteri verisi **içermeden**, sadece genel mühendislik başarını not al *(Örn: "Gömülü telemetri hattında gecikmeyi %45 düşürdüm", "HIL test otomasyonuyla regresyon süresini 2 günden 20 dakikaya indirdim")*.

### Faz 2 (Yıl 1–2): Kritik Bileşen Liderliği ve Savunma Standartları

- **Ekibin "sorulacak kişisi" (Go-to Engineer) ol:** Bir alt sistemin mimarisini baştan sona sahiplen (örn. RTOS sürücü katmanı, ROS2 navigasyon/otonomi çekirdeği, FPGA DSP bloğu, SDR modem veya CI/HIL altyapısı).
- **Savunma mühendisliği dilini öğren:** Kod yazmak tek başına kıdem getirmez. **ICD (Interface Control Document)** yazmayı, gereksinim takibini, konfigürasyon yönetimini ve alanına göre **MISRA C/C++, DO-178C, DO-254, MIL-STD-810/461** gibi standartların temel mantığını sahada deneyimle.
- **Müşteri ve entegrasyon toplantılarına katıl:** Ana yüklenici veya son kullanıcı mühendisleriyle arayüz (interface) konuşmak, hem sistem mühendisliği bakış açını geliştirir hem de sektörde güçlü bir teknik ağ (network) kurmanı sağlar.

### Faz 3 (Yıl 2–3): Üç Güçlü Kariyer Yolu

İki ila üç yılın sonunda elinde artık diplomasından bağımsız, **sahada doğrulanmış bir savunma mühendisliği geçmişi** vardır. Bu noktada üç stratejik seçenekten birini seçebilirsin:

#### 1. Yol A — Alt Yüklenicide Kıdemli Mühendis / Teknik Lider / Sistem Mimarı Olmak
- Büyüyen bir Teknokent şirketinde ilk dönemlerden itibaren kritik sistemleri sırtlayan mühendisler, büyük kurumlarda 8–10 yıl sürecek **Teknik Lider (Tech Lead), Yazılım/Sistem Mimarı veya Ar-Ge Müdürü** rollerine 3–4 yıl içinde ulaşabilir.
- Teknik kararların merkezinde kalırsın; maaş artışı, proje primi veya şirket içi kâr/hisse paylaşımı gibi kaldıraçlar bu aşamada devreye girer.

#### 2. Yol B — Ana Yükleniciye Deneyimli Geçiş (YKS / GNO Filtresi Artık Kalkar!)
- Sektörün en çok gözden kaçırılan gerçeği: ASELSAN, ROKETSAN, TUSAŞ, HAVELSAN, BAYKAR gibi ana yüklenicilerin katı YKS sıralaması ve 3.00+ GNO filtreleri ağırlıklı olarak **yeni mezun (0–1 yıl)** havuzunu elemek içindir.
- 2–3 yıl boyunca bir alt yüklenicide bizzat o ana yüklenicilerin platformlarına entegre edilen alt sistemleri geliştirdiysen, **deneyimli mühendis (experienced hire)** süreçlerinde artık kimse YKS sıralamana bakmaz. Konuşulan tek şey **hangi sistemi ayağa kaldırdığın, hangi standartlarla çalıştığın ve kimlerin sana referans olduğudur.**
- Üstelik alt yüklenici projesinde birlikte entegrasyon yaptığın ana yüklenici takım liderleri, çoğu zaman seni doğrudan kendi ekiplerine davet eden ilk kişiler olur.

#### 3. Yol C — TÜBİTAK 1512 BİGG ile Kendi Niş Savunma / Derin-Teknoloji Girişimini Kurmak
- Alt yüklenicide 2–3 yıl çalışmanın en büyük gizli avantajı, **sektörün dışarıdan görünmeyen gerçek darboğazlarını** bizzat yaşamaktır: yerli test/HIL araçları, niş sensör/RF alt bileşenleri, sentetik veri ve simülasyon altyapıları, gömülü güvenlik veya otonomi alt modülleri gibi alanlarda yüzlerce çözülmemiş problem vardır.
- Halka açık devlet destek mekanizmaları — özellikle **TÜBİTAK 1512 BİGG (Bireysel Genç Girişim)** programı, KOSGEB Ar-Ge/İnovasyon destekleri, Teknokent ön kuluçka merkezleri ve SAHA İstanbul / SSB girişimcilik programları — küçük ama teknik olarak güçlü bir ekibin ilk prototipi ve şirketleşmeyi finanse etmesini mümkün kılar.
- **Etik ve Hukuki Kırmızı Çizgi:** Kendi girişimini kurarken eski işvereninin gizli bilgilerine, kodlarına, müşteri listesine ve IP haklarına **%100 saygı göster**. Eski şirketinin ürününü kopyalamak yerine, ekosistemin genelinde ihtiyaç duyulan yatay veya niş bir mühendislik problemine odaklan.

---

> **İlgili Rehberler:**
> - Kapıdan içeri girmek için portfolyonu güçlendir: [Portfolyo ve GitHub Rehberi](./portfolyo-ve-github-rehberi.md)
> - Teknik liderlere doğrudan ulaş ve mülakata hazırlan: [Teknik Lidere Ulaşma & Mülakat Rehberi](./teknik-lidere-ulasma.md)
> - Hangi kulvarda derinleşeceğini planla: [Teknik Yol Haritası](./teknik-yol-haritasi.md)
> - 45 doğrulanmış şirketi incele: [Tüm Şirketler Kataloğu](../tum-sirketler.md)
