---
name: gumruk-2027-sinav-motoru
description: >-
  Gümrük Müşavirliği (GM) ve Gümrük Müşavir Yardımcılığı (GMY) 2027 sınavları için
  deneme sınavı üretimi, Python hesaplama/bütünlük doğrulaması, bağımsız kaynak
  denetimi, mevzuathabercisi güncellik taraması ve ısı haritası güncelleme iş akışı.
  Kullanıcı yeni GM/GMY denemesi, günlük sıcak madde sorusu, hesaplama testi veya
  mevzuat güncellik denetimi istediğinde bu skill'i kullan.
---

# Gümrük 2027 Sınav Motoru & Güncellik Denetimi

Bu skill, Gümrük Doktoru 2027 notları (`2027gmnot`, `2027gmynot`) ve `mevzuathabercisi`
verisi üzerinde tekrarlanabilir, Python doğrulamalı ve bağımsız denetimli sınav/soru
üretim prosedürünü tanımlar.

## Sabit Başvuru Dosyaları
- Güncel 2027 tutarlar ve Çift Atlas ağırlıkları: [guncel_2027_referans.md](./references/guncel_2027_referans.md)
- Otomatik deneme & eski tutar denetleyici: [deneme_kontrol.py](./scripts/deneme_kontrol.py)
- Ana çalışma klasörü (varsayılan): `C:\Users\u_cet\.gemini\antigravity\scratch\gumruk-2027`

---

## İş Akışı 1: 2027 Güncel Deneme Sınavı Üretimi (GM veya GMY — 100 Soru)

1. **Referansı oku:** [guncel_2027_referans.md](./references/guncel_2027_referans.md) içindeki 2027 tutarları (GK 241: 1.909 TL, GY 500: 6.046M / 60.587M, fazla çalışma: 176/415/651 TL, gecikme zammı %3,2 / tecil faizi %29, KDVK 21/ç, 04.12.2026 Sonradan Kontrol, 2009/15481 md. 62 & 126) ve konu ağırlıklarını esas al.
2. **Kaynak doğrulama zorunluluğu:** Her sorunun hükmünü yazmadan önce `2027gmnot/` veya `2027gmynot/` notlarında ara (`python araclar/ara.py "kelime1" "kelime2" --baglam 3`). Ezberden tarife pozisyonu, fasıl notu veya tutar yazma.
3. **Soru kuralları:**
   - 5 şıklı (`A`–`E`), tek kesin doğru cevap, şık dağılımı dengeli (`20 A, 20 B, 20 C, 20 D, 20 E`; en fazla 2 ardışık aynı harf).
   - GM için ~%30, GMY için ~%35 olumsuz kök (`yanlıştır` / `değildir` / `yer almaz`).
   - Her sorunun altında gerekçeli çözüm ve kesin mevzuat/madde dayanağı bulunmalı.
   - GMY denemesi: S1–S20 GY/GK (5 Türkçe, 5 Matematik, 5 İnkılap Tarihi, 5 Anayasa) + S21–S100 Gümrük Mevzuatı.
   - GM denemesi: 100 Gümrük sorusu (en az 18–19 Tarife-Sınıflandırma, 10–12 Vergi/Kıymet Hesaplama, 2026–2027 güncel değişiklikler ve `eksikler/` modüllerinden en az 5 soru).
4. **Python Hesaplama Testi (zorunlu):**
   - Tüm aritmetik/vergi/ceza/matematik soruları için ayrı bir `*_test.py` dosyası yaz; her soruyu fonksiyonla hesapla ve şıkla birebir eşleştir. `TAMAM` oranı %100 olmadan bir sonraki adıma geçme.
5. **Otomatik Yapı & Eski Tutar Kontrolü:**
   ```powershell
   python "<skill_dir>\scripts\deneme_kontrol.py" "<deneme_dosyasi.md>"
   ```
   100 soru bütünlüğü, 5 şık, A–E dengesi ve eski tutar kalıntılarını (`1.494`, `4.730.000`, `%3,7`, `%39`, `2012/3305`) kontrol et.
6. **Bağımsız Denetim (zorunlu):**
   - Ayrı bir alt ajan (`invoke_subagent` / `research` veya `self`) başlat: *"Bu denemeyi başka bir ajan yazdı. En az 15 soruyu (tüm hesaplama, 2027 mevzuat ve 5 tarife sorusunu) notlardan kontrol et; çift doğru şık, eski tutar veya hatalı madde varsa listele."*
   - Bulunan her hatayı düzeltip `deneme_kontrol.py` ve `*_test.py` testlerini tekrar koş.

---

## İş Akışı 2: `mevzuathabercisi` Güncellik Kontrolü

1. `mevzuathabercisi` deposunu güncelle (`git -C mevzuathabercisi pull --ff-only`) ve `mevzuathabercisi/js/data.js` içindeki yeni tarihli gümrük, dış ticaret, vergi, lojistik ve depolama haberlerini çıkar.
2. Her yeni haberi `ISI_HARITASI.md` içindeki sıcak maddelerle (özellikle ilk 89 ana madde ve 82 ortak çekirdek) çapraz eşleştir.
3. Notta henüz işlenmemiş değişiklikler için:
   - `GUNCELLIK_DENETIMI.md` tablosuna yeni satır ekle,
   - İlgili not maddesinin altına `> ⚠️ **[Tarih — Dayanak]:** ...` güncelleme kutusu öner veya uygula,
   - Etkilenen eski çıkmış sınav sorularını "Dikkat Kutusu"na al.

---

## İş Akışı 3: Günlük Sıcak Madde Soru Paketi (Otomasyon / `/schedule` İçin)

1. `calisma/kart_sistemi/veri/cekirdek_kartlar.json` ve `ISI_HARITASI.md` içinden günün tarihine göre deterministik olarak **10 sıcak madde** seç (en az 2'si 2027 yeni/değişen hüküm, en az 3'ü olumsuz köklü tuzak, GM için en az 1 hesaplama).
2. Her soru için 5 şıklı özgün soru üret; varsa sayısal hesabı Python ile doğrula.
3. Çıktıyı iki bölümde ver: (a) çözümsüz 10 soru, (b) ayrı alt bölümde cevap anahtarı + 2027 güncel mevzuat dayanağı.
