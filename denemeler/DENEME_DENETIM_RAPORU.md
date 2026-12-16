# 2027 GÜNCEL GM & GMY DENEME SINAVLARI VE TUZAK KATALOĞU — BAĞIMSIZ DENETİM RAPORU

**Denetim Tarihi:** 16 Aralık 2026  
**Denetlenen Ürünler:**
1. `calisma\bolum_b\denemeler\GM_2027_GUNCEL_DENEME_100.md` (`_gm_p1.md` + `_gm_p2.md` tek dosyada birleştirildi ve normalize edildi)
2. `calisma\bolum_b\denemeler\GMY_2027_GUNCEL_DENEME_100.md`
3. `calisma\bolum_b\denemeler\gm_2027_hesap_test.py` & `gmy_2027_mat_test.py`
4. `calisma\bolum_b\TUZAK_KATALOGU.md`

**Dayanak Kaynaklar:** `2027gmnot\*.md`, `2027gmynot\*.md`, `calisma\GUNCELLIK_DENETIMI.md`, `veri\eslesme\*.jsonl`, `araclar\ara.py` ve Python 3.13 doğrulama betikleri.

---

## 1. Yönetici Özeti

| Kontrol Başlığı | GM 2027 Deneme (`GM_2027_GUNCEL_DENEME_100.md`) | GMY 2027 Deneme (`GMY_2027_GUNCEL_DENEME_100.md`) | Durum |
|---|---:|---:|:---:|
| **Soru Sayısı (1..100 kesintisiz)** | **100** (1..100 eksiksiz) | **100** (1..100 eksiksiz) | ✅ TAMAM |
| **Her Soruda 5 Şık (A–E) ve Tek Cevap** | 100/100 (eksik/tekrar yok) | 100/100 (eksik/tekrar yok) | ✅ TAMAM |
| **Tablo ↔ Çözüm Cevap Eşleşmesi** | 100/100 birebir eşleşti | 100/100 birebir eşleşti | ✅ TAMAM |
| **Şık Dağılımı (A / B / C / D / E)** | **20 / 20 / 20 / 20 / 20** | **20 / 20 / 20 / 20 / 20** | ✅ TAM DENGELİ |
| **Maksimum Ardışık Aynı Cevap** | **2** (3+ seri yok) | **2** (3+ seri yok) | ✅ TAMAM |
| **Olumsuz Kök Oranı** | ~43/100 (%43) | 37/100 (%37) | ✅ UYGUN |
| **Python Matematik/Hesap Testleri** | `gm_2027_hesap_test.py`: **12/12 TAMAM** (+ S32 bağımsız doğrulandı) | `gmy_2027_mat_test.py`: **19/19 TAMAM** (+ 100 soru bütünlük testi) | ✅ %100 TAMAM |
| **2027 Güncel Tutar/Hüküm Uyumluluğu** | 0 eski tutar sızıntısı (eski tutarlar yalnızca bilinçli çeldirici/açıklama) | 0 eski tutar sızıntısı (eski tutarlar yalnızca bilinçli çeldirici/açıklama) | ✅ GÜNCEL |
| **Bulunan ve Doğrudan Düzeltilen Hata / İyileştirme** | **3 doğrudan düzeltme** (S32, S52, S69) + **birleştirme/normalizasyon** | **2 doğrudan düzeltme** (S75 çift yanlış riski, S48 çözüm ifadesi) | ✅ DÜZELTİLDİ |
| **`TUZAK_KATALOGU.md` Denetimi** | **1 kritik mevzuat hatası (2 satır)** doğrudan düzeltildi (`GY md. 76/3`: 50 gün ↔ 1 ay) | Tüm 2027 tutarları (Seri No: 219, %3,2/%29, 17,8270 TL, 600 kg/30.000€, 1.500€ md. 62) doğrulandı | ✅ DÜZELTİLDİ |

---

## 2. GM Parçalarının Birleştirilmesi ve Yapısal Denetim

