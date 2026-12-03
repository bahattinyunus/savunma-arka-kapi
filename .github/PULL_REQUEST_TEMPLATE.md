## 📋 Değişiklik Özeti

<!-- Yaptığınız değişikliği (eklenen/güncellenen şirket veya iyileştirme) kısaca açıklayın. -->

## 🏷️ Değişiklik Türü

- [ ] Yeni şirket ekleme (`data/companies/<kategori>.json`)
- [ ] Mevcut şirket bilgisi güncelleme / düzeltme
- [ ] Dokümantasyon veya şablon güncellemesi
- [ ] Betik / CI / web arayüzü iyileştirmesi

## 🔗 İlgili Issue

<!-- Varsa ilgili Issue numarasını bağlayın (Örn: Closes #12) -->
Closes #

## ✅ Zorunlu Kontrol Listesi

PR göndermeden önce lütfen aşağıdaki kontrolleri tamamlayın:

- [ ] JSON dosyası geçerli sözdizimine sahip ve proje veri şemasına uygun (`data/companies/<kategori>.json`).
- [ ] `python scripts/validate_data.py` komutu yerel ortamda hatasız geçti.
- [ ] `python scripts/build_catalog.py` çalıştırıldı ve üretilen katalog dosyaları (`docs/site/companies.json`) güncel.
- [ ] Şirketin resmi web sitesi (ve varsa kariyer/LinkedIn bağlantısı) kontrol edildi ve erişilebilir.
- [ ] Eklenen şirket yetenek/portfolyo odaklılık veya çevik Ar-Ge kriterlerini karşılıyor (spam/reklam içermiyor).
- [ ] **OPSEC Kontrolü:** Gizli, tasnifli, hizmete özel veya NDA kapsamındaki hiçbir bilgi paylaşılmadı; tüm bilgiler kamuya açık (OSINT) kaynaklara dayanıyor.
