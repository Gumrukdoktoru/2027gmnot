# 2021–2026 GM & GMY Sınavları — Tekrar Eden Hesap Kalıpları ve Formül Kartları

Bu kılavuz, **2021–2026 GM ve GMY** sınavlarında çözülen **77 aritmetik hesap sorusunun** (`calisma/hesaplama/cozumler_sinav.py`) analiziyle çıkarılan tekrar eden hesap kalıplarını, güncel mevzuat (2026/2027) formüllerini, kritik sınav tuzaklarını, birer çözümlü sınav örneğini ve doğrulanan soru ID listelerini tek yerde toplar.

> **Genel Vergi Hesaplama Sırası (İthalat):**
> `Gümrük Kıymeti (CIF + GK 27)` → `GV / İGV / EMY / Damping / Kültür Fonu / ÇKP` → `Bandrol` → `ÖTV` → `KDV (en son)`
> Her aşamada hesaplanan ithalat vergisi bir sonraki aşamanın matrahına eklenir; hiçbir vergi kendi matrahına girmez.

---

## KART 1 — Gümrük Kıymeti Unsurları (GK 24, 27, 28, 30 & GY 43–56)

### Temel Formül
```text
Gümrük Kıymeti (Satış Bedeli) = Fiilen Ödenen/Ödenecek Fiyat (FOB/EXW/CIF...)
                                + GK 24/3-a (dolaylı ödemeler, satıcı yararına ödemeler)
                                + GK 27 (ilave edilecek unsurlar)
                                − GK 28 & GY 45 (fiyata dahil olup ayrı gösterilen hariç unsurlar)
TL Çevirimi (GK md. 30): Tescil (yükümlülük) tarihindeki TCMB DÖVİZ SATIŞ KURU
(İhracatta ve KKDF'de TCMB DÖVİZ ALIŞ KURU!)
```

### Ekle / Çıkar Master Tablosu