### 2.1. Birleştirme İşlemi (`_gm_p1.md` + `_gm_p2.md` → `GM_2027_GUNCEL_DENEME_100.md`)
- İki ayrı ajan tarafından üretilen `_gm_p1.md` (S1–S50, `**Soru N.**` ve `- **SN — Doğru Cevap: X**` formatlı) ve `_gm_p2.md` (S51–S100, `**N.**` ve `### N. Cevap: **X**` formatlı) tek, tutarlı ve tertipli bir sınava birleştirildi: `calisma\bolum_b\denemeler\GM_2027_GUNCEL_DENEME_100.md`.
- Birleştirilmiş dosyada:
  1. Başlıkta tam **2026–2027 mevzuat güncellik künyesi** ve **13 bölümlük konu dağılım tablosu** (S1–S100),
  2. Ortada **kesintisiz S1–S100 sorular** (yeknesak `**Soru N.**` biçiminde),
  3. Sonda **100 soruluk Toplu Cevap Anahtarı Tablosu** (20×5 ızgara) ve **Ayrıntılı Çözümler & Mevzuat Dayanakları** (yeknesak `**SN — Cevap: X**` biçiminde) yer almaktadır.

### 2.2. Otomatik Yapısal ve Python Doğrulama Sonuçları
- **`gm_2027_hesap_test.py`:** S51–S62 arası 12 hesaplama sorusunun tamamı (`Decimal` hassasiyetle + 5 benzersiz şık kontrolüyle) **12/12 TAMAM** verdi. Ayrıca Bölüm 1 içindeki hesaplama sorusu **S32** (GY md. 527: `40M + 8M + 6M + 3M + 3M = 60M × %75 = 45.000.000 TL`) bağımsız olarak doğrulandı.
- **`gmy_2027_mat_test.py`:** S6–S10 genel yetenek matematiği, Seri No: 219 2027 tutarları (%27,83 YDO) ve Gümrük Mevzuatı içindeki 13 sayısal soru (S39, S41, S46, S50, S54, S56, S57, S58, S59, S80, S89, S94, S95) + 100 soru bütünlük/denge testi dahil **TÜM DOĞRULAMALAR BAŞARILI (%100 TAMAM)** verdi.
- **Eski Tutar/Hüküm Regex Taraması:** `GM_2027_GUNCEL_DENEME_100.md`, `GMY_2027_GUNCEL_DENEME_100.md` ve `TUZAK_KATALOGU.md` üzerinde 18 kalıplı eski tutar taraması (`1.494 TL`, `1.191 TL`, `4.730.000 TL`, `47.397.000 TL`, `138/325/510 TL`, `%3,7`, `%39`, `%18/%8`, `30/22/150 Avro`, `300 kg / 15.000 Avro`, `2012/3305`, `2014/17`, `defterdarlık`, `25.000 TL`, `14,4937 TL`, `%25,49`, `20.000.000 TL`, `27.03.2027`) çalıştırıldı. Her iki sınavda da doğru cevaplarda veya normatif hükümlerde eski tutar sızıntısı **bulunmadı** (tüm eşleşmeler bilinçli çeldirici veya karşılaştırma açıklamasıdır).

---

## 3. Bulunan ve Doğrudan Düzeltilen Hatalar (6 Bulgu)

| # | Dosya / Konum | Bulunan Hata / Çelişki | Kaynak Kanıtı (`ara.py` / Mevzuat) | Uygulanan Doğrudan Düzeltme |
|---:|---|---|---|---|
| **1** | `TUZAK_KATALOGU.md` (Satır 229 & Satır 332 — Bölüm 2.1 #7 & Bölüm 5 #23) | **KRİTİK MEVZUAT HATASI:** GY md. 76/3 özet beyan süre uzatımında gerekçe belirtme eşiği *"50 GÜN (eski kural 1 aydı!)"* olarak **ters** yazılmıştı (`GUNCELLIK_DENETIMI.md` Bölüm 3 #16'daki yanlış yorumdan devralınmış). Bu ifade hem yürürlükteki yönetmelikle hem de GM S15 ve GMY S24 cevaplarıyla doğrudan çelişiyordu. | `2027gmnot/GUMRUK_MEVZUATI_TUMU.md:15499` (GY md. 76/3): *"Bir ayı aşan süre uzatım taleplerinde, bu talebin gerekçesinin belirtilmesi şarttır."* + `veri/eslesme/GMY_2021.jsonl` (`GMY-2021-036`): *"GY 76/3'teki 'Bir ayı aşan' ibaresi [sınav sorusunda] 'Elli günü aşan' olarak değiştirilmiştir."* | Her iki satırda kural **1 ay / 30 gün** olarak düzeltildi ve *"50 gün"* ifadesinin klasik sınav çeldiricisi olduğu açıkça belirtildi. *(Not: `GUNCELLIK_DENETIMI.md` #16 da bu bakımdan not düşülmelidir.)* |
| **2** | `GMY_2027_GUNCEL_DENEME_100.md` (Soru 75 — B ve C şıkları) | **ÇİFT YANLIŞ / EKSİK NİTELEME HATASI:** S75 (*"hangisi yanlıştır?"*, cevap: D) içindeki B şıkkı (*"sahipli yakalamalarda %25 + %75"*) ve C şıkkı (*"sahipsiz yakalamalarda %50"*) genel kaçak eşya için değil yalnızca silah/mermi için geçerli oranları tür belirtmeden vermişti. Genel kaçak eşyada oranlar %50 (tek seferde) ve %25 olduğundan B ve C şıkları genel anlamda yanlış okunabiliyordu. | `2027gmnot/kaçakçılık.md:677` (5607 md. 23/1-a) & `:1933-1946` (İkramiye Yön. md. 19/1–2): Sahipli %25+%75 ve sahipsiz %50 oranları **yalnızca 6136/12 silah-mermi (md. 23/1-a)** içindir; genel kaçak eşyada sahipli %50, sahipsiz %25'tir. | B ve C şıklarına açıkça *"5607 sayılı Kanunun 23/1-a maddesi kapsamındaki 6136 sayılı Kanun silah ve mermi yakalamalarında"* nitelemesi eklenerek tek kesin yanlış şık (D) garantiye alındı. |
| **3** | `GM_2027_GUNCEL_DENEME_100.md` (Soru 52–53 ortak metin) | **HUKUKİ İFADE HATASI:** Öncül veride *"Eşya için sigorta yaptırılmamış ve herhangi bir sigorta belgesi ibraz edilmemiştir"* yazıp çözümde GY md. 51/9 uyarınca %3 emsal sigorta (`6.000 TL`) eklenmişti. Oysa fiilen hiç sigorta yaptırılmamış eşyada sigorta bedeli sıfırdır; %3 emsal sigorta yalnızca poliçe ibrazının imkânsız olduğu ve yükümlünün talep ettiği hâllerde uygulanır. | `2027gmnot/GUMRUK_MEVZUATI_TUMU.md:16407` (GY md. 51/9): *"sigorta poliçesinin ibrazının imkansız olduğu veya kabul edilebilir nitelikte bulunmadığı hallerde... vergi kaybı söz konusu olmaması ve yükümlünün talep etmesi halinde, ithal eşyasının FOB kıymetinin % 3'ünün sigorta bedeli olarak... eklenebilir."* | Ortak metindeki ilgili madde *"sigorta poliçesi ibraz edilememiş olup, yükümlü vergi kaybı bulunmaması kaydıyla GY md. 51/9 uyarınca emsal sigorta (%3) uygulanmasını yazılı olarak talep etmiştir"* şeklinde düzeltildi (S52 = 225.000 TL [B], S53 = 256.500 TL [D] sayısal olarak korundu). |
| **4** | `GM_2027_GUNCEL_DENEME_100.md` (Soru 32) | **KAPSAM EKSİKLİĞİ:** Yaygın götürü teminat hesaplama sorusu olan S32'de antrepoların *"akaryakıt ve ÖTV (I) sayılı liste eşyası depolamadığı"* belirtilmemişti; oysa GY md. 526/2 gereği bu antrepolar götürü teminat kapsamı dışındadır (S57'de belirtilmiş, S32'de atlanmıştı). | `2027gmnot/GUMRUK_MEVZUATI_TUMU.md` GY md. 526/2 & 527. | S32 köküne *"Akaryakıt ve ÖTV (I) sayılı liste eşyası depolamayan"* kaydı eklendi. |
| **5** | `GM_2027_GUNCEL_DENEME_100.md` (Soru 69 — B şıkkı) | **MEVZUAT ATIF BİÇİM HATASI:** ADB kredilerinde KKDF %0 karar numarası *"2026/11205 sayılı CB Kararı"* şeklinde eski BKK yıl önekli formatta yazılmıştı (aynı cümlede `12027 sayılı CB Kararı` tekil numara ile yazılıydı). | `2027gmnot/SAİR MEVZUAT KİTABI.md:9380` & `calisma/GUNCELLIK_DENETIMI.md:64`: **CB Kararı 11205 (Nisan 2026)**. | *"Nisan 2026 tarihli 11205 sayılı CB Kararı"* olarak düzeltildi. |
| **6** | `GMY_2027_GUNCEL_DENEME_100.md` (Soru 48 Çözümü) | **ÇÖZÜM İFADE KESİNLİĞİ:** Doğru cevap (E) isabetli olmakla birlikte çözümde beyanname iptalinde geri verme süresi genel olarak *"3 aydır"* yazılmıştı; oysa GK md. 212 *"gümrük beyannamesinin iptal edilmesi amacıyla müracaatta bulunulması için öngörülen süreler içerisinde"* hükmünü taşır (3 ay, GY md. 124/2'deki yanlışlıkla vergili beyanname iptali özel süresidir). | `2027gmnot/GUMRUK_MEVZUATI_TUMU.md:40081` (GK md. 212). | Çözüm metni GK md. 212 kanun ifadesini esas alacak ve GY md. 124/2 (3 ay) örneğini doğru bağlamında verecek şekilde güncellendi. |

> **Ek Kalite Gözlemi (Hata Değil, Kapsam Çakışması Notu):** Birleştirilen `GM_2027_GUNCEL_DENEME_100.md` içinde farklı parçaları yazan iki ajanın ikisi de **GY md. 527 yaygın götürü teminat hesaplaması** (S32 ve S57), **04.12.2026 ileri veri analitiği 234/3 yasağı** (S9 kavramsal, S56 hesaplamalı) ve **2009/15481 md. 62 tek ve maktu vergi** (S35 kavramsal+hesap, S58 iki gönderi toplamı) konularını sormuştur. Hepsi farklı sayılar ve açılarla doğru kurgulanmış olduğundan sınav geçerliliğini bozmamakta; ancak ileride yeni sürüm hazırlanırken S32 veya S57'den birinin farklı bir antrepo/teminat hesabına dönüştürülmesi konu çeşitliliğini daha da artıracaktır.

---

## 4. Kaynağından Doğrulanan Sorular Özet Tablosu

### 4.1. GM 2027 Deneme Sınavı — Kaynaktan Kontrol Edilen Sorular (33 Soru)

| Soru | Konu / 2027 Yeniliği | Doğru Şık | Kontrol Yöntemi & Kaynak | Sonuç |
|---|---|---:|---|:---:|
| **S1** | Türkiye-Ukrayna STA (01.10.2026 yürürlük / 01.01.2027 indirim) | B | `GUNCELLIK_DENETIMI.md` #8 (CBK 11992) | ✅ DOĞRU |
| **S2** | Revize PEM TEV (27.03.2026 / 120421282, Mısır çift kural) | C | `ara.py` → `GENELGE_TEBLIG:21893-21909` | ✅ DOĞRU |
| **S9–S10** | 04.12.2026 Sonradan Kontrol Yön. (ileri veri analitiği, ikincil kontrol) | D / E | `GUNCELLIK_DENETIMI.md` #4 (R.G. 33450) | ✅ DOĞRU |
| **S11** | AB-Türkiye 1/2026 YYS Karşılıklı Tanıma (CBK 12025) | E | `GUNCELLIK_DENETIMI.md` #7 (R.G. 33443) | ✅ DOĞRU |
| **S15** | GY md. 76/3 özet beyan süre uzatımı ("bir ayı aşan" vs 50 gün) | C | `ara.py` → `GUMRUK_MEVZUATI_TUMU:15499` | ✅ DOĞRU |
| **S26** | GGT TIR 1 md. 20 (04.07.2026 / 33300 R.G. — azami 8 idare) | A | `ara.py` → `GUMRUK_MEVZUATI_TUMU:21523` | ✅ DOĞRU |
| **S30–S31** | GY 518/2 (40M/20M/10M TL) & GY 525/7 (YGM iş ilişkisi 3 ay) | C / D | `ara.py` → `GUMRUK_MEVZUATI_TUMU:25059` | ✅ DOĞRU |
| **S32** | GY 527 yaygın götürü teminat hesabı (45.000.000 TL) | C | Bağımsız Python hesabı + GY 526/2 kapsam düzeltmesi | 🔧 DÜZELTİLDİ |
| **S35–S36** | 2009/15481 md. 62 (06.02.2026) & ETGB ihracat (600 kg / 30.000€) | A / B | `ara.py` → `GUMRUK_MEVZUATI_TUMU:34544`, `GUNCELLIK_DENETIMI.md` | ✅ DOĞRU |
| **S37** | Genelge 2026/12 (2014/17 mülga, 5 yeni BİLGE kodu, 20 koltuk) | B | `GUNCELLIK_DENETIMI.md` #5 (19.11.2026) | ✅ DOĞRU |
| **S47** | 2025/9903 Yatırım Teşvik md. 13/4 & 23/2 (Ticaret Bak. teminat uzatımı) | E | `SAİR MEVZUAT KİTABI.md:5075-5095, 5322-5339` | ✅ DOĞRU |
| **S49** | Asgari Ücret Tebliği md. 5/1-b (%20, OKSB çıkarıldı, 30.12.2025) | B | `ara.py` → `GUMRUK_MEVZUATI_TUMU:41549-41573` | ✅ DOĞRU |
| **S51** | KDVK md. 21/ç ÖTV (I) teminat → KDV 16.000 / Tahsil 20.000 TL | C | `gm_2027_hesap_test.py` + `GUNCELLIK_DENETIMI.md` #10 | ✅ DOĞRU |
| **S52–S53** | GK 27–28 & GY 51/9 (%3 emsal sigorta) → 225.000 / 256.500 TL | B / D | `gm_2027_hesap_test.py` + `GUMRUK_MEVZUATI_TUMU:16407` | 🔧 DÜZELTİLDİ |
| **S54–S56** | Royalti/kalıp GD (504.000) · GK 234/3 (%10) · 04.12.2026 234/3 yasağı | E / A / D | `gm_2027_hesap_test.py` + R.G. 04.12.2026/33450 | ✅ DOĞRU |
| **S57–S58** | GY 527 5 antrepo (52,5M TL) · md. 62/1 2 gönderi (580 Avro) | B / C | `gm_2027_hesap_test.py` + `GUMRUK_MEVZUATI_TUMU:34544` | ✅ DOĞRU |
| **S59** | ÖTV (III-A) Bira 17,8270 TL (CBK 12129): `5 × 17,8270 × 1.000 = 89.135 TL` | E | `gm_2027_hesap_test.py` + `GENELGE_TEBLIG:12561-12573` | ✅ DOĞRU |
| **S60–S62** | Min-Max (1.320€) · DİR 234/2 (4.800 TL) · 2027 GK 241 (13.363 TL) | A / B / D | `gm_2027_hesap_test.py` + Seri No: 219 (1.909 TL) | ✅ DOĞRU |
| **S69** | KKDF %0 (Borsa İst., ADB 11205, AIIB 12027) & Takas 1 yıl | E | `SAİR:9380` + `GM_2026.jsonl` (`GM-2026-033`) | 🔧 DÜZELTİLDİ |
| **S70–S73** | GY 500/1 (6.046M/60.587M) · Fazla Çalışma (176/415/651) · %3,2/%29 · GK 216/1 AYM | C / A / D / B | `GUNCELLIK_DENETIMI.md` #2, #3, #6, #20 | ✅ DOĞRU |
| **S83–S84** | Tarife GYK 2(a) (I–VI. Bölümler hariç) & GYK 3(b) (kahve+fincan) | D / C | `ara.py` → `TARIFE_ANA_DERLEME:477, 10091, 68218` | ✅ DOĞRU |
| **S87–S89** | Tarife Fasıl 16 (%20 / 250 gr), Fasıl 22 (3 bar), Fasıl 30 (30.06 katgüt) | D / B / E | `ara.py` → `GUMRUK_TARIFE_CETVELI:7144, 8900, 31587` | ✅ DOĞRU |
| **S91, S93, S94, S96, S97, S98** | Fasıl 49 Not 3 · Fasıl 71 Not 5 (%2 platin) · Böl. XV Not 2 (saat zembereği) · Böl. XVII Not 4 (88. Fasıl) · Fasıl 90 Not 3 · Fasıl 97 Not 5(B) (97.01 vs 97.06) | A / B / C / B / D / A | `ara.py` → `GUMRUK_TARIFE_CETVELI:35422, 46176, 47404, 67264, 69587, 220` | ✅ DOĞRU |

### 4.2. GMY 2027 Deneme Sınavı — Kaynaktan Kontrol Edilen Sorular (25 Soru)

| Soru | Konu / 2027 Yeniliği | Doğru Şık | Kontrol Yöntemi & Kaynak | Sonuç |
|---|---|---:|---|:---:|
| **S6–S10** | Genel Yetenek Matematik (saat farkı, üslü, kesir, dikdörtgen alan, ardışık %) | C / B / D / E / A | `gmy_2027_mat_test.py` (5/5) | ✅ DOĞRU |
| **S24** | GY md. 76/3 ("bir ayı aşan" vs "elli günü aşan") | D | `ara.py` → `GUMRUK_MEVZUATI_TUMU:15499` | ✅ DOĞRU |
| **S33–S34** | 04.12.2026 Sonradan Kontrol (ikincil kontrol, Sonradan Kontrol Komisyonu) | E / B | `GUNCELLIK_DENETIMI.md` #4 (R.G. 33450) | ✅ DOĞRU |
| **S39, S41** | GK 27–28 kıymet (46.000 $) & GK 30 TCMB döviz satış kuru (480.000 TL) | C / D | `gmy_2027_mat_test.py` | ✅ DOĞRU |
| **S46–S47** | GK 198/1 tecil faizi (`120.000 × %29 × 30/360 = 2.900 TL`) & %3,2 / %29 | C / B | `gmy_2027_mat_test.py` + CBK 12028 & Tahsilat C-10 | ✅ DOĞRU |
| **S48** | GK md. 211–212 geri verme/kaldırma başvuru süreleri | E | `ara.py` → `GUMRUK_MEVZUATI_TUMU:40081` | 🔧 DÜZELTİLDİ |
| **S50, S52** | GY 500/1 (2027: 18,5M TL → Bölge Müd.) & GK 216/1 AYM 22.07.2025 iptali | D / A | `gmy_2027_mat_test.py` + Seri No: 219 + AYM K.2025/165 | ✅ DOĞRU |
| **S54–S59** | GK 234/1-a&3 (60k/6k) · 04.12.2026 234/3 yasağı · 234/4 (1.909 TL) · 235/1-c (600k) · 239/1 (45k) · 241 katları (3.818/7.636 TL) | E / C / A / C / B / D | `gmy_2027_mat_test.py` + `GUMRUK_MEVZUATI_TUMU:40667` | ✅ DOĞRU |
| **S66, S69** | GK Geçici 6/5–7 (10 gün savunma / 3 yıl zamanaşımı) & Asgari Ücret (%20, OKSB hariç, md. 5/1-g çift GK 241/1) | D / A | `ara.py` → `GUMRUK_MEVZUATI_TUMU:41483, 41491, 41549, 41573` | ✅ DOĞRU |
| **S75** | 5607 md. 19, 23 & 18.01.2024 Akaryakıt Yön. (B & C şıkları silah/mermi nitelemesi) | D | `ara.py` → `kaçakçılık.md:677, 1933-1946` | 🔧 DÜZELTİLDİ |
| **S78, S80** | GY 518/2 (40M/20M/10M TL) & GY 527 5×4.500 m² (26.250.000 TL) | A / D | `gmy_2027_mat_test.py` + GY 518/2 & 527 | ✅ DOĞRU |
| **S85, S89** | GY 415/2 ihracatta beyanname yerine geçen belgeler & GK 133/1 (30.000 TL) | E / C | `ara.py` → `GUMRUK_MEVZUATI_TUMU:31453` + `gmy_2027_mat_test.py` | ✅ DOĞRU |
| **S94–S96, S100** | md. 62/1 (600 Avro) · Ek-9/md. 61 · Genelge 2026/12 · AB 1/2026 YYS + OKSB | D / C / D / C | `gmy_2027_mat_test.py` + `GUNCELLIK_DENETIMI.md` | ✅ DOĞRU |

---

## 5. `TUZAK_KATALOGU.md` 2027 Tutarları Denetim Özeti

Bölüm 3.1'deki tüm 15 satır (2027 parasal tutarlar, oranlar ve sınırlar) `calisma\GUNCELLIK_DENETIMI.md` ve ana notlarla tek tek karşılaştırılmıştır:
- **GK 241/1 & Katları (Seri No: 219, 01.01.2027):** `1.909 TL` · `2× = 3.818 TL` · `4× = 7.636 TL` · `6× = 11.454 TL` · `8× = 15.272 TL` (%27,83 YDO — VUK 599) → ✅ DOĞRU
- **GY 500/1 Yetki Sınırları (Seri No: 219, 01.01.2027):** Gümrük Müd. `6.046.000 TL`, Bölge Müd. `60.587.000 TL`, Bakanlık üstü → ✅ DOĞRU
- **Fazla Çalışma Ücretleri (md. 122, Seri No: 219, 01.01.2027):** Saat başı `176 / 415 TL`, Türk plakalı kamyon `415 / 651 TL` → ✅ DOĞRU
- **6183 Gecikme Zammı & Tecil Faizi (CBK 12028 & Tahsilat C-10, 27.11.2026):** Aylık `%3,2` · Yıllık `%29` (Tahsilat B-21 `%18`, 36–72 taksit, 10M teminatsız, son başvuru `05.02.2027`) → ✅ DOĞRU
- **2009/15481 md. 62/1 (06.02.2026) & md. 126 ETGB (03.01.2026):** `1.500 Avro` reçeteli/raporlu ilaç-takviye (AB `%30` / diğer `%60` / ÖTV IV `+%20`) · ETGB brüt `600 kg / 30.000 Avro` → ✅ DOĞRU
- **GY 518/2 Sermaye & GY 527 Götürü Teminat:** `40M / 20M / 10M TL` · `3M / 1M / 40M TL tek antrepo tavanı` (5+ antrepo `%75`) → ✅ DOĞRU
- **KDV Oranları & KDVK 21/ç:** `%20 / %1 / %10` + ÖTV (I) teminatı KDV matrahına dâhil → ✅ DOĞRU
- **Asgari Ücret (30.12.2025):** `%20` indirim (OKSB çıkarıldı), İTH-13 `78.000 TL` / ANT-1 `26.000 TL` → ✅ DOĞRU
- **Bira Asgari Maktu ÖTV (CBK 12129, 13.12.2026):** `17,8270 TL` (%63 nispi sabit) → ✅ DOĞRU
- **32 s.K. Türk Parası Çıkış Sınırı (15.03.2025):** `185.000 TL` → ✅ DOĞRU
- **Düzeltilen Hata:** Bölüm 2.1 (#7) ve Bölüm 5 (#23)'teki **GY md. 76/3** süre uzatım gerekçe eşiği (`50 gün` hatası → doğru yürürlükteki kural **1 ay / 30 gün**) doğrudan düzeltilmiştir.

---

## 6. Son Onay

Düzeltmeler sonrasında tüm testler (`gm_2027_hesap_test.py`, `gmy_2027_mat_test.py` ve bağımsız 100 soru bütünlük doğrulaması) yeniden çalıştırılmış olup **%100 TAMAM** sonucu alınmıştır. Her iki deneme sınavı ve Tuzak Kataloğu, 16 Aralık 2026 itibarıyla yürürlükte olan veya 01.01.2027 yürürlük tarihiyle ilan edilmiş tüm güncel gümrük mevzuatı düzenlemeleriyle tam uyumludur.