| Gider / Unsur | GK'ya Durumu | Dayanak ve Sınav Tuzağı |
|---|---|---|
| Eşya bedeli, peşin avans, dolaylı ödeme (satıcının borcunu 3. kişiye ödeme), alıcının üstlendiği ihraç ülkesi ihracat vergisi | **EKLE** | GK 24/3-a (`GM-2021-084`, `GM-2024-018`, `GM-2026-042`) |
| Satış komisyonu, tellâliye | **EKLE** | GK 27/1-a-i (`GM-2022-089`, `GM-2024-009`) |
| **Satın alma komisyonu** (ithalatçının yurt dışı temsilcisine ödediği) | **ÇIKAR / EKLEME** | GK 27/4, 28/1-e (GK hariç; **ama KDV/ÖTV matrahına DAHİL!** `GM-2022-094`, `GM-2026-038`) |
| Kapların maliyeti ve ambalaj bedeli (alıcı üstlenirse; satıcı FOB içinde üstlenmişse mükerrer ekleme!) | **EKLE** | GK 27/1-a-ii–iii (`GM-2026-039`, `GM-2026-042`) |
| Bedelsiz/düşük bedelle sağlanan aksam, parça, malzeme, kalıp, alet, tüketilen madde + bunların satıcıya nakliyesi (*assist*) | **EKLE** | GK 27/1-b-i–iii (`GM-2022-096`, `GM-2026-041`) |
| Mühendislik, geliştirme, plan, taslak, yazılım/donanım: **Türkiye dışında** yapılmışsa | **EKLE** | GK 27/1-b-iv (`GM-2023-077`) |
| Mühendislik, plan, taslak, yazılım: **Türkiye'de** yapılmışsa | **ÇIKAR / EKLEME** | GK 27/1-b-iv mefhum-u muhalif (`GM-2022-094`, `GM-2023-077`) |
| **Royalti / lisans** (marka, patent, know-how, satış koşulu dağıtım/tekrar satış — alacaklı TR'de yerleşik olsa dahi!) | **EKLE** | GK 27/1-c, 27/5-b, GY 56/6 (`GM-2025-017`, `GM-2026-039`) |
| **Stopajlı net lisans/royalti ödemesi** | **BRÜTLEŞTİRİP EKLE** | `Brüt = Net / (1 − stopaj oranı)` (`GM-2025-020`) |
| **Türkiye'de çoğaltma hakkı** royalti/lisansı | **ÇIKAR / EKLEME** | GK 27/5-a, GK 28/1-d (`GM-2022-092`, `GM-2025-017`) |
| Tekrar satış/kullanımdan satıcıya intikal eden hâsıla / net kâr payı | **EKLE** | GK 27/1-d (`GM-2023-080`) |
| Giriş liman/yerine kadar nakliye (EXW fabrika–liman dahil), sigorta, yükleme/elleçleme, **ihraç limanı demurajı**, kendi gücüyle gelen geminin yakıt/personel/liman gideri | **EKLE** | GK 27/1-e, 2009/32 Genelge (`GM-2021-085`, `GM-2023-074`) |
| **Belgesiz navlun / sigorta (emsal oranlar)** | **EKLE (%10 / %3 FOB)** | GY 51/9: Navlun belgesizse **FOB × %10**, sigorta belgesizse **FOB × %3** (`GM-2026-037`) |
| Poliçede sınır öncesi/sonrası **ayrılmamış** sigorta | **TAMAMINI EKLE** | GK 28/1-a ("ayırt edilebilmeleri koşuluyla"), GY 51/6 (`GMY-2025-026`) |
| Giriş sonrası yurt içi nakliye, **varış limanı (TR) demurajı**, tahliye, antrepo ardiyesi (ayrı gösterilmişse), serbest bölge depolama (GK 161) | **ÇIKAR / EKLEME** | GK 28/1-a, GK 161, 2009/32 Genelge (GK hariç; **tescil öncesi olanlar KDV matrahına DAHİL!**) |
| İthalat sonrası inşa, kurma, montaj, bakım, teknik yardım | **ÇIKAR / EKLEME** | GK 28/1-b (`GM-2022-092`, `GM-2024-027`) |
| Satış sözleşmesi gereği zorunlu / teslimat öncesi eğitim | **EKLE** *(dikkat: GM-2022-089 çelişkisi!)* | GK 24/3-a (`GM-2021-089` dahil; `GM-2022-089` resmî cevap hariç tuttu — bkz. Banka) |
| Satıcıya ödenen garanti bedeli vs alıcının kendi hesabına yaptığı garanti/reklam/pazarlama | **Satıcıya: EKLE / Kendi hesabına: ÇIKAR** | GK 24/3-a vs GK 24/3-b, GY 43 (`GM-2025-020`, `GM-2026-041`) |
| Yazılı finansman anlaşmasındaki piyasa (cari) seviyesi faiz + BSMV | **ÇIKAR / EKLEME** | GK 28/1-c (`GM-2023-079`, `GM-2025-020`) |
| Alıcı lehine düzeltilen ihraç ülkesi dahili vergisi (faturada ayrı) | **ÇIKAR** | GY 45/1-g (`GM-2022-089`, `GM-2022-091`) |
| İthalat vergileri (TR), temettü, huzur hakkı, gümrük müşavirliği, ithalatçı banka teyit komisyonu, önceki satışlara dayalı özel indirim | **ÇIKAR / EKLEME** *(özel indirim fiyattan düşülmez!)* | GK 28/1-f, GY 43, GY 45 (`GM-2023-079`, `GM-2026-042`) |
| Yazılım yüklü taşıyıcı ortam (CD/disk) | **GV: yalnız taşıyıcı / KDV: yazılım+taşıyıcı** | GY 55 (`GM-2021-081`) |

### Örnek (`GM-2026-037` — Resmî: B = 106.000 TL)
- 100 adet × 1.000 USD FOB = `100.000 TL` (1 USD = 1 TL)
- Yurt dışı navlun = `+3.000 TL`
- Belgesiz sigorta (GY 51/9) = `100.000 × %3 = +3.000 TL`
- KDV dahil ekspertiz (2.000), tescil sonrası fazla mesai (3.000), ardiye (3.000), satın alma komisyonu (1.000) → **GK hariç**
- **Gümrük Kıymeti** = `100.000 + 3.000 + 3.000 = 106.000 TL` (**B**).

### Çıktığı Sınavlar (39 Soru)
`GM-2021-081`, `GM-2021-084`, `GM-2021-085`, `GM-2021-086`, `GM-2021-089`, `GM-2022-089`, `GM-2022-091`, `GM-2022-092`, `GM-2022-094`, `GM-2022-096`, `GM-2022-098`, `GM-2022-100`, `GM-2023-072`, `GM-2023-073`, `GM-2023-074`, `GM-2023-075`, `GM-2023-076`, `GM-2023-077`, `GM-2023-079`, `GM-2023-080`, `GM-2023-081`, `GM-2023-082`, `GM-2024-009`, `GM-2024-010`, `GM-2024-018`, `GM-2024-019`, `GM-2024-023`, `GM-2024-025`, `GM-2024-026`, `GM-2024-027`, `GM-2025-014`, `GM-2025-017`, `GM-2025-020`, `GM-2026-037`, `GM-2026-038`, `GM-2026-039`, `GM-2026-041`, `GM-2026-042`, `GMY-2025-026`

---

## KART 2 — Diğer Kıymet Yöntemleri (GK md. 25)

### Formüller
1. **Aynı / Benzer Eşya Yöntemi (GK 25/2-a,b):** Aynı ülkede üretilen, aynı/yakın tarihte satılan, **aynı ticari düzey ve miktardaki** (gerekirse fiyat listesiyle miktar düzeltmesi yapılan) emsal birim fiyat × ithal miktarı.
2. **Hesaplanmış Kıymet Yöntemi (GK 25/2-d):**
   ```text
   Hesaplanmış Kıymet = Malzeme + İmalat maliyeti + Bedelsiz gönderilen girdiler (GK 27/1-b)
                        + Mutat kâr ve genel giderler (ihraç ülkesi üreticilerinin)
                        + Türkiye'deki giriş yerine kadar nakliye, sigorta, yükleme/elleçleme (GK 27/1-e)
   ```

### Örnek (`GM-2023-083` — Resmî: C = 19.500 USD)
- 300 adet eşya için aynı eşya satıcısının fiyat listesi: 1–100 adet: 75 $, 101–200 adet: 70 $, **201 ve üstü: 65 $**.
- Aynı miktar kademesi (300 ≥ 201) seçilir → `300 × 65 = 19.500 USD` (**C**).

### Çıktığı Sınavlar (3 Soru)
`GM-2021-086`, `GM-2021-088`, `GM-2023-083`

---

## KART 3 — Kullanılmış Taşıt / Bedelsiz Otomobil Amortismanı (GK 167, 2009/15481 BKK, 2025/06 Genelge)

### Formüller (3 Kural)
Önce varsa faturada ayrı gösterilen **ihraç ülkesi KDV'si** (`Fiyat / (1 + KDV)`) ve **diplomatik indirim** düşülür. Ardından:
1. **Model yılı = Fatura yılı** (0 yaş alım): Model yılı için amortisman yok; izleyen 1. yıl **%20**, takip eden her yıl **%10** (6. yıl dahil, normal/doğrusal yöntem — azalan bakiye DEĞİL!).
2. **Fatura yılı − Model yılı = 1 yıl** (1 yıldan fazla değil): **Fatura yılı dahil** olmak üzere ilk yıl **%20**, izleyen her yıl **%10** (6. yıl dahil).
3. **Fatura yılı − Model yılı > 1 yıl** (kullanılmış alım): **Fatura yılı hariç**, fatura yılından ithal yılına kadar geçen her yıl için **%10** (6. yıl dahil).
4. **6 yaşından eski taşıtlar (7+ yaş):** Model yılı kıymetinin **%20'si** doğrudan gümrük kıymeti alınır (toplam %80 amortisman tavanı).

### Örnekler (İki Kritik Fark)
- **`GM-2025-016` (Fark = 1 yıl, Resmî: D = 6.000 TL):** 2022 model, 2023 fatura (`10.000 TL`), 2025 ithal → Fatura yılı dahil 2023 (%20) + 2024 (%10) + 2025 (%10) = %40 düşüm → `10.000 × (1 − 0,40) = 6.000 TL`.
- **`GMY-2025-025` (Fark = 2 yıl > 1, Resmî: D = 8.000 TL):** 2021 model, 2023 fatura (`10.000 TL`), 2025 ithal → Fatura yılı hariç 2024 (%10) + 2025 (%10) = %20 düşüm → `10.000 × (1 − 0,20) = 8.000 TL`.

### Çıktığı Sınavlar (5 Soru)
`GM-2022-091`, `GM-2023-084`, `GM-2024-022`, `GM-2025-016`, `GMY-2025-025`

---

## KART 4 — İthalatta KDV Matrahı & KDVK 21/ç (24.07.2025 Değişikliği) + Gözetim KDV Yasağı

### Formül (3065 s. KDVK md. 21)
```text
KDV Matrahı =
  (a) Gümrük Kıymeti (vergiye esas değer)
+ (b) İthalat sırasında ödenen her türlü vergi, resim, harç ve paylar
      (GV + İGV + EMY + Damping + Kültür Fonu + ÇKP + Bandrol + KKDF + ÖTV(II/III/IV) + Damga V.)
+ (c) Beyannamenin tescil tarihine kadar yapılan diğer gider ve ödemelerden VERGİLENDİRİLMEYENLER
      (tescil öncesi ardiye, tescil öncesi fazla mesai, TR boşaltma limanı demurajı [2009/32],
       tahliye, memur yolluğu, satın alma komisyonu, GK 207 gecikme zammı, kur/fiyat farkı)
+ (ç) [24.07.2025 — 7555 s.K. İLE EKLENDİ!]
      4760 s. ÖTVK md. 16/4 uyarınca TEMİNAT KARŞILIĞI ithal edilen ÖTV (I) sayılı liste mallarında
      TEMİNATIN HESAPLANMASINA ESAS ÖTV TUTARI!

KDV = KDV Matrahı × KDV Oranı
```

### Kritik Tuzaklar ve Güncel Değişiklikler
- **KDVK 21/ç Kırılması (24.07.2025):** `GM-2025-015`'te (30.11.2025) resmî cevap eski kuralda kalmıştı (`3.200 TL`), oysa güncel mevzuat **6.200 TL** verir. **GM-2026-043** yeni kuralı eksiksiz uygulayarak (`12.800 / 16.800 TL`, resmî **D**) bunu teyit etti!
- **KDV Matrahına GİRMEYENLER:** Tescil **sonrası** ardiye ve fazla mesai, yurt içi nakliye, Türkiye'de KDV ödenerek faturalandırılmış hizmetler (KDV'li gümrük müşavirliği, KDV'li tahlil/ekspertiz, KDV istisnasından vazgeçilerek KDV faturalanan ardiye).
- **7846 sayılı CK (24.11.2023) — Gözetim KDV İndirim Yasağı:** Gözetim kıymetine ulaşmak için eklenen ve tevsik edilemeyen (yurt dışı gider) farka + bu farka isabet eden GV'ye ilişkin ödenen KDV **indirilemez** (`GM-2024-029`).
- **2 No'lu KDV Mahsubu:** Beyan edilmeyen royaltinin KDV'si 2 no'lu beyannameyle vergi dairesine ödenmişse, gümrükte yalnız **ek GV + (ek GV × KDV oranı)** tahakkuk ve ceza matrahına girer (`GM-2025-014`).

### Örnek (`GM-2026-038` — Resmî: B = 120.600 TL)
- GK = `106.000 TL` (S37), GV (%10) = `10.600 TL`, EMY (100 × 10 $) = `1.000 TL`
- Tescil öncesi ardiye = `3.000 − 1.000 = 2.000 TL` (dahil)
- Satın alma komisyonu = `1.000 TL` (yurt dışı vergilendirilmemiş → KDVK 21/c dahil)
- KDV dahil ekspertiz (2.000) ve tescil sonrası fazla mesai (3.000) / ardiye (1.000) → hariç
- **KDV Matrahı** = `106.000 + 10.600 + 1.000 + 2.000 + 1.000 = 120.600 TL` (**B**).

### Çıktığı Sınavlar (25 Soru)
`GM-2021-081`, `GM-2021-082`, `GM-2021-083`, `GM-2021-087`, `GM-2021-090`, `GM-2022-090`, `GM-2022-094`, `GM-2023-073`, `GM-2023-076`, `GM-2023-078`, `GM-2023-082`, `GM-2024-010`, `GM-2024-025`, `GM-2024-029`, `GM-2025-012`, `GM-2025-014`, `GM-2025-015`, `GM-2025-019`, `GM-2026-036`, `GM-2026-038`, `GM-2026-040`, `GM-2026-043`, `GM-2026-044`, `GM-2026-045`, `GM-2026-046`

---

## KART 5 — ÖTV Hesaplamaları: (I) Maktu + Teminat, (III-A) İçki, (III-B) Sigara, (II)/(IV) Nispi

### Formüller
1. **ÖTV (I) Sayılı Liste (Akaryakıt/Solvent — Maktu, ÖTVK md. 16/4 & KDVK 21/ç):**
   ```text
   Teminata Bağlanan ÖTV(I) = Miktar (kg / litre) × Maktu Tutar  [Gümrükte TAHSİL EDİLMEZ, TEMİNATA BAĞLANIR!]
   KDV Matrahı (24.07.2025 sonrası) = GK + GV + Teminata Bağlanan ÖTV(I)
   Gümrükçe Tahsil Edilecek Toplam = GV + KDV   (ÖTV(I) nakden tahsil edilmediği için toplama eklenmez!)
   ```
2. **ÖTV (II) ve (IV) Sayılı Listeler (Nispi, ÖTVK md. 11/3):**
   ```text
   ÖTV Matrahı = Hesaplanacak ÖTV hariç KDV matrahını oluşturan unsurlar
   ÖTV = ÖTV Matrahı × ÖTV Oranı
   ```
   - *Bayi istisnası (ÖTVK 1/1-b):* Motorlu araç ticareti yapanların **satmak üzere** (II) sayılı liste kayıt/tescile tabi araç ithalatında gümrükte **ÖTV doğmaz** (`GM-2023-078`).
   - *Sınav komisyonu doktrini (`GM-2022-094` & `GM-2025-012`):* KDV'si yurt içinde ödenen tescil öncesi gideri (KDV'li ardiye / TR planı) KDV matrahından hariç tutup ÖTV matrahına dahil etmiştir (teorik ÖTVK 11/3 tartışması için Banka'ya bkz.).
3. **ÖTV (III-A) Alkollü İçkiler (Nispi vs Asgari Maktu — Büyük Olanı Al):**
   ```text
   Nispi ÖTV = ÖTV Matrahı × Nispi Oran
   AMV (Bira)   = Alkol Derecesi × Litre × AMV Tutarı
   AMV (Şarap)  = Litre × AMV Tutarı
   AMV (Viski / Yüksek Alkollü) = Litre × (Alkol Derecesi / 100) × AMV Tutarı   [100 cl = 1 litre]
   Ödenecek ÖTV = max(Nispi ÖTV, AMV)
   ```
4. **ÖTV (III-B) Sigara / Tütün (Perakende Satış Fiyatı Esası + Maktu Eklemesi):**
   ```text
   Nispi ÖTV = Toplam Perakende Satış Tutarı × Nispi Oran   (CIF ve GV kullanılmaz!)
   AMV       = Toplam Dal (veya puroda gram) × AMV Tutarı
   Maktu (MV)= Paket Sayısı (sigara 20'li / puro 50 gr / makaron 50'li) × MV Tutarı
   Toplam ÖTV = max(Nispi ÖTV, AMV) + MV
   ```

### Örnek (`GM-2026-043` — Yeni KDVK 21/ç ile ÖTV(I), Resmî: D = 12.800 / 16.800 TL)
- CIF = `20.000 TL`, 2.000 litre, ÖTV(I)-(A) = `20 TL/L`, GV = `%20`, KDV = `%20`
- GV = `20.000 × %20 = 4.000 TL`
- Teminata bağlanan ÖTV(I) = `2.000 × 20 = 40.000 TL` (tahsil edilmez)
- **KDV Matrahı (KDVK 21/ç)** = `20.000 + 4.000 + 40.000 = 64.000 TL` → **KDV** = `64.000 × %20 = 12.800 TL`
- **Gümrükçe Tahsil Edilecek Toplam** = `4.000 + 12.800 = 16.800 TL` (**D**). *(Eski kural: 4.800 / 8.800 → çeldirici A!)*

### Çıktığı Sınavlar
- **ÖTV Maktu / AMV (4 Soru):** `GM-2022-093`, `GM-2022-097`, `GM-2025-015`, `GM-2026-043`
- **ÖTV Nispi (9 Soru):** `GM-2021-082`, `GM-2021-087`, `GM-2022-093`, `GM-2022-094`, `GM-2022-097`, `GM-2023-078`, `GM-2024-025`, `GM-2025-012`, `GM-2026-036`

---

## KART 6 — EMY, İGV ve Nispi ↔ Min-Max Maktu Karşılaştırması

### Formüller
1. **İGV (İlave Gümrük Vergisi) & Nispi EMY:**
   ```text
   İGV = Gümrük Kıymeti × İGV Oranı   (A.TR ile gelen 3. ülke menşeli eşyada menşe belgesi yoksa doğar)
   EMY (nispi) = Gümrük Kıymeti × EMY Oranı
   EMY (maktu) = Miktar (adet / kg / ton) × Birim EMY Tutarı  [Eksik kıymet beyanında maktu EMY değişmez!]
   ```
   *(İGV ve EMY, GK md. 3/8-a–9 gereği gümrük/ithalat vergisidir: KDV matrahına ve GK 234 ceza matrahına DAHİLDİR.)*
2. **Min–Max Maktulu Nispi Vergi Kuralı (İRK Listeleri):**
   ```text
   Nispi = Gümrük Kıymeti × Nispi Oran
   Min   = Miktar × Asgari Maktu Tutar
   Max   = Miktar × Azami Maktu Tutar
   Uygulanacak Vergi = min(max(Nispi, Min), Max)
     • Nispi < Min         → Min uygulanır
     • Min ≤ Nispi ≤ Max   → Nispi uygulanır
     • Nispi > Max         → Max uygulanır
   ```

### Örnek (`GM-2024-024` — Min–Max, Resmî: B = 110 Avro)
- 1. Kalem (100 adet, 1.000 EUR, `%10, min 0,5 / max 0,8 EUR/adet`): Nispi = `100`, Min = `50`, Max = `80` → Nispi > Max → **80 EUR**.
- 2. Kalem (100 adet, 200 EUR, `%10, min 0,3 / max 0,8 EUR/adet`): Nispi = `20`, Min = `30`, Max = `80` → Nispi < Min → **30 EUR**.
- Toplam GV = `80 + 30 = 110 EUR` (**B**).

### Çıktığı Sınavlar
- **EMY (3 Soru):** `GM-2025-013`, `GM-2026-038`, `GM-2026-046`
- **İGV (6 Soru):** `GM-2022-099`, `GM-2023-078`, `GM-2024-025`, `GM-2026-044`, `GM-2026-045`, `GMY-2022-087`
- **Min–Max Maktu (2 Soru):** `GM-2022-099`, `GM-2024-024`

---

## KART 7 — Gümrük Cezaları: GK 234, GK 235, GK 241 ve Sorumluluk (İştirak / Müteselsil)

### Formüller
1. **GK md. 234 — Vergi Kaybına Neden Olan İşlemler (KDVK md. 51 ile KDV dahildir!):**
   - **234/1-a (Tarife/Unsur Farkı):** Vergi farkı **%5'i aşıyorsa** → `Ceza = Vergi Farkı × 3`
   - **234/1-b (Noksan Kıymet Beyanı):** Eşik aranmaksızın → `Ceza = Vergi Farkı × 3`
   - **234/1-c (Gümrük Vergisinden Muaf Eşyada Fark):** → `Ceza = Vergi Farkı / 2` (KDV farkı dahil)
   - **234/4 (Genel Yönetim Kapsamındaki Kamu İdareleri — 5018 I/II):** 234/1–3 yerine **GK md. 241/1** uygulanır (`GMY-2025-024`).
   - **234/6 (Alt Sınır Kuralı):** 234. maddeye göre hesaplanan ceza, **GK md. 241/1 tutarından az olamaz** → `Ceza = max(Hesaplanan, GK_241_1)`.
   - *Dikkat:* **Kültür Fonu**, Damga Vergisi, ticari Bandrol, DFİF gümrük vergisi sayılmaz → 234 ceza ve uzlaşma matrahına **girmez** (`GM-2021-082`).
2. **GK md. 235 — Gümrüklenmiş Değer Esaslı Cezalar:**
   ```text
   Gümrüklenmiş Değer (ithal, GK 3/26 & 5607 md. 2/1-b) = CIF (Gümrük Kıymeti) + Gümrük Vergileri
   Gümrüklenmiş Değer (ihraç)                            = FOB + Gümrük Vergileri
   • 235/1-a (İthali yasak eşya):            Fark vergiler + Gümrüklenmiş Değer × 4
   • 235/1-c (Lisans/izin/uygunluk eksik):   Gümrüklenmiş Değer × 2
   • 235/2-a (İhracı yasak eşya):            Gümrüklenmiş Değer × 2
   • 235/3   (Geçici ithalat / DİR / GKAİR ihlali — GK 238): Gümrüklenmiş Değer × 2 (genel)
   ```
3. **GK md. 241 — Usulsüzlük Cezaları (YDO ile Her Yıl Güncellenir):**
   ```text
   Ceza = Yılın GK 241/1 Tutarı × Kat (1, 2, 4, 6 veya 8 kat)
   • 241/1 tutarları: 2022 = 235 TL | 2023 = 523 TL | 2024 = 828 TL | 2025 = 1.191 TL
   • 241/3-b (GK 24 ilişkisi beyan edilmemesi): 2 kat → 2024'te 2 × 828 = 1.656 TL
   ```
4. **Vergi Aslı vs İdari Para Cezasında Sorumluluk:**
   - **Vergi aslı (ek tahakkuk):** GK 181/2, 192 → **Müteselsil tek borç** (biri veya bölüşerek toplam 1 kez ödenince kapanır — `GMY-2022-087`).
   - **İdari para cezası (iştirak):** 5326 s.K. md. 14/1 → **Cezaların şahsiliği** (ithalatçı ve gümrük müşaviri **ayrı ayrı** tam ceza öder — `GMY-2024-085`).

### Örnek (`GM-2026-046` — Noksan Kıymet + Maktu EMY, Resmî: D = 2.385 TL)
- 200 kamera: beyan `5 $` (1.000 TL), gerçek `20 $` (4.000 TL); GV `%15`, EMY `2 $/adet` (maktu!), KDV `%10`, 1 $=1 TL.
- Beyan vergileri: GV `150` + EMY `400` + KDV `(1.000+150+400)×%10 = 155` → Toplam `705 TL`.
- Gerçek vergiler: GV `600` + EMY `400` (değişmez!) + KDV `(4.000+600+400)×%10 = 500` → Toplam `1.500 TL`.
- Vergi farkı = `1.500 − 705 = 795 TL` → GK 234/1-b ceza = `795 × 3 = 2.385 TL` (**D**).

### Çıktığı Sınavlar
- **GK 234 (11 Soru):** `GM-2021-082`, `GM-2021-083`, `GM-2022-095`, `GM-2023-069`, `GM-2025-013`, `GM-2025-014`, `GM-2026-044`, `GM-2026-045`, `GM-2026-046`, `GMY-2024-085`, `GMY-2025-024`
- **Eksik Kıymet Cezası (6 Soru):** `GM-2022-095`, `GM-2023-069`, `GM-2025-013`, `GM-2025-014`, `GM-2026-045`, `GM-2026-046`
- **GK 241 Usulsüzlük (2 Soru):** `GMY-2024-026`, `GMY-2025-024`
- **Gümrüklenmiş Değer / GK 235 (Hesap: 2 Soru + Bilgi):** `GM-2026-040`, `GMY-2023-045` *(bilgi/kat soruları: `GMY-2022-042`, `GMY-2025-032`, `GMY-2025-082`)*

---

## KART 8 — Pişmanlık / Kendiliğinden Bildirim (GK 234/3), Peşin Ödeme İndirimi, Uzlaşma ve Zamanaşımı

### Formüller
1. **Kendiliğinden Bildirim İndirimi (GK md. 234/3 — güncel %10!):**
   ```text
   İdarece tespit edilmeden ÖNCE yükümlü kendiliğinden bildirirse:
   Ceza = Normal GK 234 Cezası × %10   (Eski oran %15 idi — çeldiricilerde sık çıkar!)
   Koşul: Başka bir gümrük idaresi/birimce aynı aykırılık önceden tespit edilmemiş olmalıdır (GM-2023-069)!
   Alt sınır (GK 234/6): max(Normal Ceza × %10, GK 241/1 Tutarı)
   ```
2. **Peşin Ödeme İndirimi (5326 s. Kabahatler K. md. 17/6):**
   ```text
   Tebliğden itibaren kanun yoluna başvurmadan 15 gün içinde ödenirse:
   Ödenecek Ceza = Ceza × (3 / 4)   [%25 (1/4) indirim]
   YASAK (GK 244 & Uzlaşma Yön.): UZLAŞILAN cezalarda %25 peşin ödeme indirimi UYGULANMAZ! (GM-2023-068)
   ```
3. **Tahakkuk Zamanaşımı (GK md. 197/2 & 231/1):**
   - Yükümlülüğün doğduğu tarihten itibaren **3 yıl** içinde tebliğ edilmeyen vergi ve ona bağlı para cezası zamanaşımına uğrar (`GM-2021-083`, `GM-2024-023`).
4. **İhracat Bedeli Yurda Getirme Süresi (TCMB İhracat Genelgesi md. 5/5):**
   - Sözleşme vadesi **180 günü aşıyorsa**: `Azami Süre = Vade + 90 gün` (`GM-2025-062`: 200 + 90 = 290 gün).

### Örnek (`GM-2026-045` — GK 234/3 Kendiliğinden Bildirim, Resmî: C = 256.000 / 76.800 TL)
- Beyan edilmeyen `500.000 TL` ödeme idarece tespit öncesi bildirilmiş; GV `%6`, İGV `%20`, KDV `%20`.
- Ek GV = `30.000`, Ek İGV = `100.000`, Ek KDV = `(500.000 + 30.000 + 100.000) × %20 = 126.000` → **Ek Vergi = 256.000 TL**.
- Normal 3 kat ceza = `256.000 × 3 = 768.000 TL` → GK 234/3 (%10) = **76.800 TL** (**C**). *(Eski %15 = 115.200 → çeldirici D!)*

### Çıktığı Sınavlar
- **Pişmanlık / Kendiliğinden Bildirim (4 Soru):** `GM-2022-095`, `GM-2023-069`, `GM-2026-045`, `GMY-2025-024`
- **Peşin Ödeme İndirimi (2 Soru):** `GM-2021-083`, `GM-2023-068`
- **Uzlaşma (2 Soru):** `GM-2021-082`, `GM-2023-068`
- **Zamanaşımı / Süre Hesabı (3 Soru):** `GM-2021-083`, `GM-2024-023`, `GM-2025-062`

---

## KART 9 — Tek ve Maktu Vergi (2009/15481 BKK md. 61–63 — 07.01.2026 Güncel Oranları!)

### Formül ve Güncel Oranlar (07.01.2026 / 33130 R.G., yürürlük 06.02.2026)
```text
1) Yolcu beraberi hediyelik eşya (BKK md. 61 & 63/1):
   Muafiyet limiti: 15 yaş üstü = 430 Avro | 15 yaş altı = 150 Avro
   • Limit aşılırsa (tek başına ≤ 1.500 Avro):
     Vergiye Esas Tutar = Eşya Kıymeti − Muafiyet Limiti (430 veya 150 Avro)
     Tek ve Maktu Vergi = Vergiye Esas Tutar × Oran
   • Tek başına kıymeti > 1.500 Avro: Normal ithalat vergileri uygulanır (BKK md. 63/2).

2) Güncel Tek ve Maktu Vergi Oranları (BKK md. 62/1–4 — 06.02.2026 itibarıyla):
   • AB ülkelerinden doğrudan gelirse:              %30
   • Diğer ülkelerden (AB dışı) gelirse:            %60  (2026 öncesi sınavlarda %30 idi!)
   • ÖTV (IV) sayılı liste eşyası ise:              + %20 ilave (AB → %50, Diğer → %80)
   • Kişisel kullanıma mahsus kitap/basılı yayın (≤ 1.500 Avro): %0
   • Posta/hızlı kargo kapsamı: Gerçek kişi ilaç/takviye gıda (rapor/reçete ile ≤ 1.500 Avro);
     Tüzel kişi ticari olmayan (≤ 22 Avro); ağırlık sınırı brüt 30 kg.
```

### Örnek (`GM-2023-035` — BKK md. 63/1 Kuralı)
- 15 yaş üstü yolcu, AB dışı ülkeden `630 Avro` kıymetinde ticari olmayan eşya getiriyor:
  - Muafiyet düşümü: `630 − 430 = 200 Avro` (630'un tamamına vergi uygulanması **YANLIŞTIR**!)
  - Sınav yılı (2023) oranıyla (%30): `200 × %30 = 60 Avro` (şıkta yanlış olarak `630 × %30 = 189 Avro` verilmişti).
  - **Güncel 2026 oranıyla (%60):** `200 × %60 = 120 Avro`.

### Çıktığı Sınavlar (Bilgi / Önerme Soruları)
`GM-2022-070`, `GM-2023-035`, `GM-2024-007`, `GM-2025-077`, `GMY-2025-068`, `GMY-2026-083`, `GMY-2026-085` *(2021–2026 dönemindeki tek ve maktu vergi soruları salt bilgi/önerme tipinde sorulmuş olup `HESAP_DEGIL` olarak sınıflandırılmıştır; 2027'de yeni %30/%60/+%20 oranlarıyla doğrudan hesap sorusu potansiyeli yüksektir).*

---

## KART 10 — Antrepo Götürü Teminatı, GK 207 Gecikme Zammı, KKDF ve Kısmi Muafiyet

### Formüller
1. **Antrepo Götürü Teminatı (GY md. 527/2 — Güncel vs 2022–2023 Tutarları!):**
   - Açık + kapalı antrepo alanı (veya tank antrepoda **hacim m³**) esas alınır; saha alanı dikkate alınmaz!
   - Artan kesirli kısım bir üst dilime **yukarı tamamlanır** (`math.ceil`).
   ```text
   • 2022–2023 Sınav Tutarları:
     İlk 1.000 m² (veya 2.000 m³) = 1.000.000 TL | Her ilave dilim = 500.000 TL | Üst sınır = 20.000.000 TL
   • GÜNCEL GY md. 527/2 Tutarları (2024 değişikliği sonrası):
     İlk 1.000 m² (veya 2.000 m³) = 3.000.000 TL | Her ilave dilim = 1.000.000 TL | Üst sınır = 40.000.000 TL
   Formül (güncel): min(3.000.000 + ceil(max(0, Alan − 1.000) / 1.000) × 1.000.000, 40.000.000)
   ```
2. **GK md. 207 Gecikme Zammı (Şartlı Muafiyet → Serbest Dolaşıma Giriş, Nakdî Dışı Teminat):**
   ```text
   Gecikme Zammı = Teminata Bağlanan Başlangıç Vergisi × (Ay × Aylık GZ Oranı)
   KDV Matrahı (KDVK 21/c) = GK + GV + Gecikme Zammı   (Gecikme zammı KDV matrahına GİRER!)
   Tahsili Gereken Vergiler Toplamı = GV + Yeni KDV    (Gecikme zammı vergi değildir, ayrıca alınır)
   ```
3. **Kısmi Muafiyetli Geçici İthalat (GK md. 133/1):**
   ```text
   Aylık Tahsilat = Serbest Dolaşımda Alınacak Vergiler × %3 × Kalınan Ay Sayısı (kesirler tam ay)
   Teminat        = Toplam Vergi − Ödenen Tutar
   ```
4. **KKDF (6 sayılı KKDF Tebliği):**
   ```text
   Mal mukabili / vadeli akreditif / kabul kredili ödemede (yalnız vadeli kısım için!):
   KKDF = Fatura Bedeli (vadeli kısım) × TCMB DÖVİZ ALIŞ KURU × %6   (KDV ve ÖTV matrahına DAHİL!)
   ```

### Örnek (`GM-2025-019` — GK 207 Gecikme Zammı, Resmî: C = 3.264 TL)
- GK = `10.000 TL`, GV `%10` = `1.000 TL`, başlangıç KDV `%20` = `(10.000+1.000)×%20 = 2.200 TL` → teminat = `3.200 TL`.
- 4 ay × `%2,5` GK 207 gecikme zammı = `3.200 × %10 = 320 TL`.
- Yeni KDV matrahı = `10.000 + 1.000 + 320 = 11.320 TL` → KDV = `2.264 TL`.
- Tahsili gereken **vergiler toplamı** = `1.000 + 2.264 = 3.264 TL` (**C**).

### Çıktığı Sınavlar
- **Teminat / Götürü Teminat (5 Soru):** `GM-2022-041`, `GM-2023-099`, `GM-2025-015`, `GM-2025-019`, `GM-2026-043`
- **Faiz / Gecikme Zammı (2 Soru):** `GM-2023-079`, `GM-2025-019`
- **KKDF (1 Soru):** `GM-2021-087`
- **Döviz Kuru Çevirimi (17 Soru):** `GM-2021-082`, `GM-2021-083`, `GM-2021-084`, `GM-2021-085`, `GM-2021-087`, `GM-2021-089`, `GM-2021-090`, `GM-2022-089`, `GM-2022-094`, `GM-2022-097`, `GM-2023-072`, `GM-2023-073`, `GM-2026-037`, `GM-2026-038`, `GM-2026-039`, `GM-2026-040`, `GM-2026-046`
