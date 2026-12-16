# 2021–2026 GM ve GMY Sınavları — Hesaplama Soruları Bankası ve Doğrulama Raporu

Bu belge, **2021–2026 Gümrük Müşavirliği (GM)** ve **Gümrük Müşavir Yardımcılığı (GMY)** sınavlarında `BOLUM == GUMRUK` kapsamında yer alıp gerçek aritmetik işlem gerektiren **tüm 77 hesaplama sorusunun** (`GM`: 70 soru, `GMY`: 7 soru; **GM 2026 S36–S46 eksiksiz dahil**) Python (`calisma/hesaplama/cozumler_sinav.py`) ile doğrulanmış adım adım çözümlerini, resmî cevap anahtarıyla karşılaştırmasını ve güncel mevzuat çelişki analizini içerir.

- **Toplam çözülen soru:** **77** | **TAMAM:** 73 | **FARK:** 3 | **SIKLARDA_YOK:** 1 | **HESAP_DEGIL (salt bilgi/oran/süre):** 97

- **Doğrulama komutu:** `python calisma\hesaplama\cozumler_sinav.py` (Python 3.13, UTF-8)

## Kritik Bulgular ve Güncel Mevzuat Farkları Özeti

1. **KDVK md. 21/ç (24.07.2025 — 7555 s.K.) Kırılması (`GM-2025-015` vs `GM-2026-043`):**
   - 24.07.2025 tarihinde yürürlüğe giren KDVK md. 21/ç gereği, ÖTVK md. 16/4 uyarınca teminat karşılığı ithal edilen (I) sayılı liste mallarında **teminata bağlanan ÖTV tutarı ithalatta KDV matrahına dahildir**.
   - **GM-2025-015** (sınav tarihi: 30.11.2025 — kanun 4 aydır yürürlükteyken!) resmî cevabı (**B = 3.200 TL**) eski kurala göre hesaplanmıştır; yürürlükteki mevzuata göre doğru tutar **6.200 TL** olup şıklarda yoktur (**SIKLARDA_YOK**).
   - **GM-2026-043** (sınav tarihi: 15.11.2026) aynı soru kalıbını **YENİ KDVK md. 21/ç** kuralına göre çözmüş (KDV = **12.800 TL**, toplam tahsil = **16.800 TL**, resmî **D**) ve eski kuralın sonucunu (`4.800 / 8.800 TL`) A şıkkına çeldirici olarak koymuştur. Böylece yeni sınav doktrini kesinleşmiştir.
2. **KDV'si Yurt İçinde Ödenmiş Giderin ÖTV Matrahına Alınması (`GM-2022-094` vs `GM-2025-012`):**
   - **GM-2022-094 (FARK):** ÖTVK md. 11/3 lafzı gereği (*"hesaplanacak ÖTV hariç KDV matrahını oluşturan unsurlar"*) KDV'si Türkiye'de ödenen 50.000 TL plan bedeli hem KDV hem ÖTV matrahı dışında kalmalıdır (**455.200 TL → C**). Resmî cevap **D (466.200 TL)** ise bu tutarı KDV matrahından hariç tutup **yalnız ÖTV matrahına dahil** etmiştir.
   - **GM-2025-012 (TAMAM — aynı komisyon doktrini):** KDV istisnasından vazgeçilerek %20 KDV faturalanan 100 TL tescil öncesi ardiyede de komisyon aynı uygulamayı sürdürmüş (KDV matrahına hariç, ÖTV matrahına dahil → **464 TL = D**). Sınav pratiği açısından 2022 ve 2025'in aynı çizgide olduğu, ancak ÖTVK 11/3 lafzıyla teorik gerilim bulunduğu not edilmelidir.
3. **Satış Sözleşmesi Kapsamındaki Eğitim Gideri (`GM-2022-089` & `GM-2022-090` vs `GM-2021-089`):**
   - **GM-2021-089**'da teslimat öncesi satış koşulu eğitim GK'ya dahil edilirken, **GM-2022-089 (FARK)** ve devamı **GM-2022-090 (FARK)** metninde *"ithalattan sonra"* kaydı bulunmamasına karşın resmî cevap (A: 105.500 / 107.000 TL) 1.000 USD eğitimi GK 28/1-b teknik yardım gibi hariç tutmuştur; GK 24/3-a uyarınca doğru tutarlar **106.500 TL (C)** ve **108.000 TL (D)**'dir.
4. **Sınav Tarihinde TAMAM Olup Sonradan Parasal Tutarı Güncellenen Sorular:**
   - **GM-2022-041** (5.000.000 TL → güncel GY md. 527/2 tutarlarıyla **11.000.000 TL**) ve **GM-2023-099** (4.000.000 TL → güncel GY md. 527/2 tutarlarıyla **9.000.000 TL**).
   - **GMY-2024-026** (2024'te 2×828 = 1.656 TL) ve **GMY-2025-024** (2025'te 1.191 TL): GK 241/1 tutarı her yıl YDO ile güncellenir.
5. **Kitapçık Dizgi ve İç Tutarlılık Notları:**
   - **GM-2023-072 & GM-2023-073:** Kitapçıkta `1 ABD Doları = 1 TL` dizgi hatası vardır; tüm şıklar `1 USD = 10 TL` ile üretilmiştir.
   - **GM-2023-082:** Resmî cevap D (634.500 TL) Hindistan'daki 1.000 USD sevkiyat öncesi kontrol ücretini KDV matrahına katmamış (aynı sınavın S73'ünde ABD'deki bağımsız test ücreti KDV matrahına eklenmiştir).


## Özet Tablo (Tüm 77 Hesaplama Sorusu)

| ID | Konu | Resmî Cevap | Hesaplanan | Durum | Güncel Kural Notu |
|---|---|---|---|---|---|
| `GM-2021-081` | Yazılım yüklü CD ithalatında GV ve KDV toplamı | A (182,98 USD) | 182,98 USD → A | TAMAM | Yazılımda GV yalnız taşıyıcı ortam; KDV matrahı yazılım+taşıyıcı+GV (güncel). |
| `GM-2021-082` | Ödenmeyen Kültür Fonunun doğurduğu ÖTV/KDV farkı ve uzlaşma tutarı | B (22.944 TL) | 22.944 TL → B | TAMAM | Kültür fonu GK vergisi sayılmaz, uzlaşmaya girmez (güncel). |
| `GM-2021-083` | Beyan edilmeyen lisans ödemesinde zamanaşımı, GK 234 cezası ve peşin ödeme indirimi | A (143.338 TL) | 143.338 TL → A | TAMAM | GK 197 3 yıl zamanaşımı + 5326 s.K. 17/6 %25 peşin ödeme indirimi (güncel). |
| `GM-2021-084` | Gümrük kıymeti: avans, lisans, bedelsiz aksam, satın alma komisyonu, ilk dizayn | C (328.000 TL) | 328.000 TL → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2021-085` | EXW ithalatta gümrük kıymeti: iç nakliye, yükleme demurajı, satıcı garantisi | B (214.000 TL) | 214.000 TL → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2021-086` | Hesaplanmış kıymet yöntemi (malzeme, genel gider, %15 kâr, bedelsiz fiş) | D (31.335 USD) | 31.335 USD → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2021-087` | Kısmen peşin kısmen mal mukabili ithalatta KDV matrahı (GV, KKDF, ÖTV) | C (123.552 TL) | 123.552 TL → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2021-088` | Aynı eşyanın satış bedeli yönteminde miktar düzeltmesi | C (6.000 USD) | 6.000 USD → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2021-089` | Gümrük kıymeti: dolaylı ödeme, hudut nakliyesi, satış koşulu eğitim ve lisans | A (2.552.000 TL) | 2.552.000 TL → A | TAMAM | Teslimat öncesi satış koşulu eğitim GK'ya dahil (GM-2022-089 ile karşılaştır). |
| `GM-2021-090` | İthalatta KDV matrahı: varış demurajı, tescil öncesi ardiye ve fazla mesai | B (2.556.700 TL) | 2.556.700 TL → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2022-041` | Antrepo götürü teminatı (alan esaslı kademeli hesap, GY 527/2) | C (5.000.000 TL) | 5.000.000 TL → C | TAMAM | 2022 GY 527/2 tutarlarıyla TAMAM (5M); güncel GY 527/2 (3M+1M/dilim) ile 11.000.000 TL. |
| `GM-2022-089` | Gümrük kıymeti: dahili vergi düşümü, dolaylı ödeme, satış komisyonu, eğitim çelişkisi | A (105.500 TL) | 106.500 TL → C | **FARK** | FARK: Satış sözleşmesi eğitimi (1.000 USD) GK 24/3-a dahil → 106.500 (C); resmî A hariç tutmuş. |
| `GM-2022-090` | İthalatta KDV matrahı (S89 devamı: TR demuraj, ardiye, fazla mesai) | A (107.000 TL) | 108.000 TL → D | **FARK** | FARK: S89'daki 1.000 TL eğitim farkı KDV matrahına yansır → 108.000 (D); resmî A (107.000). |
| `GM-2022-091` | Bedelsiz kullanılmış araç ithalatında KDV, diplomatik indirim ve amortisman | B (31.500 EUR) | 31.500 EUR → B | TAMAM | Kullanılmış araçta KDV + diplomatik indirim + normal amortisman (%20+%10) (güncel). |
| `GM-2022-092` | Gümrük kıymeti: FOB + navlun + sigorta; çoğaltma hakkı, montaj ve reklam hariç | A (509.000 USD) | 509.000 USD → A | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2022-093` | Sigara ithalatında ÖTV III (B) cetveli hesabı (nispi, asgari maktu, maktu) | E (18.900 TL) | 18.900 TL → E | TAMAM | ÖTV III(B) sigara: max(nispi, AMV) + maktu; matrah perakende satış fiyatı (güncel). |
| `GM-2022-094` | ÖTV ve KDV toplamı: yardım, satın alma komisyonu, Türkiye'de alınan plan çelişkisi | D (466.200 TL) | 455.200 TL → C | **FARK** | FARK: ÖTVK 11/3 lafzıyla 455.200 (C); resmî D (466.200) KDV'li TR planını yalnız ÖTV'ye sokmuş (bkz. GM-2025-012). |
| `GM-2022-095` | Noksan KDV beyanında kendiliğinden bildirim indirimi (GK 234/1-b ve 234/3) | C (3.000 TL) | 3.000 TL → C | TAMAM | GK 234/3 kendiliğinden bildirim %10 (güncel). |
| `GM-2022-096` | Gümrük kıymeti: bedelsiz aksam ve üreticiye taşıma bedeli (assist) | D (60.000 USD) | 60.000 USD → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2022-097` | Viski ithalatında ÖTV III (A) cetveli hesabı (saf alkol litresi × AMV vs nispi) | B (180 TL) | 180 TL → B | TAMAM | ÖTV III(A) alkollü içki: max(nispi, AMV); AMV = alkol × litre × tutar (güncel). |
| `GM-2022-098` | Gümrük kıymeti: satış koşulu patent royaltisi vs montaj ve TR üretim royaltisi | B (850 USD) | 850 USD → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2022-099` | Saat ithalatında min/max maktu sınırlı Gümrük Vergisi ve İGV toplamı | C (2.500 EUR) | 2.500 EUR → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2022-100` | Gümrük kıymeti: satış koşulu marka ve dağıtım/tekrar satış lisansı vs çoğaltma hakkı | D (8.000 USD) | 8.000 USD → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-068` | Uzlaşılan idari para cezasında peşin ödeme indirimi | E (60.000 TL) | 60.000 TL → E | TAMAM | Uzlaşılan cezada 5326 s.K. 17/6 peşin ödeme indirimi uygulanmaz (güncel). |
| `GM-2023-069` | Başka idare tespitinden sonra GK 234/3 talebi ve kıymet farkı cezası | E (75.000 TL) | 75.000 TL → E | TAMAM | Başka idarece tespit varsa GK 234/3 indirimi uygulanmaz (güncel). |
| `GM-2023-072` | EXW tıbbi cihaz ithalatında gümrük kıymeti (kur baskı hatası notlu) | A (5.070.000 TL) | 5.070.000 TL → A | TAMAM | Kitapçıkta 1 USD=1 TL baskı hatası; şıkların tamamı 1 USD=10 TL ile (güncel). |
| `GM-2023-073` | S72 devamı ithalatta KDV matrahı (kur baskı hatası notlu) | D (5.095.000 TL) | 5.095.000 TL → D | TAMAM | S72 kur baskı hatası (1 USD=10 TL); bağımsız yurt dışı test ücreti KDV matrahına dahil. |
| `GM-2023-074` | Kendi kendini taşıyan kuru yük gemisinin gümrük kıymeti | D (5.131.000 USD) | 5.131.000 USD → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-075` | Serbest bölgeden ithalatta ayrı gösterilen depolama masrafı (GK 161) | B (14.500 USD) | 14.500 USD → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-076` | Gözetim kıymetli ithalatta vergiler dahil toplam ödeme | C (1.270 TL) | 1.270 TL → C | TAMAM | Gözetim kıymeti matrah alınır; satıcıya ödenen bedel fatura tutarıdır (güncel). |
| `GM-2023-077` | Tekstil makineleri ithalatında yardımlar, yazılım ve montaj (GK 27-28) | A (5.032.000 USD) | 5.032.000 USD → A | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-078` | Distribütör tarafından satmak üzere 87.03 araç ithalinde vergiler toplamı | C (22.000 TL) | 22.000 TL → C | TAMAM | Motorlu araç ticareti yapan bayi satmak için ithalde ÖTV ödemez (ÖTVK 1/1-b, güncel). |
| `GM-2023-079` | Yazılı finansman faizi ve geçmiş yıl özel indiriminin gümrük kıymetine etkisi | C (100.000 USD) | 100.000 USD → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-080` | Yeniden satıştan elde edilen net kârın satıcıya aktarılan payı (GK 27/1-d) | C (11.700 TL) | 11.700 TL → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-081` | EXW spor kıyafeti ithalatında ihracat kotası, ambalaj ve lisans (gümrük kıymeti) | C (630.500 TL) | 630.500 TL → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-082` | S81 devamı ithalatta KDV matrahı (Hindistan kontrol ücreti tartışmalı) | D (634.500 TL) | 634.500 TL → D | TAMAM | Resmî D (634.500) yurt dışı analiz ücretini KDV matrahına katmamış (S73 ile iç çelişki notlu). |
| `GM-2023-083` | Aynı eşya yönteminde miktar düzeltmesiyle gümrük kıymeti | C (19.500 USD) | 19.500 USD → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-084` | GK 167 kesin dönüşte kullanılmış alınan araçta amortisman | D (7.000 USD) | 7.000 USD → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2023-099` | Tanklı antrepoda götürü teminat tutarı (GY 527/2 — 2023 tutarları) | A (4.000.000 TL) | 4.000.000 TL → A | TAMAM | 2023 GY 527/2 tutarlarıyla TAMAM (4M); güncel GY 527/2 (3M+1M/2000m³) ile 9.000.000 TL. |
| `GM-2024-009` | EXW el çantası ithalatında gümrük kıymeti | D (54.750 TL) | 54.750 TL → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-010` | S9 devamı ithalatta KDV matrahı | A (57.350 TL) | 57.350 TL → A | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-018` | İlişkili firma transferlerinde dolaylı ödeme ve temettü (gümrük kıymeti) | B (1.500 USD) | 1.500 USD → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-019` | CFR spor ayakkabı ithalatında sigorta, satın alma komisyonu ve pazarlama | B (50.100 USD) | 50.100 USD → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-022` | 6 yaşından eski kullanılmış otomobilin bedelsiz ithalatta gümrük kıymeti | B (6.000 EUR) | 6.000 EUR → B | TAMAM | 6 yaşından eski kullanılmış taşıtta model yılı kıymetinin %20'si esas (güncel). |
| `GM-2024-023` | Royalti, çoğaltma hakkı ve 3 yıllık tahakkuk zamanaşımı (kıymet noksanlığı) | A (10.000 USD) | 10.000 USD → A | TAMAM | 3 yılı aşan royalti ödemeleri GK 197/2 tahakkuk zamanaşımına uğrar (güncel). |
| `GM-2024-024` | 91.02 kol saatlerinde iki kalemli MIN/MAX gümrük vergisi hesabı | B (110 EUR) | 110 EUR → B | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-025` | 33.07 tıraş köpüğü ithalatında GV, İGV, ÖTV ve KDV hesabı | C (2.835 USD) | 2.835 USD → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-026` | Bedelsiz kamyon ve donanım katkısıyla kar küreme aracı gümrük kıymeti | D (119.500 USD) | 119.500 USD → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-027` | Sınai makine ithalatında patent bedeli, ithalat sonrası kurulum ve bağımsız proses anlaşması | C (77.000 USD) | 77.000 USD → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2024-029` | Kıymet kriterli gözetimde indirime konu edilebilecek KDV tutarı (7846 s. CK) | B (19.800 TL) | 19.800 TL → B | TAMAM | 7846 s. CK: gözetim farkına isabet eden KDV indirilemez (24.11.2023 sonrası, güncel). |
| `GM-2025-012` | KDV'si ödenmiş tescil öncesi ardiyede ÖTV ve KDV toplamı | D (464 TL) | 464 TL → D | TAMAM | KDV'si ödenmiş tescil öncesi ardiye ÖTV matrahına girer, KDV'ye girmez (GM-2022-094 komisyon doktriniyle aynı). |
| `GM-2025-013` | Noksan kıymet beyanında GK 234/1-b para cezası (GV + EMY + KDV) | D (9.000 TL) | 9.000 TL → D | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2025-014` | Beyan edilmeyen royalti (2 no'lu KDV mahsubu + GK 234/1-b ek tahakkuk ve ceza) | A (4.800 TL) | 4.800 TL → A | TAMAM | 2 no'lu KDV mahsubu sonrası kalan GV + GV'nin KDV'si ve 3 katı ceza (güncel). |
| `GM-2025-015` | ÖTV (I) sayılı liste ithalinde gümrükçe tahsil edilecek vergiler (KDVK 21/ç kontrolü) | B (3.200 TL) | 6.200 TL → YOK | **SIKLARDA_YOK** | SIKLARDA_YOK: 24.07.2025 KDVK 21/ç yürürlükteyken resmî B (3.200) eski kuralla; doğrusu 6.200 TL (GM-2026-043 doğruladı). |
| `GM-2025-016` | Kesin dönüşte bedelsiz kullanılmış otomobil gümrük kıymeti (amortisman) | D (6.000 TL) | 6.000 TL → D | TAMAM | Model–fatura farkı 1 yıl → fatura yılı dahil %20+%10+%10=%40 amortisman (2025/06 Genelge, güncel). |
| `GM-2025-017` | Gümrük kıymetine dahil edilecek royalti ve lisans ücretleri toplamı | C (12.000 TL) | 12.000 TL → C | TAMAM | Güncel mevzuatla uyumlu. |
| `GM-2025-019` | Tam muafiyetli geçici ithalatın serbest dolaşıma girişinde GK 207 gecikme zammı ve vergi toplamı | C (3.264 TL) | 3.264 TL → C | TAMAM | GK 207 gecikme zammı KDV matrahına girer; 'vergiler toplamı'na dahil değildir (güncel). |
| `GM-2025-020` | Gümrük kıymeti (satıcı garantisi + stopajlı net lisans brütleştirme + hariç unsurlar) | D (22.000 TL) | 22.000 TL → D | TAMAM | Net lisans ücreti KV stopajıyla brütleştirilir: 400 / (1−0,20) = 500 TL (güncel). |
| `GM-2025-062` | 180 günü aşan vadeli ihracatta ihracat bedeli yurda getirme süresi | B (290 gün) | 290 gün → B | TAMAM | TCMB İhracat Genelgesi md. 5/5: >180 gün vade → vade + 90 gün (güncel). |
| `GM-2026-036` | İthalatta KDV matrahı (tescil öncesi/sonrası ardiye, ekspertiz, fazla mesai, yurt içi nakliye, ÖTV) | A (72.840 TL) | 72.840 TL → A | TAMAM | Yalnız tescil öncesi vergilendirilmeyen ardiye ÖTV ve KDV matrahına girer (güncel). |
| `GM-2026-037` | Gümrük kıymeti (FOB + navlun + belgesiz %3 emsal sigorta; ortak veri S37-S38) | B (106.000 TL) | 106.000 TL → B | TAMAM | Belgesiz sigorta GY 51/9 emsal %3 FOB (güncel). |
| `GM-2026-038` | KDV matrahı (GK + GV + EMY + tescil öncesi ardiye + satın alma komisyonu; ortak veri S37-S38) | B (120.600 TL) | 120.600 TL → B | TAMAM | KDV matrahı: GK + GV + EMY + tescil öncesi ardiye + satın alma komisyonu (güncel). |
| `GM-2026-039` | Gümrük vergisi matrahı (CIF + ambalaj + Türkiye'deki üçüncü kişiye ödenen lisans; ortak veri S39-S40) | D (31.000 TL) | 31.000 TL → D | TAMAM | TR'deki 3. kişiye ödenen satış koşulu marka lisansı GK'ya dahildir (GY 56/6, güncel). |
| `GM-2026-040` | KDV ve gümrüklenmiş değer (ortak veri S39-S40) | D (3.410 / 37.510 TL) | 3.410 / 37.510 TL → D | TAMAM | Gümrüklenmiş değer = GK + GV + KDV (5607 md. 2/1-a, güncel). |
| `GM-2026-041` | Gümrük kıymeti (FOB + satış koşulu lisans + bedelsiz malzeme + nakliye + sigorta) | D (15.500 USD) | 15.500 USD → D | TAMAM | Üçüncü ülkeden bedelsiz malzeme (GK 27/1-b-i) + satış koşulu lisans dahil (güncel). |
| `GM-2026-042` | Gümrük kıymeti (kalıp + navlun/sigorta + alıcının üstlendiği ihracat vergileri; satıcı ambalajı ve ithalat vergileri hariç) | C (13.900 USD) | 13.900 USD → C | TAMAM | Alıcının üstlendiği ihraç ülkesi ihracat vergisi (400 $) GK'ya dahil (GK 24/3-a, güncel). |
| `GM-2026-043` | ÖTV (I) sayılı liste ithalinde gümrükçe tahsil edilecek KDV ve toplam vergi (yeni KDVK 21/ç uygulaması) | D (12.800 / 16.800 TL) | 12.800 / 16.800 TL → D | TAMAM | YENİ KDVK 21/ç (24.07.2025) uygulanmış: teminat ÖTV(I) KDV matrahında → 12.800/16.800 (D). Eski kural A çeldiricisi! |
| `GM-2026-044` | Sonradan kontrolde GTİP farkından doğan İGV + KDV farkı ve GK 234/1-a cezası | D (18.000 TL) | 18.000 TL → D | TAMAM | GTİP farkı >%5 → (İGV farkı + KDV farkı) × 3 (GK 234/1-a, güncel). |
| `GM-2026-045` | Kendiliğinden bildirimde (GK 234/3) eksik kıymet beyanı vergisi ve %10 ceza | C (256.000 / 76.800 TL) | 256.000 / 76.800 TL → C | TAMAM | Kendiliğinden bildirim GK 234/3 (%10); eski %15 çeldiricisi B/D şıklarında (güncel). |
| `GM-2026-046` | Eksik kıymet beyanı cezası (nispi GV + maktu EMY + KDV) | D (2.385 TL) | 2.385 TL → D | TAMAM | Maktu EMY kıymet farkından etkilenmez; (GV farkı + KDV farkı) × 3 (güncel). |
| `GMY-2022-087` | Ek tahakkuk (ilave gümrük vergisi) müteselsil sorumluluk ödeme paylaşımı | B (Yalnız II) | Yalnız II → B | TAMAM | Ek tahakkukta müteselsil tek borç (GK 181/2, 192; güncel). |
| `GMY-2023-045` | İthal eşyasında gümrüklenmiş değer hesabı | D (55.000 TL) | 55.000 TL → D | TAMAM | Gümrüklenmiş değer = CIF + gümrük vergileri (GK 3/26, güncel). |
| `GMY-2024-026` | İlişkili kişiler satışında ilişkinin beyan edilmemesi usulsüzlük cezası (2024) | B (1.656 TL) | 1.656 TL → B | TAMAM | GK 241/3-b (2 kat): 2024'te 2×828=1.656 TL (her yıl YDO ile güncellenir; 2025'te 2×1.191=2.382 TL). |
| `GMY-2024-085` | Firmaya ve gümrük müşavirine tebliğ edilen idari para cezasının ödenmesi (iştirak) | B (Yalnız III) | Yalnız III → B | TAMAM | İdari para cezasında iştirak: firma ve GM ayrı ayrı öder (5326 s.K. md. 14/1, güncel). |
| `GMY-2025-024` | Kamu idaresi ithalatında noksan KDV ve kendiliğinden bildirim cezası (2025) | D (1.191 TL) | 1.191 TL → D | TAMAM | Kamu idaresi (5018 II) → GK 234/4 → GK 241/1 (2025: 1.191 TL); özel sektörde de GK 234/6 alt sınırı aynı sonucu verir. |
| `GMY-2025-025` | Kullanılmış otomobilin bedelsiz ithalatında amortisman indirimi | D (8.000 TL) | 8.000 TL → D | TAMAM | Model–fatura farkı >1 yıl → fatura yılı hariç her yıl %10 (2025/06 Genelge, güncel). |
| `GMY-2025-026` | EXW ithalatta sınır öncesi nakliye ve sigorta giderleriyle gümrük kıymeti | C (5.600 TL) | 5.600 TL → C | TAMAM | Poliçede ayrılmamış sigortanın tamamı GK'ya dahil (GK 28/1-a, GY 51/6, güncel). |

---

## GM 2021 (20 Kasım 2021)

### GM-2021-081 — Yazılım yüklü CD ithalatında GV ve KDV toplamı
**Soru özeti:** İthalatçı (A), bilgisayarlarda kullanılmak üzere CD üzerine kaydedilmiş yazılım ithal etmektedir. Faturada taşıyıcı ortam (CD) kıymeti 10 ABD Doları, yazılım kıymeti 1.000 ABD Doları olarak iki ayrı kalem hâlinde gösterilmiştir. Gümrük Vergisi oranı %10, KDV oranı %18 iken ödenmesi gereken Gümrük Vergisi ve KDV tutarı toplamı ABD Doları cinsinden istenmektedir.
**Şıklar:** A) 182,98 B) 181,98 C) 198,98 D) 299,98 E) 282,80 | **Resmî cevap:** A
**VERİLER:**
- Taşıyıcı ortam (CD) kıymeti: 10 USD (faturada ayrı)
- Yazılım kıymeti: 1.000 USD (faturada ayrı)
- GV oranı: %10 | KDV oranı: %18
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti (GY md. 54/1 — yalnız taşıyıcı ortam): **10 USD**
2. Gümrük Vergisi = 10 × %10 = **1 USD**
3. KDV matrahı (KDVK md. 21/a–c — GK + GV + vergilendirilmeyen yazılım bedeli) = 10 + 1 + 1.000 = **1.011 USD**
4. KDV = 1.011 × %18 = **181,98 USD**
5. Toplam vergi = 1 + 181,98 = **182,98 USD**
**SONUÇ:** 182,98 USD → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 29; GY md. 54/1 (bilgisayarlarda kullanılmak üzere ithal edilen veri/komut yüklü bilgi taşıyıcılarında, ayırt edilebilmesi koşuluyla gümrük kıymeti yalnızca taşıyıcı ortamın kıymetidir); 3065 s. KDVK md. 21/a–b–c (yazılım bedeli KDV matrahına girer).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 1) çözümüyle birebir aynı (1 + 181,98 = 182,98). B şıkkı (181,98) GV eklenmeden yalnız KDV tutarıdır.

---

### GM-2021-082 — Ödenmeyen Kültür Fonunun doğurduğu ÖTV/KDV farkı ve uzlaşma tutarı
**Soru özeti:** 100.000 ABD Doları tutarındaki bir ithalatta 5846 sayılı Fikir ve Sanat Eserleri Kanunu md. 44 gereğince %3 Kültür Fonu kesintisinin ödenmediği tespit edilmiştir. Gümrük idaresi Kültür Fonu yönünden ilgili kuruma bildirim yapmış, gümrük vergileri yönünden ise ek tahakkuk ve ceza uygulamıştır. GV %0, ÖTV %5, KDV %18, kur 1 USD = 8 TL iken firmanın uzlaşma talep edebileceği toplam tutar sorulmaktadır.
**Şıklar:** A) 22.080 B) 22.944 C) 24.000 D) 46.944 E) 94.944 | **Resmî cevap:** B
**VERİLER:**
- CIF kıymet: 100.000 USD × 8 TL = 800.000 TL
- Kültür Fonu: %3 | GV: %0 | ÖTV: %5 | KDV: %18
**ADIM ADIM ÇÖZÜM:**
1. Eksik Kültür Fonu = 800.000 × %3 = **24.000 TL** (Gümrük Uzlaşma Yönetmeliği md. 6/1 uyarınca aslı gümrük idaresince tahsil edilmediğinden uzlaşma ve GK 234 cezası kapsamı dışındadır; ancak ÖTV ve KDV matrahına girer).
2. Kültür Fonunun ÖTV matrahına girmemesinden doğan fark ÖTV = 24.000 × %5 = **1.200 TL**
3. Fark KDV = (24.000 + 1.200) × %18 = 25.200 × %18 = **4.536 TL**
4. Ek tahakkuk toplamı (fark gümrük vergileri) = 1.200 + 4.536 = **5.736 TL**
5. GK md. 234/1-b idari para cezası (3 kat) = 5.736 × 3 = **17.208 TL**
6. Uzlaşmaya konu toplam alacak = 5.736 + 17.208 = **22.944 TL**
**SONUÇ:** 22.944 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 234/1-b (vergi farkının 3 katı ceza); GK md. 244/1 (uzlaşma kapsamı); Gümrük Uzlaşma Yönetmeliği md. 6/1 (`GUMRUK_MEVZUATI_TUMU.md:40015`: *"Gümrük vergilerinin matrahına giren, ancak aslı gümrük idarelerince takip ve tahsil edilmeyen vergi ve benzeri mali yükler uzlaşmaya konu edilemez."* ); KDVK md. 21/b; ÖTVK md. 11/3.
**DOĞRULAMA:** Ters kontrol: 24.000 × (1,05 × 1,18 − 1) × 4 = 24.000 × 0,239 × 4 = 22.944 TL. Çeldiriciler: A (22.080) = 24.000 × (%5 + %18) × 4; D (46.944) = 22.944 + 24.000 (Kültür Fonu dahil). `Hesaplamaçıkmış.md` (soru 2) ile birebir aynı.

---

### GM-2021-083 — Beyan edilmeyen lisans ödemesinde zamanaşımı, GK 234 cezası ve peşin ödeme indirimi
**Soru özeti:** 01.07.2021 tarihinde yapılan sonradan kontrolde, 02.01.2018 tarihli sözleşme gereği kıymete dahil edilmesi gereken ve her yıl Nisan ayında ödenip aynı ay ithalatı yapılan lisans ödemelerinin (2018: 12.000 USD, kur 4 TL; 2019: 10.000 USD, kur 5 TL; 2020: 14.000 USD, kur 7 TL) beyan edilmediği ve KDV ödenmediği anlaşılmıştır. GV %10, KDV %18 iken vergi ve cezaları kanun yoluna başvurmadan ödemek isteyen yükümlüden yapılacak toplam tahsilat tutarı sorulmaktadır.
**Şıklar:** A) 143.338 B) 176.416 C) 189.826 D) 196.000 E) 233.632 | **Resmî cevap:** A
**VERİLER:**
- Kontrol tarihi: 01.07.2021
- Nisan 2018: 12.000 USD × 4 TL = 48.000 TL (3 yıllık zamanaşımı dolmuş)
- Nisan 2019: 10.000 USD × 5 TL = 50.000 TL
- Nisan 2020: 14.000 USD × 7 TL = 98.000 TL
- GV: %10 | KDV: %18 | Kanun yoluna başvurmadan peşin ödeme (%25 indirim → %75 tahsil)
**ADIM ADIM ÇÖZÜM:**
1. Zamanaşımı incelemesi (GK md. 197/2): Nisan 2018 ithalatı 01.07.2021 itibarıyla 3 yıllık tahakkuk zamanaşımını aşmıştır → **48.000 TL hariç**.
2. Ek tahakkuka esas eksik kıymet = 50.000 + 98.000 = **148.000 TL**
3. Eksik GV = 148.000 × %10 = **14.800 TL**
4. Eksik KDV = (148.000 + 14.800) × %18 = 162.800 × %18 = **29.304 TL**
5. Toplam eksik vergi = 14.800 + 29.304 = **44.104 TL**
6. GK md. 234/1-b para cezası (3 kat) = 44.104 × 3 = **132.312 TL**
7. Peşin ödeme indirimi (5326 s. Kabahatler Kanunu md. 17/6 — dörtte üçü tahsil): 132.312 × 0,75 = **99.234 TL**
8. Toplam tahsilat = 44.104 + 99.234 = **143.338 TL**
**SONUÇ:** 143.338 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 197/2 (`GUMRUK_MEVZUATI_TUMU.md:38285`: yükümlülüğün doğduğu tarihten itibaren 3 yıl); GK md. 27/1-c; GK md. 234/1-b; 5326 s. Kabahatler Kanunu md. 17/6 (kanun yoluna başvurmadan önce ödeme hâlinde idari para cezasının 3/4'ü tahsil edilir).
**DOĞRULAMA:** Ters kontrol: 148.000 × (1,10 × 1,18 − 1) × (1 + 3 × 0,75) = 148.000 × 0,298 × 3,25 = 143.338 TL. Tüm çeldiriciler doğrulanır: B (176.416) indirim yoksa; C (189.826) 2018 zamanaşımı dikkate alınmazsa; E (233.632) hem 2018 dahil hem indirim yoksa. `Hesaplamaçıkmış.md` (soru 3) ile uyumlu.

---

### GM-2021-084 — Gümrük kıymeti: avans, lisans, bedelsiz aksam, satın alma komisyonu, ilk dizayn
**Soru özeti:** Vietnam'dan CIF İstanbul elektronik aksamlı makine ithalatında: yurt dışında üretici bulma/temsil için (Y) komisyoncusuna 5.000 USD, üretici (X)'e 10.000 USD avans + 20.000 USD mal bedeli, Çin'deki hak sahibi (Z)'ye imalat prosesleri için sözleşme gereği 1.000 USD lisans ücreti, Hindistan'dan alınıp üreticiye bedelsiz gönderilen 10.000 USD elektronik aksam, üreticinin araştırma ve ilk dizayn taslak gideri 5.000 USD, alıcının kendi hesabına 1.000 USD pazarlama gideri ve satıştan bağımsız tekrar satış hakkı için 5.000 USD ödenmiştir. Kur 1 USD = 8 TL iken gümrük kıymeti (TL) sorulmaktadır.
**Şıklar:** A) 248.000 B) 253.000 C) 328.000 D) 333.000 E) 334.000 | **Resmî cevap:** C
**VERİLER:**
- Dahil: Avans (10.000 USD) + CIF mal bedeli (20.000 USD) + satış sözleşmesi gereği lisans (1.000 USD) + bedelsiz aksam (10.000 USD)
- Hariç: Satın alma komisyonu (5.000 USD), araştırma ve ilk dizayn taslak gideri (5.000 USD), kendi hesabına pazarlama (1.000 USD), satıştan bağımsız tekrar satış hakkı (5.000 USD)
- Kur: 1 USD = 8 TL
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti (USD) = 10.000 + 20.000 + 1.000 + 10.000 = **41.000 USD**
2. Gümrük kıymeti (TL) = 41.000 × 8 = **328.000 TL**
**SONUÇ:** 328.000 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 24/3-a (avans ve bedel); GK md. 27/1-b-i (bedelsiz sağlanan aksam/parça); GK md. 27/1-c (satış koşulu lisans); GK md. 27/4 ve 28/1-e (satın alma komisyonu hariç); GY md. 51/2 (araştırma ve ilk dizayn taslak giderleri hariç); GK md. 24/3-b (pazarlama hariç); GK md. 27/5-b (satış koşulu olmayan tekrar satış hakkı hariç).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 4) ile birebir aynı (41.000 × 8 = 328.000 TL).

---

### GM-2021-085 — EXW ithalatta gümrük kıymeti: iç nakliye, yükleme demurajı, satıcı garantisi
**Soru özeti:** Hindistan'dan EXW Mumbai 1.000 adet × 25 USD elektronik alet ithal edilmektedir. Fabrika–ihraç limanı taşıması 500 USD, banka transfer masrafı 200 TL, yükleme limanı demurajı 750 USD, Mersin limanı boşaltma demurajı 600 USD, Mersin limanı boşaltma masrafı 500 USD, Mersin–Ankara nakliyesi 1.000 TL, ithalattan sonra bakım (faturada ayrı) 1.000 USD ve satış sözleşmesi gereği satıcı tarafından sağlanan garanti bedeli 500 USD'dir. Kur 1 USD = 8 TL iken gümrük kıymeti (TL) sorulmaktadır.
**Şıklar:** A) 210.000 B) 214.000 C) 218.800 D) 220.000 E) 221.000 | **Resmî cevap:** B
**VERİLER:**
- Dahil: EXW mal bedeli (1.000 × 25 = 25.000 USD) + fabrika–ihraç limanı taşıması (500 USD) + yükleme limanı demurajı (750 USD) + sözleşme gereği satıcı garantisi (500 USD)
- Hariç: Banka masrafı (200 TL), Mersin demurajı (600 USD), Mersin boşaltma (500 USD), Mersin–Ankara nakliye (1.000 TL), ithalat sonrası bakım (1.000 USD)
- Kur: 1 USD = 8 TL
**ADIM ADIM ÇÖZÜM:**
1. EXW eşya bedeli = 1.000 × 25 = **25.000 USD**
2. Gümrük kıymeti (USD) = 25.000 + 500 + 750 + 500 = **26.750 USD**
3. Gümrük kıymeti (TL) = 26.750 × 8 = **214.000 TL**
**SONUÇ:** 214.000 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 24/1 ve 24/3-a (satış sözleşmesi gereği satıcıya ödenen garanti bedeli fiilen ödenen fiyatın parçasıdır); GK md. 27/1-e ve 2009/32 sayılı Genelge (ihraç ülkesi iç nakliyesi ve giriş limanına varış öncesi demuraj kıymete dahil; varış sonrası demuraj/boşaltma/iç nakliye GK md. 28/1-a uyarınca hariç); GK md. 28/1-b (ithalat sonrası bakım hariç).
**DOĞRULAMA:** A şıkkı (210.000) satıcı garantisi hariç bırakılırsa, C şıkkı (218.800) Mersin demurajı (600 USD) eklenirse çıkar. `Hesaplamaçıkmış.md` (soru 5) ile birebir aynı.

---

### GM-2021-086 — Hesaplanmış kıymet yöntemi (malzeme, genel gider, %15 kâr, bedelsiz fiş)
**Soru özeti:** 10.000 adet elektrikli matkabın gümrük kıymeti hesaplanmış kıymet yöntemine göre belirlenecektir. Üretici kayıtlarına göre: dış malzeme 10.000, yerli malzeme 8.000, fabrika sabit 1.000, üretim ücretleri 2.000, dış paketleme 700, satış masrafları 400, idari masraflar 100, ihracatçı ülkede taşıma 100, yurt dışı taşıma/sigorta 600 USD; CIF fiyat üzerinden %15 kâr; ithalatçının ücretsiz sağladığı 10.000 elektrik fişi 5.000 USD; yurt içi taşıma 1.000 USD'dir. Gümrük kıymeti (USD) sorulmaktadır.
**Şıklar:** A) 26.335 B) 27.900 C) 30.760 D) 31.335 E) 32.085 | **Resmî cevap:** D
**VERİLER:**
- Üretici maliyet, genel gider ve giriş limanına kadar nakliye/sigorta (i–vii, ix, x): 10.000 + 8.000 + 1.000 + 2.000 + 700 + 400 + 100 + 100 + 600 = 22.900 USD
- Kâr: CIF maliyet üzerinden %15
- İthalatçının bedelsiz sağladığı elektrik fişi (xi): 5.000 USD
- Yurt içi taşıma (xii): 1.000 USD (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Üreticinin CIF maliyeti = 10.000 + 8.000 + 1.000 + 2.000 + 700 + 400 + 100 + 100 + 600 = **22.900 USD**
2. Kâr (%15) = 22.900 × %15 = **3.435 USD** (üretici, alıcının bedelsiz sağladığı fiş üzerinden kâr hesaplamaz)
3. Alıcının bedelsiz sağladığı elektrik fişi (GK 27/1-b-i) = **5.000 USD**
4. Hesaplanmış gümrük kıymeti = 22.900 + 3.435 + 5.000 = **31.335 USD**
**SONUÇ:** 31.335 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 25/2-d ve GY md. 49/2 (malzeme + imalat + mutat kâr ve genel giderler + GK 27/1-e nakliye/sigorta); GK md. 27/1-b-i (bedelsiz sağlanan parça); GK md. 28/1-a (yurt içi taşıma hariç).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 6) ara satırında 22.900 yerine sehven 22.990 yazılmış ancak kâr ve toplam 22.900 üzerinden doğru hesaplanarak 31.335 bulunmuştur (`2021_not.md` ile teyitli). E şıkkı (32.085) = 27.900 × 1,15 (fişe de %15 kâr uygulanırsa).

---

### GM-2021-087 — Kısmen peşin kısmen mal mukabili ithalatta KDV matrahı (GV, KKDF, ÖTV)
**Soru özeti:** ABD'den 100.000 litre kolalı gazoz (22.02) CIF İzmir 10.000 USD bedelle ithal edilmektedir. 2.000 USD sipariş aşamasında peşin (kur 8,50 TL), 8.000 USD mal mukabili ödenmiştir. Beyanname tescil tarihinde 1 USD = 8 TL'dir. GV %9,6, ÖTV %35 (asgari maktu: -), KKDF %6, KDV %8 iken KDV matrahı (TL) sorulmaktadır.
**Şıklar:** A) 108.000 B) 123.072 C) 123.552 D) 124.848 E) 131.274 | **Resmî cevap:** C
**VERİLER:**
- CIF: 10.000 USD (2.000 USD peşin, 8.000 USD mal mukabili)
- Tescil kuru: 1 USD = 8 TL (sipariş kuru 8,50 TL dikkate alınmaz)
- GV: %9,6 | KKDF: %6 (yalnız vadeli 8.000 USD) | ÖTV: %35
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti (GK md. 30 — tescil tarihindeki kur) = 10.000 × 8 = **80.000 TL**
2. Gümrük Vergisi = 80.000 × %9,6 = **7.680 TL**
3. KKDF (yalnız mal mukabili 8.000 USD) = (8.000 × 8) × %6 = 64.000 × %6 = **3.840 TL**
4. ÖTV matrahı = 80.000 + 7.680 + 3.840 = **91.520 TL**
5. ÖTV = 91.520 × %35 = **32.032 TL**
6. KDV matrahı = 91.520 + 32.032 = **123.552 TL**
**SONUÇ:** 123.552 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 30 (yükümlülüğün başladığı tarihteki kur); 6 sayılı KKDF Tebliği (vadeli ödeme tutarı üzerinden %6); 4760 s. ÖTVK md. 11/3; 3065 s. KDVK md. 21/a–b.
**DOĞRULAMA:** USD bazlı ters kontrol: (10.000 + 960 + 480) × 1,35 = 11.440 × 1,35 = 15.444 USD × 8 = 123.552 TL. D şıkkı (124.848) tüm 10.000 USD'ye KKDF uygulanması hâlidir. `Hesaplamaçıkmış.md` (soru 7) ile birebir aynı.

---

### GM-2021-088 — Aynı eşyanın satış bedeli yönteminde miktar düzeltmesi
**Soru özeti:** Toptancı ithalatçı (A), ilişkili satıcı (X)'ten 2.000 adet eşyayı tanesi 2 USD'den almış; ilişki fiyatı etkilediğinden satış bedeli reddedilmiştir. Aynı ülkede (Y) tarafından üretilen ve aynı ticari düzeyde 3.000 adet satılıp 2,5 USD birim fiyatla kabul edilen aynı eşyanın fiyat listesinde: 2.500 adetten düşük toptan alımlar 3 USD, 2.500 adet ve üzeri 2,5 USD, perakende 3,5 USD'dir. Aynı eşyanın satış bedeli yöntemine göre gümrük kıymeti (USD) sorulmaktadır.
**Şıklar:** A) 4.000 B) 5.000 C) 6.000 D) 7.000 E) 9.000 | **Resmî cevap:** C
**VERİLER:**
- İthal miktarı: 2.000 adet (toptancı düzeyi)
- Fiyat listesi: toptan <2.500 adet → 3 USD; toptan ≥2.500 adet → 2,5 USD; perakende → 3,5 USD
**ADIM ADIM ÇÖZÜM:**
1. GY md. 46/2 gereği aynı ticari düzeyde (toptancı) farklı miktardaki emsal satış (3.000 adet @2,5 USD), kesin delil niteliğindeki fiyat listesiyle miktar farkı yönünden düzeltilir: 2.000 < 2.500 olduğundan birim fiyat = **3 USD**.
2. Gümrük kıymeti = 2.000 × 3 = **6.000 USD**
**SONUÇ:** 6.000 USD → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 25/2-a; GY md. 46/2 (farklı miktarlardaki aynı eşyanın satış bedeli, kesin delillerle ispatlanan miktar farkı düzeltmesi yapılarak kullanılır).
**DOĞRULAMA:** A (4.000) reddedilen beyan, B (5.000) düzeltmesiz 2,5 USD, D (7.000) perakende 3,5 USD çeldiricisidir. `Hesaplamaçıkmış.md` (soru 8) ile birebir aynı.

---

### GM-2021-089 — Gümrük kıymeti: dolaylı ödeme, hudut nakliyesi, satış koşulu eğitim ve lisans
**Soru özeti:** ABD'den CIF Amsterdam 3 makine × 100.000 USD alınmıştır. Amsterdam–İstanbul 5.000 USD karayolu taşımasının 4.500 USD'si Amsterdam–Kapıkule, 500 USD'si Kapıkule–İstanbul arasıdır. Ayrıca satıcının (Y)'ye 9.000 USD borcu üstlenilmiş, ihraç limanında 500 USD demuraj ödenmiş, %30 ortaklığa 100.000 USD temettü ve 3.000 USD huzur hakkı ödenmiş, teslimattan önce fabrikada 2 günlük eğitim için satış sözleşmesi koşulu gereği 2.000 USD ödenmiş, ithalattan sonra 5.000 USD montaj bedeli, sözleşme hükmü gereği makine yazılımı için (Y)'ye 3.000 USD lisans ücreti, Türkiye boşaltma limanında 500 USD demuraj ile yurt içi ardiye/mesai/tahlil/müşavirlik ödenmiştir. Kur 1 USD = 8 TL iken gümrük kıymeti (TL) sorulmaktadır.
**Şıklar:** A) 2.552.000 B) 2.552.600 C) 2.556.000 D) 2.592.000 E) 3.376.000 | **Resmî cevap:** A
**VERİLER:**
- Dahil: 3 × 100.000 = 300.000 USD (CIF Amsterdam) + 4.500 USD (Amsterdam–Kapıkule) + 9.000 USD (satıcının borcu) + 500 USD (ihraç limanı demurajı) + 2.000 USD (teslimattan önce satış koşulu eğitim) + 3.000 USD (sözleşme gereği yazılım lisansı)
- Hariç: 500 USD (Kapıkule–İstanbul), 100.000 USD (temettü), 3.000 USD (huzur hakkı), 5.000 USD (ithalat sonrası montaj), 500 USD (TR demuraj), 600+400 TL (ardiye), 100 TL (fazla mesai), 100 TL (tahlil), 500 TL (müşavirlik)
- Kur: 1 USD = 8 TL
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti (USD) = 300.000 + 4.500 + 9.000 + 500 + 2.000 + 3.000 = **319.000 USD**
2. Gümrük kıymeti (TL) = 319.000 × 8 = **2.552.000 TL**
**SONUÇ:** 2.552.000 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 24/3-a (dolaylı ödeme ve teslimat öncesi satış koşulu eğitim); GK md. 27/1-c ve GY md. 56 (satış koşulu yazılım lisansı); GK md. 27/1-e ve GY md. 43/1-e (karayolunda ilk hudut gümrüğüne — Kapıkule — kadar nakliye/sigorta + ihraç limanı demurajı); GK md. 28/1-a–b (giriş sonrası nakliye/demuraj ve ithalat sonrası montaj hariç); temettü ve huzur hakkı eşyayla ilgisiz olduğundan hariç.
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 9) ile birebir aynı. *(Not: Teslimattan önce satış koşulu olarak alınan 2.000 USD eğitim bedelinin burada kıymete dahil edilmesi, GM-2022-089'daki tartışma açısından kritik karşılaştırma noktasıdır.)*

---

### GM-2021-090 — İthalatta KDV matrahı: varış demurajı, tescil öncesi ardiye ve fazla mesai
**Soru özeti:** 89. sorudaki verilerle (diğer vergiler ihmal edilerek) ithalatta KDV matrahı (TL) sorulmaktadır.
**Şıklar:** A) 2.556.600 B) 2.556.700 C) 2.556.900 D) 2.557.100 E) 2.557.400 | **Resmî cevap:** B
**VERİLER:**
- Gümrük kıymeti (S89): 2.552.000 TL
- Türkiye boşaltma limanı demurajı (ix): 500 USD × 8 = 4.000 TL (DAHİL)
- Tescil tarihine kadar ardiye (x): 600 TL (DAHİL); tescil sonrası ardiye: 400 TL (HARİÇ)
- Tescil öncesi fazla mesai (xi): 100 TL (DAHİL)
- KDV dahil tahlil ücreti (100 TL) ve KDV dahil gümrük müşavirliği (500 TL): zaten KDV'li olduklarından HARİÇ
**ADIM ADIM ÇÖZÜM:**
1. KDV matrahı = 2.552.000 + 4.000 + 600 + 100 = **2.556.700 TL**
**SONUÇ:** 2.556.700 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** 3065 s. KDVK md. 21/a–b–c (gümrük kıymeti + tescil tarihine kadar yapılan vergilendirilmeyen giderler); 2009/32 sayılı Genelge (varış sonrası demuraj her durumda KDV matrahına dahil edilir).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 10) metninde `ANT.GİDERİ (600 TL + 400 TL)` yazılsa da toplama yalnız 600 TL katılarak 2.556.700 bulunmuştur (`2021_not.md` notuyla teyitli). Tescil sonrası 400 TL ardiye eklenseydi D şıkkı (2.557.100) çıkardı.

---

## GM 2022 (13 Kasım 2022)

### GM-2022-041 — Antrepo götürü teminatı (alan esaslı kademeli hesap, GY 527/2)
**Soru özeti:** 10.000 m²'lik bir saha içinde 2.200 m² açık ve 6.000 m² kapalı alandan oluşan bir antrepo için verilecek götürü teminat tutarı sorulmaktadır.
**Şıklar:** A) 4.500.000 TL B) 4.600.000 TL C) 5.000.000 TL D) 5.500.000 TL E) 6.500.000 TL | **Resmî cevap:** C
**VERİLER:**
- Saha alanı: 10.000 m² (tuzak veri — antrepo alanı açık + kapalı alandır)
- Antrepo alanı: 2.200 + 6.000 = 8.200 m²
- Sınav tarihindeki (13 Kasım 2022) GY md. 527/2 tutarları: ilk 1.000 m² için 1.000.000 TL; 1.000 m²'den sonraki her 1.000 m² (altındaki artışlar 1.000 m²'ye tamamlanır) için 500.000 TL (üst sınır 20.000.000 TL).
**ADIM ADIM ÇÖZÜM:**
1. Toplam antrepo alanı = 2.200 + 6.000 = **8.200 m²**
2. İlk 1.000 m² sonrası kalan alan = 8.200 − 1.000 = 7.200 m² → 1.000 m²'nin altındaki artış (200 m²) 1.000 m²'ye tamamlanır → **8 dilim** (8.000 m²).
3. Sınav tarihindeki (2022) götürü teminat = 1.000.000 + (8 × 500.000) = **5.000.000 TL**
**SONUÇ:** 5.000.000 TL → şık C | Resmî: C | **Durum: TAMAM** *(sınav tarihindeki yürürlükteki GY md. 527/2 tutarlarıyla)*
**DAYANAK:** GY md. 527/2-a–b (alan bazlı kademeli götürü teminat ve 1.000 m²'ye yukarı tamamlama kuralı). Aynı sınavdaki `GM-2022-068-A` şıkkı da 2022 tarihindeki 20.000.000 TL üst sınırı teyit etmektedir.
**DOĞRULAMA:** Çeldiriciler tam oturur: A (4.500.000) = 7 dilim (aşağı yuvarlama); B (4.600.000) = 7,2 dilim (yuvarlamasız); D (5.500.000) = 10.000 m² saha tamamı (9 dilim).
**TARTIŞMA/ÇELİŞKİ (GÜNCEL MEVZUAT GÜNCELLEMESİ):** GY md. 527/2 tutarları 2022 sonrasında güncellenmiştir (`GUMRUK_MEVZUATI_TUMU.md:24519-24525`):
> *"a) 1.000 m² veya 2.000 m³'e kadar olanlar için 3.000.000 TL. b) 1.000 m²'den sonraki her 1.000 m² için 1.000.000 TL (1.000 m²'nin altındaki artışlar 1.000 m²'ye tamamlanır). ... ç) Bir antrepo için hesaplanan götürü teminatın 40.000.000 TL'yi aşması durumunda aşan miktar dikkate alınmaz."*
Güncel tutarlarla aynı soru çözülürse: 3.000.000 + (8 × 1.000.000) = **11.000.000 TL** çıkar (2022 şıklarında yoktur; `2022_not.md` ile uyumlu).

---

### GM-2022-089 — Gümrük kıymeti: dahili vergi düşümü, dolaylı ödeme, satış komisyonu, eğitim çelişkisi
**Soru özeti:** ABD'den EXW sınai makine ithalatında: eşya bedeli 80.000 USD (faturada ayrı gösterilen ve alıcı lehine düzeltme yapılan 1.000 USD ihraç ülkesi dahili vergisi dahil), satıcının (Y)'ye 20.000 USD borcunun üstlenilmesi, fabrika–liman 500 USD, İzmir'e nakliye 900 USD + sigorta 100 USD, satış komisyonu 3.000 USD, ihraç limanı demurajı 500 USD, satış sözleşmesinde yer alan koşullar çerçevesinde alınan eğitim 1.000 USD, ithalattan sonra montaj 5.000 USD, Japonya'dan alınıp bedelsiz gönderilen kumanda paneli 1.500 USD, TR boşaltma limanı demurajı 500 USD, tescile kadar 500 TL + sonrası 500 TL ardiye, tescil öncesi 500 TL fazla mesai, 1.000 TL gümrük müşaviri, 5.000 TL Ankara nakliyesi vardır. Kur 1 USD = 1 TL iken gümrük kıymeti (TL) sorulmaktadır.
**Şıklar:** A) 105.500 TL B) 106.000 TL C) 106.500 TL D) 108.500 TL E) 111.500 TL | **Resmî cevap:** A
**VERİLER:**
- Net eşya bedeli (I − II): 80.000 − 1.000 = 79.000 USD (GY md. 45/1-g)
- Dahil: Satıcı borcu (20.000) + fabrika–liman (500) + navlun (900) + sigorta (100) + satış komisyonu (3.000) + ihraç demurajı (500) + sözleşme çerçevesinde alınan eğitim (1.000) + bedelsiz kumanda paneli (1.500)
- Hariç: İthalattan sonra montaj (5.000), TR demuraj (500), ardiye, fazla mesai, müşavirlik, Ankara nakliyesi
- Kur: 1 USD = 1 TL
**ADIM ADIM ÇÖZÜM:**
1. Net eşya bedeli (ihraç ülkesi dahili vergisi düşülmüş) = 80.000 − 1.000 = **79.000 USD**
2. GK 24/3-a ve GK 27 ilaveleri = 20.000 + 500 + 900 + 100 + 3.000 + 500 + 1.000 (eğitim) + 1.500 = **27.500 USD**
3. Gümrük kıymeti = (79.000 + 27.500) × 1 = **106.500 TL**
**SONUÇ:** 106.500 TL → şık C | Resmî: A (105.500 TL) | **Durum: FARK**
**DAYANAK:** GK md. 24/3-a; GY md. 45/1-g (alıcı lehine düşülen ihraç ülkesi dahili vergisi hariç); GK md. 27/1-a-i (satış komisyonu dahil); GK md. 27/1-b-i (bedelsiz kumanda paneli dahil); GK md. 27/1-e ve 2009/32 Genelge (yurt dışı taşıma, sigorta, ihraç demurajı dahil); GK md. 28/1-a–b (ithalat sonrası montaj ve TR nakliye/demuraj hariç).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 85) ve `2022_not.md` de 106.500 TL (şık C) sonucunu vermekte ve resmî cevapla çelişkiyi not etmektedir.
**TARTIŞMA/ÇELİŞKİ:**
- **Resmî cevabı (A = 105.500 TL) veren yorum:** VIII no.lu madde (*"(X) firmasınca, söz konusu makinenin kullanımına ilişkin satış sözleşmesinde yer alan koşullar çerçevesinde alınan eğitim nedeniyle 1.000 ABD Doları ödenmiştir"*) gümrük kıymetine dahil edilmezse 106.500 − 1.000 = **105.500 TL (şık A)** bulunur.
- **Mevzuat değerlendirmesi ve GM-2021-089 ile karşılaştırma:**
  - `GUMRUK_MEVZUATI_TUMU.md:15837` (GK md. 24/3-a): *"Fiilen ödenen veya ödenecek fiyat, ithal eşyası için alıcının, satıcıya veya satıcı yararına yaptığı veya yapması gereken ödemelerin toplamıdır. Bu fiyat, ithal eşyasının satış koşulu olarak, alıcının satıcıya veya satıcının bir yükümlülüğünü karşılamak üzere üçüncü bir kişiye yaptığı veya yapacağı tüm ödemeleri kapsar."*
  - `GUMRUK_MEVZUATI_TUMU.md:15927` (GK md. 28/1-b): *"Sınai tesis, makina veya teçhizat gibi, ithal eşyası için **ithalattan sonra** yapılan inşa, kurma, montaj, bakım veya teknik yardıma ilişkin giderler"* kıymete dahil edilmez.
  - Soru metninde IX. maddede açıkça *"ithalattan sonra ... montajı yapılacaktır"* denilmesine karşın, VIII. maddede eğitimin **ithalattan sonra** yapıldığına dair bir ibare yoktur; aksine *"satış sözleşmesinde yer alan koşullar çerçevesinde alınan eğitim nedeniyle 1.000 ABD Doları ödenmiştir"* (geçmiş zaman) ifadesi kullanılmıştır. Nitekim bir önceki yılın neredeyse aynı şablondaki **GM-2021-089 (vi)** sorusunda satış sözleşmesi gereği ödenen eğitim kıymete **dahil edilmiştir**. Sınav komisyonunun 2022'de *"teslimattan önce"* ibaresini metinden çıkarıp eğitimi GK 28/1-b kapsamında *"teknik yardım"* sayarak hariç tuttuğu anlaşılmaktadır (ve S90 resmî cevabında da KDV matrahına katmamıştır). Ancak metinde *"ithalattan sonra"* kaydı bulunmadığından GK 24/3-a uyarınca 106.500 TL (C) daha sağlam kanuni yorumdur.

---

### GM-2022-090 — İthalatta KDV matrahı (S89 devamı: TR demuraj, ardiye, fazla mesai)
**Soru özeti:** 89. sorudaki verilerle (diğer vergiler ihmal edilerek, kur 1 USD = 1 TL) ithalatta KDV matrahı (TL) sorulmaktadır.
**Şıklar:** A) 107.000 TL B) 107.500 TL C) 107.700 TL D) 108.000 TL E) 110.000 TL | **Resmî cevap:** A
**VERİLER:**
- Gümrük kıymeti (S89 ana çözüm): 106.500 TL (S89 resmî: 105.500 TL)
- TR boşaltma limanı demurajı (XI): 500 USD × 1 = 500 TL (DAHİL)
- Tescile kadar ardiye (XII): 500 TL (DAHİL); tescil sonrası ardiye: 500 TL (HARİÇ)
- Tescil öncesi fazla mesai (XIII): 500 TL (DAHİL)
- Gümrük müşaviri (1.000 TL) ve Ankara nakliyesi (5.000 TL): yurt içi KDV'li hizmetler → HARİÇ
**ADIM ADIM ÇÖZÜM:**
1. KDVK md. 21/b–c eklemeleri = 500 (TR demuraj) + 500 (tescil öncesi ardiye) + 500 (fazla mesai) = **1.500 TL**
2. KDV matrahı = 106.500 + 1.500 = **108.000 TL**
**SONUÇ:** 108.000 TL → şık D | Resmî: A (107.000 TL) | **Durum: FARK**
**DAYANAK:** 3065 s. KDVK md. 21/a–b–c (`SAİR MEVZUAT KİTABI.md:8100-8108`); 2009/32 sayılı Genelge (TR demuraj her durumda KDV matrahına dahil).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 86) ve `2022_not.md` de 108.000 TL (şık D) bulmaktadır.
**TARTIŞMA/ÇELİŞKİ:** Bu fark doğrudan `GM-2022-089`'daki 1.000 TL eğitim gideri ayrımından kaynaklanmaktadır: S89'un resmî GK değeri (105.500 TL) esas alınıp eğitim gideri KDV matrahına da dahil edilmezse 105.500 + 1.500 = **107.000 TL (şık A — Resmî)** elde edilir. Eğitim giderinin GK dışı bırakılıp KDVK 21/c kapsamında vergilendirilmemiş gider olarak KDV matrahına eklenmesi hâlinde dahi sonuç yine 108.000 TL (D) olur; resmî cevabın 107.000 TL olması, komisyonun eğitimi ithalat sonrası montaj gibi tamamen ithalat sonrası işlem kabul ettiğini doğrulamaktadır.

---

### GM-2022-091 — Bedelsiz kullanılmış araç ithalatında KDV, diplomatik indirim ve amortisman
**Soru özeti:** Yurt dışı görevden dönen diplomatik pasaportlu kamu görevlisi, 2020 model olup 2020 yılında Almanya'da %10 KDV dahil 55.000 Euro satış fiyatıyla ve %10 diplomatik indirimle (taşıt kıymeti, diplomatik indirim ve KDV faturada ayrı) satın aldığı aracını 2022 yılında ithal etmektedir. Navlun ve sigorta ihmal edilerek vergilere esas kıymet (Euro) sorulmaktadır.
**Şıklar:** A) 27.000 B) 31.500 C) 32.400 D) 35.000 E) 36.000 | **Resmî cevap:** B
**VERİLER:**
- %10 KDV dahil fiyat: 55.000 EUR | Diplomatik indirim: %10 (faturada ayrı)
- Model yılı = alış yılı: 2020 | İthalat yılı: 2022
- Amortisman (normal yöntem): 2020 (%0), 2021 (%20), 2022 (%10) → toplam %30
**ADIM ADIM ÇÖZÜM:**
1. KDV hariç fiyat = 55.000 / 1,10 = **50.000 EUR**
2. %10 diplomatik indirim düşümü = 50.000 − (50.000 × %10) = **45.000 EUR**
3. Amortisman indirimi (2021 için %20 = 9.000 EUR + 2022 için %10 = 4.500 EUR) = **13.500 EUR**
4. Vergilere esas kıymet = 45.000 − 13.500 = **31.500 EUR**
**SONUÇ:** 31.500 EUR → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 167/5-a; GY md. 45/1-g (ihraç ülkesi dahili KDV'si düşülür); 2009/15481 sayılı Karar ve Eski Model Eşya/Kullanılmış Taşıt kıymet düzenlemesi (faturada ayrı gösterilen diplomatik indirim düşülür; model yılı hariç ilk yıl %20, izleyen yıllar normal amortisman yöntemiyle %10 düşülür).
**DOĞRULAMA:** Çeldiricilerin tamamı doğrulanır: A (27.000) = %40 amortisman; C (32.400) = azalan bakiye (45.000 × 0,80 × 0,90); D (35.000) = diplomatik indirim düşülmeden (50.000 × 0,70). `Hesaplamaçıkmış.md` (soru 81) ile birebir aynı.

---

### GM-2022-092 — Gümrük kıymeti: FOB + navlun + sigorta; çoğaltma hakkı, montaj ve reklam hariç
**Soru özeti:** Hindistan'dan FOB 500.000 USD spor malzemesi ithal edilmektedir. Türkiye'de çoğaltma hakkı için 10.000 USD royalti, Türkiye'ye 8.000 USD nakliye, 1.000 USD sigorta, ithalattan sonra İzmir'de montaj için ayrı faturalanacak 1.000 USD ve kendi adına pazarlama/reklam için 5.000 USD ödenmiştir. Gümrük kıymeti (USD) sorulmaktadır.
**Şıklar:** A) 509.000 B) 510.000 C) 519.000 D) 520.000 E) 525.000 | **Resmî cevap:** A
**VERİLER:**
- Dahil: FOB (500.000 USD) + nakliye (8.000 USD) + sigorta (1.000 USD)
- Hariç: Türkiye'de çoğaltma hakkı royaltisi (10.000 USD), ithalat sonrası montaj (1.000 USD), kendi adına pazarlama/reklam (5.000 USD)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = 500.000 + 8.000 + 1.000 = **509.000 USD**
**SONUÇ:** 509.000 USD → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-e (nakliye ve sigorta dahil); GK md. 27/5-a ve 28/1-d (Türkiye'de çoğaltma hakkı hariç); GK md. 28/1-b (ithalat sonrası montaj hariç); GK md. 24/3-b (pazarlama/reklam hariç).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 76) ile birebir aynı.

---

### GM-2022-093 — Sigara ithalatında ÖTV III (B) cetveli hesabı (nispi, asgari maktu, maktu)
**Soru özeti:** 24.02 tarife pozisyonlu, CIF kıymeti 8.000 TL, nihai tüketiciye perakende satış fiyatı 30 TL/paket olan 1.000 paket (her pakette 20 dal) sigara ithal edilmektedir. GV %50, nispi ÖTV %60, asgari maktu ÖTV 0,80 TL/adet, maktu ÖTV 0,90 TL/paket iken ödenecek toplam ÖTV (TL) sorulmaktadır.
**Şıklar:** A) 7.200 TL B) 16.000 TL C) 16.900 TL D) 18.000 TL E) 18.900 TL | **Resmî cevap:** E
**VERİLER:**
- Miktar: 1.000 paket × 20 dal = 20.000 dal | Perakende satış fiyatı: 30 TL/paket
- Nispi ÖTV: %60 | Asgari maktu: 0,80 TL/dal | Maktu: 0,90 TL/paket
- CIF (8.000 TL) ve GV (%50): III (B) cetveli ÖTV hesabında kullanılmaz (tuzak veri)
**ADIM ADIM ÇÖZÜM:**
1. Perakende satış tutarı (ÖTVK md. 11/4) = 1.000 × 30 = **30.000 TL**
2. Nispi ÖTV = 30.000 × %60 = **18.000 TL**
3. Asgari maktu ÖTV = 20.000 × 0,80 = **16.000 TL**
4. Karşılaştırma (ÖTVK md. 11/5): max(18.000, 16.000) = **18.000 TL**
5. Maktu ÖTV = 1.000 × 0,90 = **900 TL**
6. Toplam ÖTV = 18.000 + 900 = **18.900 TL**
**SONUÇ:** 18.900 TL → şık E | Resmî: E | **Durum: TAMAM**
**DAYANAK:** 4760 s. ÖTVK md. 11/4 ve 11/5 (`SAİR MEVZUAT KİTABI.md:8986`: III sayılı liste B cetveli mallarında matrah perakende satış fiyatıdır; maktu vergi ile birlikte asgari maktu vergiden az olmamak üzere nispi vergi uygulanır).
**DOĞRULAMA:** Çeldiriciler tam doğrulanır: A (7.200) = 8.000 × 1,50 × %60; B (16.000) = yalnız AMV; C (16.900) = AMV + MV; D (18.000) = yalnız nispi. `Hesaplamaçıkmış.md` (soru 82) ile birebir aynı.

---

### GM-2022-094 — ÖTV ve KDV toplamı: yardım, satın alma komisyonu, Türkiye'de alınan plan çelişkisi
**Soru özeti:** Çin'deki üretici (Y)'ye elektronik eşya ürettirilerek CIF 90.000 USD bedelle ithal edilmektedir. Üretim için gerekli 5.000 USD değerindeki planlar (dahili vergiler ayrıca ödenmiştir) Türkiye'de satın alınarak (Y)'ye gönderilmiştir. Çin'de malzeme tedariki için temsil hizmeti veren (X) komisyoncusuna 1.000 USD ödenmiş, bu yolla Çin'deki tedarikçiden alınan 10.000 USD değerinde üretim malzemesi üretici (Y)'ye bedelsiz gönderilmiştir. Gümrük müşavirine KDV dahil 1.000 TL ödenmiştir. GV %10, KDV %10, ÖTV %20, kur 1 USD = 10 TL iken ithalat sırasında ödenmesi gereken vergilerin toplamı (TL) sorulmaktadır.
**Şıklar:** A) 420.000 TL B) 452.000 TL C) 455.200 TL D) 466.200 TL E) 471.200 TL | **Resmî cevap:** D
**VERİLER:**
- CIF fatura bedeli: 90.000 USD = 900.000 TL
- Çin'den tedarik edilip bedelsiz gönderilen üretim malzemesi: 10.000 USD = 100.000 TL (GK 27/1-b-i DAHİL)
- Türkiye'de satın alınan planlar (dahili vergiler ayrıca ödenmiş): 5.000 USD = 50.000 TL (GK 27/1-b-iv HARİÇ)
- Çin'deki temsilci (X) satın alma komisyonu: 1.000 USD = 10.000 TL (GK 28/1-e HARİÇ; yurt dışı KDV'siz gider → KDVK 21/c & ÖTVK 11/3 DAHİL)
- Gümrük müşaviri (KDV dahil): 1.000 TL (HARİÇ)
- GV %10 | ÖTV %20 | KDV %10 | Kur: 1 USD = 10 TL
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = 900.000 + 100.000 = **1.000.000 TL**
2. Gümrük Vergisi = 1.000.000 × %10 = **100.000 TL**
3. ÖTV matrahı (ÖTVK md. 11/3 = hesaplanacak ÖTV hariç KDV matrahı unsurları) = 1.000.000 (GK) + 100.000 (GV) + 10.000 (vergilendirilmemiş satın alma komisyonu) = **1.110.000 TL** → ÖTV = 1.110.000 × %20 = **222.000 TL**
4. KDV matrahı (KDVK md. 21) = 1.110.000 + 222.000 = **1.332.000 TL** → KDV = 1.332.000 × %10 = **133.200 TL**
5. Toplam vergi = 100.000 + 222.000 + 133.200 = **455.200 TL**
**SONUÇ:** 455.200 TL → şık C | Resmî: D (466.200 TL) | **Durum: FARK**
**DAYANAK:** GK md. 27/1-b-i (bedelsiz malzeme dahil); GK md. 27/1-b-iv (yalnız Türkiye dışında yapılan plan/taslak dahil → Türkiye'de yapılan plan GK hariç); GK md. 27/4 ve 28/1-e (satın alma komisyonu GK hariç); 3065 s. KDVK md. 21/c; 4760 s. ÖTVK md. 11/3.
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 78) ve `2022_not.md` de **455.200 TL (şık C)** sonucuna ulaşmaktadır.
**TARTIŞMA/ÇELİŞKİ:**
- **Resmî cevabı (D = 466.200 TL) üreten tam hesaplama tespit edildi:**
  Sınav komisyonu Türkiye'de satın alınan 5.000 USD (50.000 TL) plan bedelini, *"dahili vergiler (KDV) ayrıca ödenmiştir"* kaydı nedeniyle **KDV matrahından hariç** tutmuş, ancak Türkiye'deki plan alımında ÖTV ödenmediği gerekçesiyle **ÖTV matrahına dahil** etmiştir:
  - GV = 1.000.000 × %10 = **100.000 TL**
  - ÖTV matrahı = 1.000.000 + 100.000 + 10.000 (komisyon) + **50.000 (TR plan)** = 1.160.000 TL → ÖTV (%20) = **232.000 TL**
  - KDV matrahı = 1.000.000 + 100.000 + 10.000 (komisyon) + 232.000 (ÖTV) = 1.342.000 TL *(50.000 TL plan KDV matrahında yok)* → KDV (%10) = **134.200 TL**
  - Toplam = 100.000 + 232.000 + 134.200 = **466.200 TL (şık D — Resmî)**!
  *(Diğer şıklar da bu yapıyı teyit eder: B = 452.000 komisyon ve plan ikisi de hariç; C = 455.200 yalnız komisyon dahil; D = 466.200 komisyon ikisinde, plan yalnız ÖTV'de; E = 471.200 komisyon ve plan ikisi de ÖTV ve KDV'de.)*
- **Resmî cevabın kanun lafzına aykırılığı (birebir madde alıntısı):**
  - `SAİR MEVZUAT KİTABI.md:8983` (4760 s. ÖTVK md. 11/3):
    > *"3. (II), (III) ve (IV) SAYILI LİSTELERDEKİ mallar için VERGİNİN MATRAHI; bunların teslimi, ilk iktisabı ve İTHALİNDE, [III (B) cetvelindekiler hariç] HESAPLANACAK ÖTV HARİÇ, KDV MATRAHINI OLUŞTURAN unsurlardan teşekkül eder."*
  - `SAİR MEVZUAT KİTABI.md:8107` (3065 s. KDVK md. 21/c):
    > *"c) Gümrük beyannamesinin tescil tarihine kadar yapılan diğer giderler ve ödemelerden VERGİLENDİRİLMEYENLER ile mal bedeli üzerinden hesaplanan FİYAT FARKI, KUR FARKI gibi ödemeler."*
  - ÖTVK md. 11/3 açıkça ÖTV matrahını *"hesaplanacak ÖTV hariç, KDV matrahını oluşturan unsurlar"* olarak bağlamıştır. Dahili vergileri (KDV'si) ödendiği için KDVK md. 21/c kapsamı dışında kalan ve KDV matrahını oluşturmayan 50.000 TL plan bedelinin ÖTV matrahına alınması ÖTVK md. 11/3'ün açık hükmüyle çelişmektedir. Dolayısıyla ÖTVK md. 11/3 lafzına tam uygun sonuç **455.200 TL (C)**'dir. *(Çapraz sınav notu: Komisyon 3 yıl sonra **GM-2025-012**'de de KDV'si yurt içinde ödenmiş tescil öncesi ardiye için aynı doktrini uygulayarak gideri KDV matrahından hariç, ÖTV matrahına dahil saymıştır.)*

---

### GM-2022-095 — Noksan KDV beyanında kendiliğinden bildirim indirimi (GK 234/1-b ve 234/3)
**Soru özeti:** Yükümlü (A), 2021 yılında serbest dolaşıma soktuğu gümrük vergisinden muaf eşyanın gümrük kıymetini sehven yanlış beyan ederek 10.000 TL noksan KDV ödediğini muhasebe incelemesinde tespit etmiş ve durumu gümrük idaresince tespit yapılmadan önce idareye bildirmiştir. Uygulanacak KDV ceza miktarı sorulmaktadır.
**Şıklar:** A) GK 241/1 ceza tutarı B) 1.000 TL C) 3.000 TL D) 4.500 TL E) 30.000 TL | **Resmî cevap:** C
**VERİLER:**
- Noksan ödenen KDV: 10.000 TL
- Bildirim zamanı: Gümrük idaresince tespit edilmeden önce (GK md. 234/3)
**ADIM ADIM ÇÖZÜM:**
1. GK md. 234/1-b tam ceza (vergi farkının 3 katı) = 10.000 × 3 = **30.000 TL**
2. GK md. 234/3 kendiliğinden bildirim indirimi (%10 nispetinde uygulanır) = 30.000 × %10 = **3.000 TL** (GK md. 234/6 uyarınca 241/1 alt sınırından yüksektir).
**SONUÇ:** 3.000 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** 3065 s. KDVK md. 51 (`SAİR MEVZUAT KİTABI.md:8390`: ithalde matrah farklarından doğan KDV farklarına GK esasları dairesinde ceza uygulanır); GK md. 234/1-b, 234/3 ve 234/6 (`GUMRUK_MEVZUATI_TUMU.md:39409-39421`).
**DOĞRULAMA:** E (30.000) indirimsiz tam ceza, B (1.000) 3 kat atlanıp 10.000 × %10 alınan çeldiricidir. `Hesaplamaçıkmış.md` (soru 79) ile birebir aynı.

---

### GM-2022-096 — Gümrük kıymeti: bedelsiz aksam ve üreticiye taşıma bedeli (assist)
**Soru özeti:** Japonya'dan FOB 500 USD birim kıymetle 100 televizyon satın alınmıştır. Japonya–Türkiye navlun ve sigortası 5.000 USD'dir. Üretimde kullanılacak aksam Çin'den 4.000 USD'ye satın alınıp Japonya'daki satıcıya bedelsiz gönderilmiş ve bu taşıma için 1.000 USD ödenmiştir. Türkiye'de kendi hesabına 500 USD reklam/tanıtım harcaması yapılmıştır. Gümrük kıymeti (USD) sorulmaktadır.
**Şıklar:** A) 56.000 B) 56.500 C) 59.000 D) 60.000 E) 60.500 | **Resmî cevap:** D
**VERİLER:**
- FOB: 100 × 500 = 50.000 USD
- Japonya–Türkiye navlun+sigorta: 5.000 USD (DAHİL)
- Çin'den alınıp üreticiye bedelsiz gönderilen aksam (4.000 USD) + Japonya'ya taşıma (1.000 USD) = 5.000 USD (DAHİL)
- Türkiye'de reklam/tanıtım: 500 USD (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. CIF = 50.000 + 5.000 = **55.000 USD**
2. Yardım (assist) = 4.000 + 1.000 = **5.000 USD**
3. Gümrük kıymeti = 55.000 + 5.000 = **60.000 USD**
**SONUÇ:** 60.000 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-b-i ve GY Ek-8 (bedelsiz sağlanan aksam/parça ile bunun üreticiye teslimine ilişkin taşıma maliyetleri kıymete eklenir); GK md. 27/1-e (navlun/sigorta); GK md. 24/3-b (reklam hariç).
**DOĞRULAMA:** C (59.000) aksam taşıması unutulursa, E (60.500) reklam eklenirse çıkar. `Hesaplamaçıkmış.md` (soru 75) ile birebir aynı.

---

### GM-2022-097 — Viski ithalatında ÖTV III (A) cetveli hesabı (saf alkol litresi × AMV vs nispi)
**Soru özeti:** ÖTV III sayılı listenin (A) cetvelinde yer alan 22.08 tarife pozisyonlu, %40 alkol içeren, CIF değeri 10 USD olan 0,75 litrelik 1 şişe viski ithal edilmektedir. Nispi ÖTV %50, Asgari Maktu Vergi Tutarı 600 TL/litre (saf alkol), kur 1 USD = 10 TL olup ÖTV dışındaki vergiler dikkate alınmayacaktır. ÖTV tutarı (TL) sorulmaktadır.
**Şıklar:** A) 50 TL B) 180 TL C) 230 TL D) 240 TL E) 450 TL | **Resmî cevap:** B
**VERİLER:**
- CIF: 10 USD × 10 TL = 100 TL | Hacim: 0,75 L | Alkol oranı: %40
- Nispi ÖTV: %50 | AMV: 600 TL / saf alkol litresi
**ADIM ADIM ÇÖZÜM:**
1. Nispi ÖTV = 100 × %50 = **50 TL**
2. Saf alkol miktarı = 0,75 L × %40 = **0,30 litre**
3. Asgari Maktu ÖTV = 0,30 × 600 = **180 TL**
4. Karşılaştırma (ÖTVK md. 11/5): max(50, 180) = **180 TL**
**SONUÇ:** 180 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** 4760 s. ÖTVK md. 11/5 (`SAİR MEVZUAT KİTABI.md:8986`: III sayılı liste A cetveli mallarında asgari maktu vergi tutarından az olmamak üzere yalnız nispi vergi uygulanır; 22.08 yüksek alkollü içkilerde AMV saf alkol litresi üzerinden hesaplanır).
**DOĞRULAMA:** A (50) nispi, C (230) nispi + AMV toplamı, D (240) 0,75 L atlanmış (0,40×600), E (450) alkol oranı atlanmış (0,75×600) çeldiricileridir. `Hesaplamaçıkmış.md` (soru 83) ile birebir aynı.

---

### GM-2022-098 — Gümrük kıymeti: satış koşulu patent royaltisi vs montaj ve TR üretim royaltisi
**Soru özeti:** ABD'den 10 adet demonte makine toplam CIF 750 USD bedelle alınmıştır. Satıcı, 3. ülkedeki patent sahibine adet başına 10 USD royalti ödenmesini talep etmiştir. İthalattan sonra montajın nasıl yapılacağını gösterecek teknisyene toplam 500 USD, ayrıca makinelerin Türkiye'de üretilmesi için gerekli plan/tasarımlar karşılığı patent sahibine 1.000 USD royalti ödenecektir. Gümrük kıymeti (USD) sorulmaktadır.
**Şıklar:** A) 750 B) 850 C) 1.350 D) 1.750 E) 2.350 | **Resmî cevap:** B
**VERİLER:**
- CIF: 750 USD
- Satıcının talebiyle 3. kişiye ödenen patent royaltisi: 10 adet × 10 USD = 100 USD (DAHİL)
- İthalattan sonra montaj teknisyeni: 500 USD (HARİÇ)
- Türkiye'de üretim (çoğaltma) için plan/tasarım royaltisi: 1.000 USD (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Patent royaltisi = 10 × 10 = **100 USD**
2. Gümrük kıymeti = 750 + 100 = **850 USD**
**SONUÇ:** 850 USD → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-c ve GY md. 56/4 (satıcı üçüncü kişiye royalti ödenmesini talep ettiğinden satış koşulu gerçekleşmiştir, kıymete eklenir); GK md. 28/1-b (ithalat sonrası montaj/teknik yardım hariç); GK md. 27/5-a ve 28/1-d (Türkiye'de çoğaltma/üretim hakkı hariç).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (soru 80) ile birebir aynı.

---

### GM-2022-099 — Saat ithalatında min/max maktu sınırlı Gümrük Vergisi ve İGV toplamı
**Soru özeti:** 91.02 tarife pozisyonunda 5.000 adet saat, tanesi 2 Euro'dan toplam 10.000 Euro kıymetle ithal edilmektedir. GV oranı `"4,5 MIN 0,3 EUR Adet MAX 0,8 EUR Adet"`, İGV oranı %10'dur. Ödenecek toplam GV + İGV tutarı (Euro) sorulmaktadır.
**Şıklar:** A) 1.000 B) 1.450 C) 2.500 D) 5.000 E) 6.500 | **Resmî cevap:** C
**VERİLER:**
- Miktar: 5.000 adet | Kıymet: 5.000 × 2 = 10.000 EUR
- GV: %4,5 (MIN 0,3 EUR/adet, MAX 0,8 EUR/adet) | İGV: %10
**ADIM ADIM ÇÖZÜM:**
1. Nispi GV = 10.000 × %4,5 = **450 EUR** (adet başına 0,09 EUR)
2. Asgari (MIN) maktu GV = 5.000 × 0,30 = **1.500 EUR**
3. Azami (MAX) maktu GV = 5.000 × 0,80 = **4.000 EUR**
4. Nispi (450) < MIN (1.500) olduğundan uygulanacak GV = **1.500 EUR**
5. İlave Gümrük Vergisi = 10.000 × %10 = **1.000 EUR**
6. Toplam (GV + İGV) = 1.500 + 1.000 = **2.500 EUR**
**SONUÇ:** 2.500 EUR → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** İthalat Rejimi Kararı eki II sayılı liste (91. fasıl min/max maktu sınır kuralı); İlave Gümrük Vergisi Kararı (İGV gümrük kıymeti üzerinden ayrıca hesaplanır).
**DOĞRULAMA:** Birim bazlı ters kontrol: 2 × %4,5 = 0,09 EUR < 0,30 EUR → adet başı GV 0,30 EUR; İGV 0,20 EUR; toplam adet başı 0,50 EUR × 5.000 = 2.500 EUR. `Hesaplamaçıkmış.md` (soru 84) ile birebir aynı.

---

### GM-2022-100 — Gümrük kıymeti: satış koşulu marka ve dağıtım/tekrar satış lisansı vs çoğaltma hakkı
**Soru özeti:** ABD'den ticari marka taşıyan 1.000 adet spor çanta tanesi CIF 5 USD'den ithal edilip aynı hâlde satılmaktadır. Satış sözleşmesindeki satış koşullarına göre adet başına 2 USD ticari marka kullanımı lisansı ve adet başına 1 USD dağıtım/tekrar satış hakkı lisansı ödenecektir. Ayrıca çoğaltma hakkı için toplam 5.000 USD ödenecektir. Gümrük kıymeti (USD) sorulmaktadır.
**Şıklar:** A) 5.000 B) 6.000 C) 7.000 D) 8.000 E) 13.000 | **Resmî cevap:** D
**VERİLER:**
- CIF: 1.000 × 5 = 5.000 USD
- Satış koşulu marka lisansı: 1.000 × 2 = 2.000 USD (DAHİL)
- Satış koşulu dağıtım ve tekrar satış lisansı: 1.000 × 1 = 1.000 USD (DAHİL)
- Çoğaltma hakkı ödemesi: 5.000 USD (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = 5.000 + 2.000 + 1.000 = **8.000 USD**
**SONUÇ:** 8.000 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-c ve GY md. 56/3-a (aynı durumda satılan marka taşıyan eşyada marka lisansı dahil); GK md. 27/5-b (dağıtım/tekrar satış hakkı ödemeleri yalnızca **satış koşulu olmaması** kaydıyla hariçtir; soruda açıkça satış sözleşmesindeki satış koşulu olduğundan dahil edilir); GK md. 27/5-a ve 28/1-d (çoğaltma hakkı her hâlde hariç).
**DOĞRULAMA:** C (7.000) dağıtım lisansı hariç tutulursa, E (13.000) çoğaltma hakkı eklenirse çıkar. `Hesaplamaçıkmış.md` (soru 77) ile birebir aynı.

---

## GM 2023 (5 Kasım 2023)

### GM-2023-068 — Uzlaşılan idari para cezasında peşin ödeme indirimi
**Soru özeti:** Yükümlü, kendisine tatbik edilen idari para cezaları için Gümrük Uzlaşma Yönetmeliği çerçevesinde uzlaşma talebinde bulunmuş ve 60.000 TL idari para cezası ödenmesi konusunda uzlaşmaya varılmıştır. Yükümlü ayrıca uzlaşılan tutar üzerinden Kabahatler Kanunu uyarınca peşin ödeme indirimi talep ettiğinde ödenecek tutar kaç TL'dir?
**Şıklar:** A) 6.000 TL B) 18.000 TL C) 40.000 TL D) 45.000 TL E) 60.000 TL | **Resmî cevap:** E
**VERİLER:**
- Uzlaşılan idari para cezası: 60.000 TL
- Talep edilen indirim: 5326 sayılı Kabahatler Kanunu md. 17/6 (%25 peşin ödeme indirimi)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük Kanunu md. 244/6 ve Gümrük Uzlaşma Yönetmeliği md. 23/1 uyarınca üzerinde uzlaşılan cezalar hakkında 5326 sayılı Kabahatler Kanunu'nun 17'nci maddesi uyarınca ayrıca peşin ödeme indiriminden yararlanılamaz.
2. Uygulanacak indirim = 0 TL.
3. Ödenecek tutar = `60.000 - 0` = **60.000 TL**.
**SONUÇ:** 60.000 TL → şık E | Resmî: E | **Durum: TAMAM**
**DAYANAK:** GK md. 244/6 (`GUMRUK_MEVZUATI_TUMU.md:39899`: *"Bu madde uyarınca üzerinde uzlaşılan cezalar hakkında 30/3/2005 tarihli ve 5326 sayılı Kabahatler Kanununun 17 nci maddesi uyarınca ayrıca peşin ödeme indiriminden yararlanılamaz."*); Gümrük Uzlaşma Yönetmeliği md. 23/1 (`GUMRUK_MEVZUATI_TUMU.md:40255`).
**DOĞRULAMA:** Çeldirici D şıkkı (`60.000 × 0,75 = 45.000 TL`) %25 peşin ödeme indirimi yanlışlıkla uygulandığında elde edilir. `Hesaplamaçıkmış.md` (Soru 101) çözümü ile uyumludur.

---

### GM-2023-069 — Başka idare tespitinden sonra GK 234/3 talebi ve kıymet farkı cezası
**Soru özeti:** (X) Gümrük Müdürlüğünce yapılan incelemede, (A) firmasının Japonya'dan satın aldığı eşyanın yarısını oluşturan ithalatta düşük kıymet beyanı nedeniyle 25.000 TL eksik gümrük vergisi ödendiği tespit edilip işlem başlatılmıştır. Bunun üzerine (A) firması, aynı ticari işlemin diğer yarısını ithal ettiği (Y) Gümrük Müdürlüğüne başvurarak aynı tutardaki (25.000 TL) noksan verginin tahsilini ve cezanın GK md. 234/3 uyarınca uygulanmasını talep etmiştir. Uygulanacak ceza tutarı kaç TL'dir?
**Şıklar:** A) 7.500 TL B) 11.250 TL C) 12.500 TL D) 25.000 TL E) 75.000 TL | **Resmî cevap:** E
**VERİLER:**
- Noksan gümrük vergisi tutarı: 25.000 TL
- Aynı ticari işlem ve aynı konudaki aykırılık (X) Gümrük Müdürlüğünce önceden tespit edilmiştir.
- Talep edilen hüküm: GK md. 234/3 (kendiliğinden bildirimde %10 ceza indirimi)
**ADIM ADIM ÇÖZÜM:**
1. GGM'nin 22.09.2014 tarihli ve 2888552 sayılı yazısı uyarınca, son 6 ay içinde başka bir gümrük idaresince aynı konudaki aykırılığa ilişkin tespit yapılmışsa yükümlünün diğer idareye yaptığı başvuru "gümrük idaresince tespit edilmesinden önce kendiliğinden bildirim" sayılmaz ve GK md. 234/3 (%10) indirimi uygulanmaz.
2. Kıymet noksanlığında GK md. 234/1-b uyarınca vergi farkının üç katı idari para cezası uygulanır.
3. Ceza tutarı = `25.000 × 3` = **75.000 TL**.
**SONUÇ:** 75.000 TL → şık E | Resmî: E | **Durum: TAMAM**
**DAYANAK:** GK md. 234/1-b ve 234/3 (`GUMRUK_MEVZUATI_TUMU.md:39409-39415`); 22.09.2014/2888552 sayılı GGM Dağıtımlı Yazısı (`TARIFE_ANA_DERLEME.md:9730`).
**DOĞRULAMA:** GK 234/3 uygulansaydı `75.000 × %10 = 7.500 TL` (A şıkkı) olurdu; yarısı alınsaydı `12.500 TL` (C şıkkı) olurdu. `Hesaplamaçıkmış.md` (Soru 100) ile birebir uyumludur.

---

### GM-2023-072 — EXW tıbbi cihaz ithalatında gümrük kıymeti (kur baskı hatası notlu)
**Soru özeti:** Yükümlü (A), ABD'deki satıcı (X)'ten EXW 500.000 USD'ye 5 adet tıbbi cihaz satın almıştır. Fabrikadan New York limanı antreposuna taşıma 2.000 USD, teslimden önce sözleşmeden bağımsız olarak (Y) firmasına ödenen test ücreti 1.000 USD, ABD–Mersin navlun ve sigortası 5.000 USD, Mersin limanı antrepo kalış ücreti 2.000 USD (500 USD'si beyanname tescilinden sonraki süreye ilişkin) ve Mersin–Ankara nakliyesi 5.000 TL'dir. Bu işleme ilişkin gümrük kıymeti kaç TL'dir?
**Şıklar:** A) 5.070.000 TL B) 5.080.000 TL C) 5.085.000 TL D) 5.100.000 TL E) 5.105.000 TL | **Resmî cevap:** A
**VERİLER:**
- EXW eşya bedeli: 500.000 USD (DAHİL)
- ABD fabrika – New York limanı taşıma: 2.000 USD (DAHİL)
- Sözleşmeden bağımsız (Y) firmasına test ücreti: 1.000 USD (HARİÇ)
- ABD – Mersin navlun ve sigorta: 5.000 USD (DAHİL)
- Mersin antrepo kalış ücreti: 2.000 USD (1.500 USD tescil öncesi + 500 USD tescil sonrası; ikisi de giriş limanı sonrası olduğundan gümrük kıymetine HARİÇ)
- Mersin – Ankara nakliye: 5.000 TL (HARİÇ)
- Döviz kuru: Kitapçıkta baskı hatasıyla `1 ABD Doları = 1 TL` yazılmış; şıkların tamamı `1 ABD Doları = 10 TL` ile hesaplanmıştır.
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymetine dahil unsurlar (USD) = `500.000 (EXW) + 2.000 (ihraç limanına taşıma) + 5.000 (navlun ve sigorta)` = **507.000 USD**.
2. Sözleşmeden bağımsız test ücreti (satış koşulu değil), giriş limanına varış sonrası antrepo ücreti ve Türkiye içi nakliye gideri GK md. 27–28 gereği gümrük kıymetine dahil edilmez.
3. Gümrük kıymeti (TL, 1 USD = 10 TL) = `507.000 × 10` = **5.070.000 TL**.
**SONUÇ:** 5.070.000 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 24, md. 27/1-e (giriş liman veya yerine kadar nakliye ve sigorta), md. 28/1-a (Türkiye'ye giriş sonrası nakliye hariç).
**DOĞRULAMA:** Çeldirici şıklar da 1 USD = 10 TL kurunu doğrulamaktadır: test eklenirse 5.080.000 (B), tescil öncesi ardiye eklenirse 5.085.000 (C), test + tüm ardiye eklenirse 5.100.000 (D), yurt içi nakliye de eklenirse 5.105.000 (E). `Hesaplamaçıkmış.md` (Soru 87) 1 USD = 10 TL ile aynı sonucu bulur.
**TARTIŞMA/ÇELİŞKİ:** Orijinal kitapçık metninde (`veri\metin\GM_2023.txt:1170`) `(1 ABD Doları = 1 TL alınacaktır)` yazmakta olup, bu kurla sonuç `507.000 TL` çıkar ve hiçbir şıkta yer almaz. Şıkların tamamı (A–E) ve E şıkkındaki `+ 5.000 TL` yurt içi nakliye farkı (`5.100.000 + 5.000 = 5.105.000 TL`), amaçlanan kurun kesin olarak `1 ABD Doları = 10 TL` olduğunu ve kitapçıkta dizgi/baskı hatası bulunduğunu kanıtlamaktadır.

---

### GM-2023-073 — S72 devamı ithalatta KDV matrahı (kur baskı hatası notlu)
**Soru özeti:** Bir önceki sorudaki (S72) veriler çerçevesinde, diğer vergiler ihmal edilerek ithalatta KDV matrahı kaç TL'dir?
**Şıklar:** A) 5.070.000 B) 5.080.000 C) 5.085.000 D) 5.095.000 E) 5.150.000 | **Resmî cevap:** D
**VERİLER:**
- Gümrük kıymeti (S72): 507.000 USD × 10 TL = 5.070.000 TL
- Teslim alınmadan önce (Y) firmasına ödenen bağımsız test ücreti: 1.000 USD × 10 TL = 10.000 TL (KDVK 21/c gereği tescil öncesi vergilendirilmeyen gider → DAHİL)
- Beyanname tescil öncesi antrepo kalış (ardiye) ücreti: `(2.000 - 500) = 1.500 USD × 10 TL = 15.000 TL` (KDVK 21/c → DAHİL)
- Beyanname tescil sonrası ardiye: 500 USD (HARİÇ)
- Mersin – Ankara yurt içi nakliye: 5.000 TL (tescil sonrası → HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `5.070.000 TL`.
2. Tescil öncesi antrepo kalış ücreti = `(2.000 - 500) × 10` = `15.000 TL`.
3. Yurt dışında teslimden (ve dolayısıyla beyanname tescilinden) önce ödenen bağımsız test ücreti = `1.000 × 10` = `10.000 TL`.
4. KDV matrahı = `5.070.000 + 10.000 + 15.000` = **5.095.000 TL**.
**SONUÇ:** 5.095.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 3065 sayılı KDVK md. 21/a ve md. 21/c (`SAİR MEVZUAT KİTABI.md:8107`: *"c) Gümrük beyannamesinin tescil tarihine kadar yapılan diğer giderler ve ödemelerden vergilendirilmeyenler"*).
**DOĞRULAMA:** Yalnız test eklenseydi 5.080.000 (B), yalnız tescil öncesi ardiye eklenseydi 5.085.000 (C) olurdu. `Hesaplamaçıkmış.md` (Soru 88) ile uyumludur.
**TARTIŞMA/ÇELİŞKİ:** S72'deki `1 USD = 1 TL` baskı hatası burada da geçerlidir (`509.500 TL` şıklarda yoktur; tüm şıklar `1 USD = 10 TL` ile oluşturulmuştur). Ayrıca, burada yurt dışında yapılan bağımsız test ücreti (1.000 USD) KDVK 21/c kapsamında KDV matrahına dahil edilirken, aynı sınavdaki GM-2023-082'de Hindistan'da yapılan bağımsız kontrol/analiz ücreti (1.000 USD) dahil edilmemiştir (bkz. GM-2023-082 tartışma notu).

---

### GM-2023-074 — Kendi kendini taşıyan kuru yük gemisinin gümrük kıymeti
**Soru özeti:** Hiçbatmaz Vapurculuk, Güney Kore'den 5.000.000 USD bedelle satın aldığı kuru yük gemisini kendi kendini taşımak suretiyle Türkiye'ye getirmektedir. Yolculuk öncesi uzun yola hazırlık bakım ve servisi 10.000 USD, akaryakıt 100.000 USD, liman hizmeti 1.000 USD ve personel gideri 30.000 USD'dir. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 5.000.000 B) 5.100.000 C) 5.130.000 D) 5.131.000 E) 5.141.000 | **Resmî cevap:** D
**VERİLER:**
- Gemi satış bedeli: 5.000.000 USD (DAHİL)
- Yolculuk öncesi bakım ve servis: 10.000 USD (HARİÇ)
- Türkiye'ye kadar akaryakıt masrafı: 100.000 USD (DAHİL)
- O sefere mahsus liman hizmeti: 1.000 USD (DAHİL)
- O sefere mahsus personel gideri: 30.000 USD (DAHİL)
**ADIM ADIM ÇÖZÜM:**
1. 2008/24 sayılı Genelge uyarınca kendi kendini taşımak suretiyle gelen deniz ve hava taşıtlarında Türkiye'deki giriş liman veya yerine kadar sarf edilen akaryakıt bedeli ile o sefere mahsus yer/liman hizmetleri ve personel giderleri nakliye gideri olarak gümrük kıymetine eklenir; yolculuk öncesi bakım ve servis hizmeti dahil edilmez.
2. Nakliye sayılan giderler = `100.000 + 1.000 + 30.000` = `131.000 USD`.
3. Gümrük kıymeti = `5.000.000 + 131.000` = **5.131.000 USD**.
**SONUÇ:** 5.131.000 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-e; 2008/24 sayılı Gümrükler Genel Müdürlüğü Genelgesi (`Hesaplamaçıkmış.md:2805-2820`; `TARIFE_ANA_DERLEME.md:9710`).
**DOĞRULAMA:** Bakım-servis eklenseydi 5.141.000 (E), liman hizmeti unutulsaydı 5.130.000 (C) olurdu. `Hesaplamaçıkmış.md` (Soru 89) ile uyumludur.

---

### GM-2023-075 — Serbest bölgeden ithalatta ayrı gösterilen depolama masrafı (GK 161)
**Soru özeti:** (A) firması Tayvan'dan EXW 10.000 USD'ye alıp 3.000 USD navlun-sigorta ve Tayvan'daki komisyoncuya 500 USD ödeyerek Mersin Serbest Bölgesine getirdiği elektronik aksamı bir ay muhafaza ettikten sonra ithalatçı (B) firmasına 15.500 USD'ye satmıştır. Satış faturasında bu fiyatın içinde 1.000 USD serbest bölgede depolama masrafı bulunduğu ayrı gösterilmiştir. (B)'nin ithalatında gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 13.500 B) 14.500 C) 15.000 D) 15.500 E) 16.000 | **Resmî cevap:** B
**VERİLER:**
- (B) firmasına Türkiye'ye ihraç amaçlı satış faturası: 15.500 USD
- Faturada ayrı gösterilen serbest bölgede depolama masrafı: 1.000 USD (GK 161/1 gereği DÜŞÜLÜR)
- (A)'nın Tayvan'daki alış maliyetleri (10.000 EXW, 3.000 navlun-sigorta, 500 satın alma komisyonu): önceki aşama maliyetidir, (B)'nin satış bedeline ayrıca eklenmez.
**ADIM ADIM ÇÖZÜM:**
1. Türkiye'ye ithalata esas satış, (A)'nın (B)'ye yaptığı 15.500 USD'lik serbest bölge satışıdır.
2. GK md. 161/1 uyarınca serbest bölgede kalış süresine ait depolanma ve muhafaza edilme masrafları fiyattan ayrı olarak gösterildiği için gümrük kıymetine dahil edilmez (fiyattan düşülür).
3. Gümrük kıymeti = `15.500 - 1.000` = **14.500 USD**.
**SONUÇ:** 14.500 USD → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 161/1 (`GUMRUK_MEVZUATI_TUMU.md:31833`: *"...bu eşyanın gümrük kıymetinin serbest bölgede kalış süreleri içinde depolanma ve muhafaza edilme masraflarını da içeren fiilen ödenmiş veya ödenecek fiyata dayandığı hallerde ve söz konusu masraflar bu fiyattan ayrı olarak gösterildiği takdirde, gümrük kıymetine dahil edilmez."*).
**DOĞRULAMA:** Depolama düşülmeseydi 15.500 (D), (A)'nın Tayvan maliyeti toplansaydı 13.500 (A) çıkardı. `Hesaplamaçıkmış.md` (Soru 90) ile uyumludur.

---

### GM-2023-076 — Gözetim kıymetli ithalatta vergiler dahil toplam ödeme
**Soru özeti:** Yükümlü (A), ABD'den CIF 95 USD birim fiyatlı 10 adet eşya satın alıp bu bedeli ödemiştir. Eşya CIF 100 USD/adet altı için gözetime tabi olduğundan gümrük kıymeti 1.000 USD olarak beyan edilmiş ve işlemler buna göre yapılmıştır. Eşya %10 GV ve %20 KDV'ye tabi olup `1 ABD Doları = 1 TL`'dir. Firmanın yaptığı vergiler dâhil ödemeler toplamı kaç TL'dir?
**Şıklar:** A) 1.250 TL B) 1.254 TL C) 1.270 TL D) 1.300 TL E) 1.320 TL | **Resmî cevap:** C
**VERİLER:**
- Satıcıya fiilen ödenen bedel: `10 × 95 × 1` = 950 TL
- Beyan edilen gözetim kıymeti: `10 × 100 × 1` = 1.000 TL
- GV oranı: %10 | KDV oranı: %20 | Kur: 1 USD = 1 TL
**ADIM ADIM ÇÖZÜM:**
1. Gümrük vergisi (beyan edilen gözetim kıymeti üzerinden) = `1.000 × %10` = `100 TL`.
2. KDV matrahı = `1.000 + 100` = `1.100 TL`.
3. KDV = `1.100 × %20` = `220 TL`.
4. Firmanın yaptığı toplam ödeme (satıcıya ödenen gerçek bedel + ödenen vergiler) = `950 + 100 + 220` = **1.270 TL**.
**SONUÇ:** 1.270 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** İthalatta Gözetim Uygulaması; GK md. 24; KDVK md. 21/a–b (vergi matrahı beyan edilen gözetim kıymetidir, ancak satıcıya yurt dışına yapılan fiili transfer 950 TL'dir).
**DOĞRULAMA:** Vergiler 950 TL üzerinden hesaplansaydı `950 + 95 + 209 = 1.254 TL` (B), mal bedeli de 1.000 TL alınsaydı `1.320 TL` (E) olurdu. `Hesaplamaçıkmış.md` (Soru 91) ile uyumludur.

---

### GM-2023-077 — Tekstil makineleri ithalatında yardımlar, yazılım ve montaj (GK 27–28)
**Soru özeti:** (A) firması Çin'deki (Z)'den 100 adet tekstil makinesini CIF 5.000.000 USD'ye ithal etmektedir. (Z)'nin 30.000 USD'lik üretim girdisinin yarısını (15.000 USD) (A) firması (Z)'ye ödemiştir. Ayrıca (A), Tayvan'dan 10.000 USD'ye kontrol paneli ve Türkiye'deki (B)'den 10.000 USD'ye yazılım alıp (Z)'ye bedelsiz göndermiştir. Hindistan'daki (X)'ten (Z)'ye gönderilen 7.000 USD donanımı (A), 8.000 USD yazılımı ise (Z) ödemiştir. Türkiye'de satış için ABD firmasına 10.000 USD reklam, ithal sonrası (Z)'ye 5.000 USD montaj ve Türkiye'deki (C)'ye 1.000 USD test ödenmiştir. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 5.032.000 B) 5.033.000 C) 5.037.000 D) 5.042.000 E) 5.047.000 | **Resmî cevap:** A
**VERİLER:**
- V) CIF İstanbul fatura bedeli: 5.000.000 USD (DAHİL)
- I) Üretim girdisi için (A)'nın (Z)'ye ödediği yarı pay: 15.000 USD (DAHİL — GK 24/3-a, 27/1-b-i)
- II) Tayvan'dan bedelsiz gönderilen kontrol paneli: 10.000 USD (DAHİL — GK 27/1-b-i)
- III) Türkiye'deki (B) firmasından tedarik edilen yazılım: 10.000 USD (HARİÇ — GK 27/1-b-iv yalnız Türkiye dışında gerçekleştirilen geliştirme/tasarım çalışmalarını kapsar)
- IV) Hindistan'dan teknik donanım ((A) ödedi): 7.000 USD (DAHİL — GK 27/1-b-i); yazılım ((Z) ödedi): 8.000 USD (HARİÇ — satıcı/üretici tarafından karşılandığı için CIF satış fiyatının içindedir)
- VI) Türkiye'de reklam/tanıtım (ABD firması): 10.000 USD (HARİÇ — GY 44/2 pazarlama gideri)
- VII) İthalat sonrası montaj: 5.000 USD (HARİÇ — GK 28/1-b)
- VIII) İthalat sonrası bağımsız test: 1.000 USD (HARİÇ — ithalat sonrası ve satış koşulu değil)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `5.000.000 + 15.000 + 10.000 + 7.000` = **5.032.000 USD**.
**SONUÇ:** 5.032.000 USD → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 24/3-a, md. 27/1-b-i ve 27/1-b-iv (Türkiye dışında gerçekleştirilen mühendislik/geliştirme), md. 28/1-b (ithalat sonrası montaj); GY md. 44/2 (pazarlama faaliyetleri).
**DOĞRULAMA:** Her bir hariç unsur tek tek eklendiğinde sırasıyla B (5.033.000: +test), C (5.037.000: +montaj), D (5.042.000: +TR yazılım veya reklam), E (5.047.000: +girdinin kalan yarısı) şıkları ortaya çıkar. `Hesaplamaçıkmış.md` (Soru 92) ile birebir uyumludur.

---

### GM-2023-078 — Distribütör tarafından satmak üzere 87.03 araç ithalinde vergiler toplamı
**Soru özeti:** Motorlu araç ticareti ile uğraşan ve (Y) markasının Türkiye distribütörü olan (X) firması, yurt içinde satmak üzere 1 adet 87.03 tarife pozisyonlu aracı ithal edecektir. Aracın gümrük kıymeti 50.000 USD (`1 USD = 1 TL`), GV %10, İGV %10, ÖTV %15 ve KDV %20'dir. İthalde ödenecek gümrük vergileri toplamı kaç TL'dir?
**Şıklar:** A) 16.000 B) 19.000 C) 22.000 D) 27.500 E) 32.800 | **Resmî cevap:** C
**VERİLER:**
- Gümrük kıymeti: 50.000 TL (50.000 USD × 1 TL)
- GV: %10 | İGV: %10 | ÖTV: %15 (ancak ithalatta uygulanmaz!) | KDV: %20
- İthalatçı niteliği: Motorlu araç ticareti yapan distribütör, ithalat amacı: yurt içinde satmak.
**ADIM ADIM ÇÖZÜM:**
1. 4760 sayılı ÖTV Kanunu md. 1/1-b ve md. 2/1-b ile ÖTV (II) Sayılı Liste Uygulama Genel Tebliği uyarınca, motorlu araç ticareti yapanların kayıt ve tescile tabi 87.03 taşıtları satmak amacıyla ithal etmeleri "ilk iktisap" sayılmaz; dolayısıyla ithalat aşamasında ÖTV doğmaz (`ÖTV = 0 TL`).
2. Gümrük Vergisi = `50.000 × %10` = `5.000 TL`.
3. İlave Gümrük Vergisi = `50.000 × %10` = `5.000 TL`.
4. KDV matrahı = `50.000 + 5.000 + 5.000` = `60.000 TL`.
5. KDV = `60.000 × %20` = `12.000 TL`.
6. İthalde ödenecek toplam vergi = `5.000 + 5.000 + 12.000` = **22.000 TL**.
**SONUÇ:** 22.000 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** 4760 sayılı ÖTVK md. 1/1-b, 2/1-b; ÖTV (II) Sayılı Liste Uygulama Genel Tebliği (`GENELGE_TEBLIG_KARAR_DERLEMESI.md:9493`: *"motorlu araç ticareti yapanlar kapsamındaki ana bayi, bölge bayii, bayi, yetkili satıcı ve acentelerin; bu durumlarını tevsik etmeleri şartıyla, Türkiye'de imal edilen veya satılmak üzere ithal edilen kayıt ve tescile tabi taşıtları satmak amacıyla iktisap etmeleri ilk iktisap sayılmaz."*), KDVK md. 21.
**DOĞRULAMA:** ÖTV ithalatta hesaplansaydı `ÖTV = 60.000 × 0,15 = 9.000 TL`, `KDV = 69.000 × 0,20 = 13.800 TL`, toplam `32.800 TL` (E şıkkı) olurdu. `Hesaplamaçıkmış.md` (Soru 93) ile birebir uyumludur.

---

### GM-2023-079 — Yazılı finansman faizi ve geçmiş yıl özel indiriminin gümrük kıymetine etkisi
**Soru özeti:** İthal eşyasının toplam satış bedeli 100.000 USD'dir. 3 ay gecikmeli ödeme nedeniyle İngiltere'deki cari faiz oranı olan yıllık %6 üzerinden yazılı finansman anlaşması yapılmış ve 1.500 USD faiz faturada ayrı gösterilmiştir (toplam fatura 101.500 USD). Ayrıca satıcı, önceki yılki satışlar nedeniyle hak kazanılan 10.000 USD'yi özel indirim olarak bu satıştan düşeceğini bildirmiştir. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 90.000 B) 91.500 C) 100.000 D) 101.500 E) 110.000 | **Resmî cevap:** C
**VERİLER:**
- İthal eşyası satış bedeli: 100.000 USD
- 3 aylık %6 cari faiz (yazılı anlaşmalı, faturada ayrı gösterilmiş): `100.000 × %6 × (3/12) = 1.500 USD` (HARİÇ)
- Önceki yılki satışlara dayalı özel indirim: 10.000 USD (kıymetten DÜŞÜLEMEZ)
**ADIM ADIM ÇÖZÜM:**
1. GK md. 28/1-c uyarınca yazılı finansman anlaşmasına dayanan, faturada ayrı gösterilen ve finansmanın sağlandığı ülkedeki cari faiz oranını aşmayan 1.500 USD faiz tutarı gümrük kıymetine dahil edilmez.
2. Önceki yılki satışlara ilişkin 10.000 USD'lik özel indirim, kıymeti belirlenecek bu ithal eşyasına özgü bir ticari iskonto olmayıp geçmiş dönem alacağının mahsubu niteliğindedir; bu nedenle fiilen ödenen/ödenecek fiyattan indirilemez.
3. Gümrük kıymeti = **100.000 USD**.
**SONUÇ:** 100.000 USD → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 24/3-a, md. 28/1-c (`GUMRUK_MEVZUATI_TUMU.md:15937`: *"finansman anlaşmasının yazılı olarak yapılmış olması ve gerektiğinde alıcının; ... söz konusu faiz oranının, finansmanın sağlandığı ülkede o tarihte bu tür bir işlem için geçerli olan faiz oranı seviyesini aşmadığını kanıtlaması şarttır"*).
**DOĞRULAMA:** İndirim düşülseydi 90.000 (A), faiz eklenseydi 101.500 (D), ikisi birden yapılsaydı 91.500 (B) olurdu. `Hesaplamaçıkmış.md` (Soru 94) ile uyumludur.

---

### GM-2023-080 — Yeniden satıştan elde edilen net kârın satıcıya aktarılan payı (GK 27/1-d)
**Soru özeti:** (A) firması Kanada'dan tarım ürünü ithal edip Ankara'da paketleyerek iç piyasada 15.000 TL'ye satmaktadır. Satış sözleşmesine göre, tekrar satış fiyatından tüm giderler düşüldükten sonra kalan net kârın %25'i satıcı (X)'e gönderilecektir. FOB 10.000 USD, yurt dışı navlun-sigorta 1.000 USD (`1 USD = 1 TL`), yurt içi taşıma 200 TL, elleçleme 500 TL, ambalajlama 500 TL'dir (vergiler ihmal). Nihai toplam gümrük kıymeti kaç TL'dir?
**Şıklar:** A) 10.700 B) 11.000 C) 11.700 D) 12.900 E) 15.250 | **Resmî cevap:** C
**VERİLER:**
- FOB: 10.000 TL | Yurt dışı navlun ve sigorta: 1.000 TL → CIF: 11.000 TL
- Yurt içi giderler: 200 (taşıma) + 500 (elleçleme) + 500 (ambalajlama) = 1.200 TL
- Tekrar satış fiyatı: 15.000 TL | Satıcıya net kâr payı oranı: %25
**ADIM ADIM ÇÖZÜM:**
1. İşlemle ilgili toplam giderler = `10.000 + 1.000 + 200 + 500 + 500` = `12.200 TL`.
2. Net kâr = `15.000 - 12.200` = `2.800 TL`.
3. Satıcıya intikal eden hasıla payı (GK md. 27/1-d) = `2.800 × %25` = `700 TL`.
4. Nihai gümrük kıymeti = `11.000 (CIF) + 700 (hasıla)` = **11.700 TL**.
**SONUÇ:** 11.700 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-d (ithal eşyasının tekrar satışı, elden çıkarılması veya kullanımı sonucu doğan hasılanın doğrudan veya dolaylı olarak satıcıya intikal eden kısmı gümrük kıymetine eklenir) ve md. 27/1-e.
**DOĞRULAMA:** Hasıla eklenmeseydi 11.000 (B), navlun unutulup FOB+hasıla alınsaydı 10.700 (A) çıkardı. `Hesaplamaçıkmış.md` (Soru 95) ile uyumludur.

---

### GM-2023-081 — EXW spor kıyafeti ithalatında ihracat kotası, ambalaj ve lisans (gümrük kıymeti)
**Soru özeti:** (A) firması Hindistan'daki (X)'ten EXW 50.000 adet × 10 USD spor kıyafeti satın almıştır. Fabrikadan ihraç limanına nakliye 500 USD, Hindistan–İstanbul deniz taşımacılığı (sigorta dahil) 5.000 USD, İstanbul–Ankara taşıma 2.500 TL, sevkiyat öncesi Hindistan'da özel şirkete kontrol/analiz 1.000 USD, sözleşme gereği ithalatçıca ödenen ihracat kotası adet başı 1 USD, ayrı faturalanan özel ambalaj adet başı 1 USD, satış sözleşmesi gereği ABD'li (Y)'ye marka lisansı adet başı 0,50 USD, GY Ek-24 laboratuvar tahlili 2.000 TL, tescil öncesi tahliye 1.000 TL ve tescil öncesi memur yolluğu 3.000 TL'dir (`1 USD = 1 TL`). Gümrük kıymeti kaç TL'dir?
**Şıklar:** A) 580.500 TL B) 605.500 TL C) 630.500 TL D) 631.000 TL E) 631.500 TL | **Resmî cevap:** C
**VERİLER:**
- I) EXW bedel: `50.000 × 10` = 500.000 TL (DAHİL)
- II) Fabrika–ihraç limanı nakliye: 500 TL (DAHİL); deniz navlunu+sigorta: 5.000 TL (DAHİL); İstanbul–Ankara nakliye: 2.500 TL (HARİÇ)
- III) Hindistan'da alıcı adına sevkiyat öncesi özel şirket kontrol/analizi: 1.000 TL (HARİÇ — satış koşulu değil)
- IV) İhracat kotası ücreti (satış sözleşmesi koşulu): `50.000 × 1` = 50.000 TL (DAHİL)
- V) Özel ambalaj (ayrıca fatura edilse de): `50.000 × 1` = 50.000 TL (DAHİL — GK 27/1-a-3)
- VI) Marka lisans ücreti (satış sözleşmesi gereği): `50.000 × 0,50` = 25.000 TL (DAHİL — GK 27/1-c)
- VII–IX) Tahlil (2.000 TL), tahliye (1.000 TL), memur yolluğu (3.000 TL): Türkiye'de gümrükleme/varış sonrası giderler (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. EXW + yurt dışı taşıma + navlun/sigorta = `500.000 + 500 + 5.000` = `505.500 TL`.
2. İhracat kotası + ambalaj + lisans = `50.000 + 50.000 + 25.000` = `125.000 TL`.
3. Gümrük kıymeti = `505.500 + 125.000` = **630.500 TL**.
**SONUÇ:** 630.500 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 24, md. 27/1-a-3 (ambalaj), md. 27/1-c (royalti/lisans), md. 27/1-e (nakliye/sigorta), md. 28/1-a (varış sonrası nakliye hariç).
**DOĞRULAMA:** Kota hariç tutulsa 580.500 (A), lisans hariç tutulsa 605.500 (B), Hindistan kontrol ücreti eklense 631.500 (E) olurdu. `Hesaplamaçıkmış.md` (Soru 96) ile birebir uyumludur.

---

### GM-2023-082 — S81 devamı ithalatta KDV matrahı (Hindistan kontrol ücreti tartışmalı)
**Soru özeti:** Bir önceki soruda (S81) yer alan veriler dikkate alındığında, diğer vergiler ihmal edilerek ithalatta KDV matrahı kaç TL'dir?
**Şıklar:** A) 584.500 TL B) 610.500 TL C) 631.500 TL D) 634.500 TL E) 636.500 TL | **Resmî cevap:** D
**VERİLER:**
- Gümrük kıymeti (S81): 630.500 TL
- VIII) Tescil öncesi tahliye ücreti: 1.000 TL (KDVK 21/c → DAHİL)
- IX) Tescil öncesi memur yolluğu: 3.000 TL (KDVK 21/c → DAHİL)
- II) İstanbul–Ankara kara taşıması: 2.500 TL (tescil sonrası → HARİÇ)
- VII) Gümrük Laboratuvarı tahlil ücreti (GY Ek-24): 2.000 TL (tescil sonrası muayene aşaması → HARİÇ)
- III) Hindistan'da özel şirkete ödenen sevkiyat öncesi kontrol/analiz ücreti: 1.000 TL (resmî cevapta HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `630.500 TL`.
2. Beyannamenin tescil tarihine kadar yapılan ve vergilendirilmeyen giderler (KDVK md. 21/c) = `1.000 (tahliye) + 3.000 (memur yolluğu)` = `4.000 TL`.
3. KDV matrahı = `630.500 + 4.000` = **634.500 TL**.
**SONUÇ:** 634.500 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 3065 sayılı KDVK md. 21/a ve md. 21/c (`SAİR MEVZUAT KİTABI.md:8107`: *"c) Gümrük beyannamesinin tescil tarihine kadar yapılan diğer giderler ve ödemelerden vergilendirilmeyenler"*); ayrıca yurt dışında ifa edilen gözetim/kontrol hizmetinin ithalat işleminden bağımsız hizmet niteliği / KDVK md. 9 sorumluluğu.
**DOĞRULAMA:** Yalnız tahliye eklenseydi 631.500 (C), Ek-24 tahlil ücreti de eklenseydi 636.500 (E) olurdu.
**TARTIŞMA/ÇELİŞKİ:**
- Orijinal sınav metninde (`veri\metin\GM_2023.txt:1478-1482`) D şıkkı `634.500 TL`'dir ve `635.500 TL` şıklarda hiç yer almaz. Dolayısıyla sınav komisyonu Hindistan'daki 1.000 USD kontrol/analiz ücretini KDV matrahına dahil etmemiştir.
- Buna karşın aynı sınavın 73'üncü sorusunda ABD'de sözleşmeden bağımsız (Y) firmasına ödenen 1.000 USD test ücreti KDV matrahına **dahil edilmişti**. İki soru arasında (S73 vs S82) yurt dışındaki bağımsız test/analiz ücretinin KDVK md. 21/c kapsamına girip girmediği konusunda komisyon içi yorum farkı bulunmaktadır.
- Yardımcı kaynak `Hesaplamaçıkmış.md` (Soru 97, satır 2960 ve 1484) bu 1.000 USD'yi "satın alma komisyonu" olarak nitelendirip KDV matrahına katmış ve D şıkkını `635.500 TL` olarak değiştirmiştir; oysa orijinal metinde bu ödeme bir komisyon değil mahallinde analiz/inceleme ücreti ve orijinal D şıkkı `634.500 TL`'dir. (Öte yandan GY Ek-24 laboratuvar tahlil ücretinin tescil sonrası gider sayılarak KDV matrahı dışında bırakılması, hem GM-2023-082 hem de GM-2024-010'da tutarlı biçimde uygulanmıştır.)

---

### GM-2023-083 — Aynı eşya yönteminde miktar düzeltmesiyle gümrük kıymeti
**Soru özeti:** (A) ithalatçısının tanesi 50 USD'den beyan ettiği 300 adet mutfak cihazında satış bedeli yöntemi uygulanamamıştır. Yakın tarihli, aynı ticari düzeyde (B) firmasının 200 adetlik aynı eşya ithalatında birim kıymet 70 USD'dir. Satıcının geçerli fiyat listesinde 1–100 adet 80 USD, 101–200 adet 70 USD, 201 adet ve üstü 65 USD'dir. Toplam gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 13.000 B) 15.000 C) 19.500 D) 21.000 E) 24.000 | **Resmî cevap:** C
**VERİLER:**
- İthal edilen miktar: 300 adet
- Emsal ithalat: 200 adet × 70 USD (aynı ticari düzey, farklı miktar)
- Satıcının geçerli fiyat listesi: 1–100 adet = 80 USD; 101–200 adet = 70 USD; 201+ adet = 65 USD
**ADIM ADIM ÇÖZÜM:**
1. GK md. 25/2-a (aynı eşyanın satış bedeli yöntemi) uyarınca emsal satış farklı bir miktarda gerçekleşmişse, satıcının geçerli fiyat listesi gibi kanıtlanmış verilere dayanılarak miktar farkı için düzeltme yapılır.
2. 300 adet, fiyat listesinde "201 adet ve üstü" dilimine girdiğinden birim kıymet = `65 USD`.
3. Toplam gümrük kıymeti = `300 × 65` = **19.500 USD**.
**SONUÇ:** 19.500 USD → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 25/2-a; GY md. 45 (aynı eşyanın satış bedeli yönteminde ticari düzey ve miktar düzeltmesi).
**DOĞRULAMA:** Düzeltme yapılmasaydı `300 × 70 = 21.000` (D), beyan tutarı `300 × 50 = 15.000` (B) çıkardı. `Hesaplamaçıkmış.md` (Soru 98) ile uyumludur.

---

### GM-2023-084 — GK 167 kesin dönüşte kullanılmış alınan araçta amortisman
**Soru özeti:** Yükümlü (A), GK md. 167 kapsamında kesin dönüş nedeniyle 2023 yılında bir adet kullanılmış araç ithal etmektedir. Araç 2018 model olup 2020 yılında kullanılmış olarak 10.000 USD fatura bedeliyle satın alınmıştır. Bu ithalatta eşyanın gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 4.000 B) 5.000 C) 6.000 D) 7.000 E) 8.000 | **Resmî cevap:** D
**VERİLER:**
- Model yılı: 2018 | Satın alma (fatura) yılı: 2020 (kullanılmış alım, fatura yılı model yılından 1 yıldan fazla sonra)
- İthal yılı: 2023 | Fatura kıymeti: 10.000 USD
**ADIM ADIM ÇÖZÜM:**
1. 15.02.2013 tarihli ve 03051 sayılı Tasarruflu Yazı uyarınca, fatura tarihinin model yılından sonraki (1 yıldan fazla fark bulunan) bir yıla ait olması halinde, fatura yılı (2020) için amortisman uygulanmaz; fatura yılını takip eden her yıl için %10 amortisman düşülür.
2. Amortisman uygulanacak yıllar: 2021 (%10), 2022 (%10), 2023 (%10) → toplam 3 yıl = `%30`.
3. Amortisman tutarı = `10.000 × %30` = `3.000 USD`.
4. Gümrük kıymeti = `10.000 - 3.000` = **7.000 USD**.
**SONUÇ:** 7.000 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 167; 15.02.2013/03051 sayılı Tasarruflu Yazı (`Hesaplamaçıkmış.md:2998-3028`; `VERGI_HESAPLAMA_DERLEMESI.md:615-620`).
**DOĞRULAMA:** İlk yıl %20 alınsaydı %40 düşülüp 6.000 (C), model yılı 2018 esas alınsaydı %60 düşülüp 4.000 (A) olurdu. `Hesaplamaçıkmış.md` (Soru 99) ile uyumludur.

---

### GM-2023-099 — Tanklı antrepoda götürü teminat tutarı (GY 527/2 — 2023 tutarları)
**Soru özeti:** 3 adet tanktan oluşan ve kimyevi sıvı gübrenin depolandığı bir antreponun işleticisi antrepo rejiminde kullanılmak üzere götürü teminat vermek istemektedir. Tankların içinde bulunduğu saha 10.000 m² olup, tank hacimleri sırasıyla 1.700 m³, 4.800 m³ ve 6.500 m³'tür. Gümrük Yönetmeliği kapsamında verilecek götürü teminat tutarı kaç TL'dir?
**Şıklar:** A) 4.000.000 TL B) 5.500.000 TL C) 6.500.000 TL D) 7.500.000 TL E) 9.500.000 TL | **Resmî cevap:** A
**VERİLER:**
- Depolanan eşya: Kimyevi sıvı gübre (akaryakıt veya ÖTV (I) sayılı liste eşyası değildir; GY 526/2 yasağına girmez, götürü teminat verilebilir).
- Tank hacimleri: `1.700 + 4.800 + 6.500 = 13.000 m³` (tank/silo antrepolarında alan değil hacim esas alınır).
- Saha alanı: 10.000 m² (şaşırtmaca veri).
- Sınav tarihindeki (5 Kasım 2023) GY md. 527/2 tutarları: ilk 2.000 m³ = `1.000.000 TL`, sonraki her 2.000 m³ = `500.000 TL` (2.000 m³ altındaki artışlar 2.000 m³'e tamamlanır).
**ADIM ADIM ÇÖZÜM:**
1. Toplam tank hacmi = `1.700 + 4.800 + 6.500` = `13.000 m³`.
2. İlk 2.000 m³ sonrası kalan hacim = `13.000 - 2.000` = `11.000 m³`.
3. Ek 2.000 m³ dilim sayısı = `⌈11.000 / 2.000⌉` = `6 dilim` (`5 × 2.000 = 10.000 m³` + kalan `1.000 m³` → `2.000 m³`'e tamamlanır).
4. Sınav tarihindeki GY md. 527/2 tutarlarıyla götürü teminat = `1.000.000 + 6 × 500.000` = `1.000.000 + 3.000.000` = **4.000.000 TL**.
**SONUÇ:** 4.000.000 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GY md. 526/2 ve md. 527/2 (sınav tarihindeki tutarlar: 1.000.000 TL taban + 500.000 TL ek dilim; güncel metin: `GUMRUK_MEVZUATI_TUMU.md:24515-24525`).
**DOĞRULAMA:** Yanlışlıkla 10.000 m² saha alanı esas alınsaydı `1.000.000 + 9 × 500.000 = 5.500.000 TL` (B şıkkı) çıkardı; bu da 2023 dönemindeki `1.000.000 / 500.000 TL` kademesini teyit eder.
**TARTIŞMA/ÇELİŞKİ:** 2024 yılında yapılan değişiklikle GY md. 527/2 tutarları güncellenmiştir (`GUMRUK_MEVZUATI_TUMU.md:24519-24525`: *"a) 1.000 m² veya 2.000 m³'e kadar olanlar için 3.000.000 TL... c) 2.000 m³'den sonraki her 2.000 m³ için 1.000.000 TL (2.000 m³'ün altındaki artışlar 2.000 m³'e tamamlanır). ç) Bir antrepo için hesaplanan götürü teminatın 40.000.000 TL'yi aşması durumunda aşan miktar dikkate alınmaz."*). **Güncel mevzuatla** bu sorunun cevabı `3.000.000 + 6 × 1.000.000 = 9.000.000 TL` olur (alan esas alınsaydı `12.000.000 TL`); her ikisi de 2023 sınav şıklarında yoktur. Resmî cevap sınav tarihindeki (2023) tutarlara göre doğrudur.

---

## GM 2024 (24 Kasım 2024)

### GM-2024-009 — EXW el çantası ithalatında gümrük kıymeti
**Soru özeti:** (A) firması Çin'deki (X)'ten EXW 1.000 adet × 50 USD ticari markalı el çantası satın almaktadır. Çin'de fabrika–ihraç limanı nakliyesi 250 USD, Çin–Mersin deniz taşımacılığı (sigorta dahil) 500 USD, Mersin–Ankara kara taşıması 250 TL, ihraç limanı demurajı 500 USD, Türkiye giriş limanı sonrası demuraj 600 USD, satıcı adına çalışan komisyoncuya 500 USD, (A)'nın Çin'deki (Y)'den alıp (X)'e bedelsiz gönderdiği özel kılıflar adet başı 2 USD, sözleşme gereği ABD'li (Z)'ye marka lisansı adet başı 1 USD, GY Ek-24 laboratuvar tahlili 3.000 TL, tescil öncesi tahliye 1.000 TL, ardiye 3.000 TL (1.000 TL tescil öncesi, 2.000 TL tescil sonrası) olup `1 USD = 1 TL`'dir. Gümrük kıymeti kaç TL'dir?
**Şıklar:** A) 51.000 B) 52.750 C) 54.000 D) 54.750 E) 55.000 | **Resmî cevap:** D
**VERİLER:**
- i) EXW bedel: `1.000 × 50` = 50.000 TL (DAHİL)
- ii) Fabrika–ihraç limanı nakliye: 250 TL (DAHİL); deniz navlunu+sigorta: 500 TL (DAHİL); Mersin–Ankara nakliye: 250 TL (HARİÇ)
- iii) İhraç limanı demurajı: 500 TL (DAHİL — giriş limanına kadar yükleme/taşıma gideri); Türkiye giriş limanı sonrası demuraj: 600 TL (HARİÇ)
- iv) Satıcı adına çalışan komisyoncuya ödeme (satış komisyonu): 500 TL (DAHİL — GK 27/1-a-1)
- v) Bedelsiz gönderilen özel kılıflar: `1.000 × 2` = 2.000 TL (DAHİL — GK 27/1-a-3 / 27/1-b-i)
- vi) Satış sözleşmesi gereği marka lisans ücreti: `1.000 × 1` = 1.000 TL (DAHİL — GK 27/1-c)
- vii–ix) Laboratuvar tahlili (3.000 TL), tahliye (1.000 TL), ardiye (3.000 TL): giriş sonrası giderler (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `50.000 + 250 + 500 + 500 + 500 + 2.000 + 1.000` = **54.750 TL**.
**SONUÇ:** 54.750 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 24, md. 27/1-a-1 (satış komisyonu), md. 27/1-a-3 ve 27/1-b-i (kap/ambalaj/yardım), md. 27/1-c (lisans), md. 27/1-e (giriş limanına kadar nakliye, sigorta ve ihraç limanı demurajı), md. 28/1-a.
**DOĞRULAMA:** Mersin–Ankara nakliyesi eklense 55.000 (E), özel kılıf düşülse 52.750 (B) olurdu. `Hesaplamaçıkmış.md` (Soru 102) ile uyumludur.

---

### GM-2024-010 — S9 devamı ithalatta KDV matrahı
**Soru özeti:** S9'da yer alan veriler dikkate alındığında (diğer vergiler ihmal edilerek) ithalatta KDV matrahı kaç TL'dir?
**Şıklar:** A) 57.350 B) 58.250 C) 59.100 D) 61.000 E) 61.850 | **Resmî cevap:** A
**VERİLER:**
- Gümrük kıymeti (S9): 54.750 TL
- iii) Türkiye giriş limanında gecikme demurajı: 600 TL (KDVK 21/c, tescil öncesi vergilendirilmeyen gider → DAHİL)
- viii) Tescil öncesi tahliye ücreti: 1.000 TL (KDVK 21/c → DAHİL)
- ix) Tescil öncesi ardiye gideri: 1.000 TL (KDVK 21/c → DAHİL)
- ix) Tescil sonrası ardiye gideri: 2.000 TL (HARİÇ)
- vii) Gümrük Laboratuvarı tahlil ücreti (GY Ek-24): 3.000 TL (tescil sonrası muayene aşaması → HARİÇ)
- ii) Mersin–Ankara kara taşıması: 250 TL (tescil sonrası → HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `54.750 TL`.
2. KDVK md. 21/c kapsamında tescil tarihine kadar yapılan vergilendirilmeyen giderler = `600 (giriş limanı demurajı) + 1.000 (tahliye) + 1.000 (tescil öncesi ardiye)` = `2.600 TL`.
3. KDV matrahı = `54.750 + 2.600` = **57.350 TL**.
**SONUÇ:** 57.350 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** 3065 sayılı KDVK md. 21/a ve md. 21/c (`SAİR MEVZUAT KİTABI.md:8107`).
**DOĞRULAMA:** `Hesaplamaçıkmış.md` (Soru 103) ile aynı sonuca ulaşılır (not: orijinal `GM_2024.txt`'de B şıkkı 58.250 olup `Hesaplamacikmis_TEMIZ.md` aktarımında 52.750 olarak kaymıştır; orijinal sınav şıkları esas alınmıştır).

---

### GM-2024-018 — İlişkili firma transferlerinde dolaylı ödeme ve temettü (gümrük kıymeti)
**Soru özeti:** Sonradan kontrolde (A) firmasının ABD'deki ilişkili (X) firmasından yaptığı torna makinesi ithalatına ilişkin transferleri incelenmiş; CIF faturası için 1.000 USD, bu eşya ithali nedeniyle satıcının 3. kişilere olan borcu için 500 USD, satıcıdan yapılan diğer ithalatlar için 2.000 USD ve temettü olarak 1.000 USD transfer edildiği belirlenmiştir. İlişki fiyatı etkilemediğine göre gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 1.000 B) 1.500 C) 2.500 D) 3.500 E) 4.500 | **Resmî cevap:** B
**VERİLER:**
- CIF fatura transferi: 1.000 USD (DAHİL)
- Bu ithalat nedeniyle satıcının 3. kişiye olan borcu için transfer: 500 USD (DAHİL — GK 24/3-a dolaylı ödeme)
- Diğer eşya ithalatları için transfer: 2.000 USD (HARİÇ — başka eşyaya ait)
- Temettü (kâr payı) ödemesi: 1.000 USD (HARİÇ — GY 44/2, ithal eşyası ile ilgisiz)
**ADIM ADIM ÇÖZÜM:**
1. Satış bedeli yöntemi geçerlidir (ilişki fiyatı etkilememiştir).
2. GK md. 24/3-a gereği alıcının satıcının bir yükümlülüğünü karşılamak üzere üçüncü kişiye yaptığı 500 USD'lik ödeme fiilen ödenen veya ödenecek fiyata dahildir.
3. Gümrük kıymeti = `1.000 + 500` = **1.500 USD**.
**SONUÇ:** 1.500 USD → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 24/3-a (satıcı yararına üçüncü kişilere yapılan ödemeler dahildir; eşya ile ilgisi olmayan temettü/kâr payları hariçtir); GY md. 44/2.
**DOĞRULAMA:** Temettü eklense 2.500 (C), diğer ithalatlar eklense 3.500 (D), hepsi toplansa 4.500 (E) olurdu. `Hesaplamaçıkmış.md` (Soru 104) ile uyumludur.

---

### GM-2024-019 — CFR spor ayakkabı ithalatında sigorta, satın alma komisyonu ve pazarlama
**Soru özeti:** (A) firması Kanada'daki (X)'ten CFR teslim şekliyle 5.000 çift × 10 USD spor ayakkabı ithal etmektedir. Ayrıca 500 USD satın alma komisyonu, 100 USD nakliye sigortası ve kendi hesabına 1.000 USD pazarlama-reklam gideri yapmıştır. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 50.000 B) 50.100 C) 50.500 D) 50.600 E) 51.600 | **Resmî cevap:** B
**VERİLER:**
- CFR eşya bedeli (navlun dahil, sigorta hariç): `5.000 × 10 = 50.000 USD` (DAHİL)
- Nakliye sigortası: 100 USD (DAHİL — GK 27/1-e)
- Satın alma komisyonu: 500 USD (HARİÇ — GK 27/1-a-1 & 28/1-e)
- Alıcının kendi hesabına pazarlama ve reklam gideri: 1.000 USD (HARİÇ — GY 44/2)
**ADIM ADIM ÇÖZÜM:**
1. CFR teslim şeklinde navlun fiyata dahil, sigorta hariç olduğundan 100 USD nakliye sigortası kıymete eklenir.
2. Satın alma komisyonu ile alıcının kendi hesabına yaptığı pazarlama/reklam gideri gümrük kıymetine dahil edilmez.
3. Gümrük kıymeti = `50.000 + 100` = **50.100 USD**.
**SONUÇ:** 50.100 USD → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-a-1, md. 27/1-e, md. 28/1-e; GY md. 44/2.
**DOĞRULAMA:** Satın alma komisyonu eklense 50.600 (D), pazarlama da eklense 51.600 (E) olurdu. `Hesaplamaçıkmış.md` (Soru 105) ile uyumludur.

---

### GM-2024-022 — 6 yaşından eski kullanılmış otomobilin bedelsiz ithalatta gümrük kıymeti
**Soru özeti:** 2024 yılında yurt dışından kesin dönüş yapan Yükümlü (A), 2015 yılında sıfır olarak 30.000 Avro'ya satın alıp o tarihten beri kullandığı otomobili bedelsiz ithalat kapsamında 2024 yılında ithal etmek istemektedir. Aracın gümrük kıymeti kaç Avro'dur?
**Şıklar:** A) 3.000 B) 6.000 C) 9.000 D) 20.000 E) 30.000 | **Resmî cevap:** B
**VERİLER:**
- Model ve sıfır alış yılı: 2015 | İthal yılı: 2024
- Fatura kıymeti: 30.000 Avro
- Araç yaşı: `2024 - 2015 = 9 yaş` (> 6 yaş)
**ADIM ADIM ÇÖZÜM:**
1. Eski model taşıtların gümrük kıymetinin tespitine ilişkin genelge esaslarına göre (2011/39, güncel 2025/06 Genelge), 6 yaşa kadar (6 yaş dahil) ilk yıl %20, müteakip her yıl %10 amortisman düşülür (6 yaşta toplam %70 amortisman, kalan %30); **6 yaşından daha eski modeller için ise model yılındaki kıymetinin %20'si** gümrük vergilerine esas kıymet olarak alınır.
2. Araç 9 yaşında (6 yaşından eski) olduğundan: `30.000 × %20` = **6.000 Avro**.
**SONUÇ:** 6.000 Avro → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 167; Kullanılmış/Eski Model Taşıt Kıymet Genelgesi (2011/39 ve güncel 2025/06 Genelge; `Hesaplamaçıkmış.md:3102-3146`).
**DOĞRULAMA:** 6 yaş sınırı (%30 kalan) uygulansaydı 9.000 Avro (C) çıkardı. `Hesaplamaçıkmış.md` (Soru 106) ile uyumludur.

---

### GM-2024-023 — Royalti, çoğaltma hakkı ve 3 yıllık tahakkuk zamanaşımı (kıymet noksanlığı)
**Soru özeti:** Gümrük idaresince 2024 yılında yapılan incelemede yükümlünün hak sahibine; 31/1/2024 tarihli SGB için 10.000 USD marka royaltisi, 31/1/2022 tarihli SGB için 8.000 USD Türkiye'de çoğaltma hakkı royaltisi, 31/1/2020 tarihli SGB için 5.000 USD telif hakkı ve 31/1/2018 tarihli SGB için 2.000 USD patent ödemesi yaptığı tespit edilmiştir. İstenilecek vergilerin hesaplanmasına esas toplam gümrük kıymeti noksanlığı kaç USD'dir?
**Şıklar:** A) 10.000 B) 17.000 C) 18.000 D) 23.000 E) 25.000 | **Resmî cevap:** A
**VERİLER:**
- İnceleme yılı: 2024 (GK md. 197/2 → 3 yıllık tebliğ zamanaşımı)
- 31/1/2024 — 10.000 USD ticari marka royaltisi: Zamanaşımı içinde + GK 27/1-c (DAHİL)
- 31/1/2022 — 8.000 USD Türkiye'de çoğaltma hakkı: Zamanaşımı içinde ancak GK 28/1-d (HARİÇ)
- 31/1/2020 — 5.000 USD telif hakkı: 3 yıllık zamanaşımı dolmuş (31/1/2023) (HARİÇ)
- 31/1/2018 — 2.000 USD patent: 3 yıllık zamanaşımı dolmuş (31/1/2021) (HARİÇ)
**ADIM ADIM ÇÖZÜM:**
1. 31/1/2020 ve 31/1/2018 tarihli beyannamelere ilişkin gümrük yükümlülükleri 2024 yılı itibarıyla GK md. 197/2'deki 3 yıllık tahakkuk/tebliğ zamanaşımına uğradığından vergilendirilemez.
2. 31/1/2022 tarihli beyanname zamanaşımı içinde olsa da ithal eşyasının Türkiye'de çoğaltılması hakkı için yapılan ödemeler GK md. 28/1-d uyarınca gümrük kıymetine dahil edilmez.
3. Yalnız 31/1/2024 tarihli beyanname kapsamındaki ticari marka royaltisi kıymet noksanlığı oluşturur = **10.000 USD**.
**SONUÇ:** 10.000 USD → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-c (royalti/lisans), md. 28/1-d (Türkiye'de çoğaltma hakkı hariç), md. 197/2 (yükümlülüğün doğduğu tarihten itibaren 3 yıllık zamanaşımı).
**DOĞRULAMA:** Çoğaltma hakkı dahil edilse 18.000 (C), zamanaşımı ihmal edilse 17.000 (B), tümü toplansa 25.000 (E) olurdu. `Hesaplamaçıkmış.md` (Soru 107) ile uyumludur.

---

### GM-2024-024 — 91.02 kol saatlerinde iki kalemli MIN/MAX gümrük vergisi hesabı
**Soru özeti:** (A) firması 91.02 pozisyonundan toplam 200 adet kol saatini CIF İstanbul iki kalemde ithal etmektedir: 1. kalem 100 adet × 100 Avro, 2. kalem 100 adet × 5 Avro. İthalat Rejimi Kararında GV oranı `"4,5 MIN 0,3 EUR Adet MAX 0,8 EUR Adet"`tir. Hesaplanacak toplam gümrük vergisi kaç Avro'dur?
**Şıklar:** A) 60 B) 110 C) 160 D) 450 E) 472,5 | **Resmî cevap:** B
**VERİLER:**
- 1. kalem: 100 adet × 100 Avro = 10.000 Avro
- 2. kalem: 100 adet × 5 Avro = 500 Avro
- GV tarifesi: `%4,5`, asgari `0,3 Avro/adet`, azami `0,8 Avro/adet`
**ADIM ADIM ÇÖZÜM:**
1. **1. kalem (100 adet, 10.000 Avro):**
   - Nispi GV = `10.000 × %4,5` = `450 Avro`
   - Asgari (MIN) = `100 × 0,3` = `30 Avro` | Azami (MAX) = `100 × 0,8` = `80 Avro`
   - `450 > 80` olduğundan azami sınır uygulanır → **80 Avro**.
2. **2. kalem (100 adet, 500 Avro):**
   - Nispi GV = `500 × %4,5` = `22,5 Avro`
   - Asgari (MIN) = `100 × 0,3` = `30 Avro` | Azami (MAX) = `100 × 0,8` = `80 Avro`
   - `22,5 < 30` olduğundan asgari sınır uygulanır → **30 Avro**.
3. **Toplam gümrük vergisi** = `80 + 30` = **110 Avro**.
**SONUÇ:** 110 Avro → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** İthalat Rejimi Kararı (3350 s. CK) karma/sınırlı nispi tarife uygulaması (her beyanname kalemi ayrı eşya olarak değerlendirilir, GK md. 60/GY).
**DOĞRULAMA:** Birim bazda ters kontrol: 1. kalemde birim nispi `4,5 Avro > 0,8 Avro` → `0,8 × 100 = 80 Avro`; 2. kalemde birim nispi `0,225 Avro < 0,3 Avro` → `0,3 × 100 = 30 Avro`; toplam `110 Avro`. İki kalem birleştirilseydi `200 × 0,8 = 160` (C), sınırsız nispi `472,5` (E) çıkardı. `Hesaplamaçıkmış.md` (Soru 108) ile uyumludur.

---

### GM-2024-025 — 33.07 tıraş köpüğü ithalatında GV, İGV, ÖTV ve KDV hesabı
**Soru özeti:** İthalatçı (A) firması 33.07 pozisyonundan tıraş köpüğü ithal etmektedir. CIF 8.500 USD, ticari marka için sözleşme gereği 1.000 USD royalti, ithalatçıca 1.000 USD reklam, eşya ile birlikte işlem gören 500 USD koruyucu ambalaj ve 500 USD gümrük müşavirlik ücreti ödenmiştir. Oranlar GV %10, İGV %25, ÖTV %5, KDV %20'dir. İthalatta ödenecek KDV tutarı kaç USD'dir?
**Şıklar:** A) 2.000 B) 2.700 C) 2.835 D) 2.970 E) 3.070 | **Resmî cevap:** C
**VERİLER:**
- CIF: 8.500 USD (DAHİL)
- Sözleşme gereği marka royaltisi: 1.000 USD (DAHİL — GK 27/1-c)
- Eşya ile birlikte işlem gören koruyucu ambalaj: 500 USD (DAHİL — GK 27/1-a-3)
- Pazarlama/reklam gideri: 1.000 USD (HARİÇ — GY 44/2)
- Gümrük müşavirine ödenen ücret: 500 USD (HARİÇ — yurt içi KDV'li hizmet, KDVK 21/c dışı)
- Oranlar: GV %10, İGV %25, ÖTV %5, KDV %20
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `8.500 + 1.000 + 500` = `10.000 USD`.
2. Gümrük Vergisi = `10.000 × %10` = `1.000 USD`.
3. İlave Gümrük Vergisi = `10.000 × %25` = `2.500 USD`.
4. ÖTV matrahı = `10.000 + 1.000 + 2.500` = `13.500 USD` → ÖTV = `13.500 × %5` = `675 USD`.
5. KDV matrahı = `13.500 + 675` = `14.175 USD`.
6. Ödenecek KDV = `14.175 × %20` = **2.835 USD**.
**SONUÇ:** 2.835 USD → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-a-3, 27/1-c; GY md. 44/2; ÖTVK md. 11/3 (IV sayılı liste matrahı = KDVK 21); KDVK md. 21/a–b.
**DOĞRULAMA:** Çarpan kontrolü: `10.000 × (1 + 0,10 + 0,25) × 1,05 × 0,20 = 10.000 × 1,35 × 1,05 × 0,20 = 2.835 USD`. ÖTV ihmal edilseydi `13.500 × 0,20 = 2.700` (B) çıkardı. `Hesaplamaçıkmış.md` (Soru 109) ile uyumludur.

---

### GM-2024-026 — Bedelsiz kamyon ve donanım katkısıyla kar küreme aracı gümrük kıymeti
**Soru özeti:** Türkiye'deki (A) firması, ABD'deki (Y)'den tanesi 10.000 USD'ye aldığı 10 standart kamyonu kar küreme ekipmanı montajı için Kanada'daki (X)'e bedelsiz göndermiştir. (X) araç başı 1.000 USD ücret almıştır. Kanada'daki (Z)'den alınıp (X)'e bedelsiz gönderilen elektronik donanım ve yazılım için (A) tarafından (Z)'ye 6.000 USD, (X)'in komisyoncusuna 1.000 USD, Kanada–Türkiye navlun ve sigortası için 2.500 USD ve Türkiye limanında geç tahliye için 500 USD ödenmiştir. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 113.500 B) 118.500 C) 119.000 D) 119.500 E) 120.000 | **Resmî cevap:** D
**VERİLER:**
- Bedelsiz gönderilen 10 kamyon: `10 × 10.000 = 100.000 USD` (DAHİL — GK 27/1-b-i)
- (X)'e ödenen ekipman ve montaj ücreti: `10 × 1.000 = 10.000 USD` (DAHİL — GK 24)
- Kanada'daki (Z)'den bedelsiz sağlanan elektronik donanım ve yazılım: 6.000 USD (DAHİL — GK 27/1-b-i / iv)
- (X)'in komisyoncusuna ödenen satış komisyonu: 1.000 USD (DAHİL — GK 27/1-a-1)
- Kanada–Türkiye navlun ve sigorta: 2.500 USD (DAHİL — GK 27/1-e)
- Türkiye ithalat limanında geç tahliye (demuraj): 500 USD (HARİÇ — Türkiye'ye giriş sonrası gider, GK 28)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = `100.000 + 10.000 + 6.000 + 1.000 + 2.500` = **119.500 USD**.
**SONUÇ:** 119.500 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 24, md. 27/1-a-1, md. 27/1-b-i, md. 27/1-b-iv, md. 27/1-e; GK md. 28.
**DOĞRULAMA:** Geç tahliye eklense 120.000 (E), komisyon çıkarılsa 118.500 (B), elektronik/yazılım çıkarılsa 113.500 (A) olurdu. `Hesaplamaçıkmış.md` (Soru 110) ile uyumludur.

---

### GM-2024-027 — Sınai makine ithalatında patent bedeli, ithalat sonrası kurulum ve bağımsız proses anlaşması
**Soru özeti:** (A) firması Japonya'daki (X)'ten CIF 5 adet × 15.000 USD sınai makine ithal edecektir. İthalattan sonra (X) tarafından yapılacak kurulum için makine başı 200 USD, patent hakkına konu bu makinelerin patent kullanım bedeli için yıllık toplam 2.000 USD ve satıcı ile yapılan bağımsız ayrı bir anlaşma kapsamında ayrıca sağlanan tescilli üretim süreçleriyle üretilen ürünlerin satışından ilk yıl 1.000 USD ödenecektir. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 75.000 B) 76.000 C) 77.000 D) 78.000 E) 79.000 | **Resmî cevap:** C
**VERİLER:**
- CIF makine bedeli: `5 × 15.000 = 75.000 USD` (DAHİL)
- İthalat sonrası kurulum hizmeti: `5 × 200 = 1.000 USD` (HARİÇ — GK 28/1-b)
- Makinelerin patent kullanım bedeli: 2.000 USD (DAHİL — GK 27/1-c, GY 56)
- Bağımsız ayrı anlaşmayla tescilli üretim süreci (proses) bedeli: 1.000 USD (HARİÇ — ithal eşyası satışının koşulu olmayan ayrı anlaşma, GY 56)
**ADIM ADIM ÇÖZÜM:**
1. İthalattan sonra yapılan 1.000 USD kurulum gideri GK md. 28/1-b gereği kıymete dahil edilmez.
2. Makinelerin kendisiyle ilgili 2.000 USD patent kullanım bedeli GK md. 27/1-c gereği kıymete eklenir.
3. Bağımsız ayrı bir anlaşmaya konu 1.000 USD tescilli üretim süreci ödemesi, makine ithalatının satış koşulu olmadığından kıymete eklenmez.
4. Gümrük kıymeti = `75.000 + 2.000` = **77.000 USD**.
**SONUÇ:** 77.000 USD → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-c, md. 28/1-b; GY md. 56 (royalti/lisansın ithal eşyasıyla ilgili olması ve satış koşulu taşıması şartı).
**DOĞRULAMA:** Bağımsız proses eklense 78.000 (D), kurulum da eklense 79.000 (E), patent eklenmese 75.000 (A) çıkardı. `Hesaplamaçıkmış.md` (Soru 111) ile uyumludur.

---

### GM-2024-029 — Kıymet kriterli gözetimde indirime konu edilebilecek KDV tutarı (7846 s. CK)
**Soru özeti:** Yükümlü (A), kıymet kriterli gözetime tabi eşyada 100.000 TL gözetim kıymetine ulaşmak için CIF 90.000 TL fatura tutarına 10.000 TL ilave ederek 100.000 TL beyan etmiştir. %10 GV ve %20 KDV tahsil edilen bu işlemde KDV mevzuatına göre indirime konu edilebilecek KDV tutarı kaç TL'dir?
**Şıklar:** A) 18.000 B) 19.800 C) 20.000 D) 22.000 E) 28.800 | **Resmî cevap:** B
**VERİLER:**
- Gerçek CIF fatura bedeli: 90.000 TL
- Tevsik edilemeyen gözetim kıymeti ilavesi: 10.000 TL
- Beyan edilen gümrük kıymeti: 100.000 TL
- GV: %10 | KDV: %20 (başkaca ithalat vergisi yok)
**ADIM ADIM ÇÖZÜM:**
1. Ödenen toplam GV = `100.000 × %10` = `10.000 TL`.
2. Ödenen toplam KDV = `(100.000 + 10.000) × %20` = `22.000 TL`.
3. 23/11/2023 tarihli ve 7846 sayılı Cumhurbaşkanı Kararı md. 1/1 uyarınca, gözetim uygulamasına tabi mallarda beyan olunan ve tevsik edilemeyen tutarlar (10.000 TL) ile bu tutarlar nedeniyle doğan ve KDV matrahına dahil olan vergiler (`10.000 × %10 = 1.000 TL` GV) dolayısıyla ödenen KDV indirilemez:
   - İndirilemeyecek KDV = `(10.000 + 1.000) × %20` = `2.200 TL`.
4. İndirime konu edilebilecek KDV = `22.000 - 2.200` = **19.800 TL**.
**SONUÇ:** 19.800 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** 23/11/2023 tarihli ve 7846 sayılı Cumhurbaşkanı Kararı md. 1/1 (`Hesaplamaçıkmış.md:3181-3189`: *"gözetim uygulamasına tabi tutulan mallara ilişkin gümrük beyannamelerinde beyan olunan ve tevsik edilemeyen tutarlar ile bu tutarlar nedeniyle doğan ve KDV matrahına dâhil olan her türlü vergi, resim, harç ve paylar dolayısıyla ödenen KDV'nin indirim hakkı kaldırılmıştır."*).
**DOĞRULAMA:** Ters kontrol (doğrudan tevsik edilen 90.000 TL üzerinden): `GV = 90.000 × %10 = 9.000 TL`; `İndirilebilir KDV = (90.000 + 9.000) × %20 = 19.800 TL`. Yalnız 10.000 TL'nin KDV'si düşülüp GV payı (200 TL) unutulsa 20.000 (C), 7846 CK öncesi toplam KDV alınsa 22.000 (D) çıkardı. `Hesaplamaçıkmış.md` (Soru 112) ile birebir uyumludur.

---

## GM 2025 (30 Kasım 2025)

### GM-2025-012 — KDV'si ödenmiş tescil öncesi ardiyede ÖTV ve KDV toplamı
**Soru özeti:** İthale konu 1.000 TL CIF kıymetindeki eşya için beyanname tescil tarihinden önce 120 TL tutarında ardiye faturası ödenmiştir (100 TL ardiye + antrepo işletmecisinin KDV istisnasından vazgeçmesi nedeniyle 20 TL KDV). Eşyada GV %0, ÖTV %20, KDV %20'dir. Serbest dolaşıma giriş beyannamesi ile ithal esnasında ödenmesi gereken gümrük vergileri tutarı kaç TL'dir?
**Şıklar:** A) 400 B) 440 C) 448 D) 464 E) 484 | **Resmî cevap:** D
**VERİLER:**
- CIF kıymet = 1.000 TL
- Tescil öncesi ardiye faturası = 120 TL (100 TL net ardiye + 20 TL KDV)
- GV = %0, ÖTV = %20, KDV = %20
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = **1.000 TL** (ardiye gideri fiyattan ayrı faturalandığından gümrük kıymetine girmez).
2. Gümrük Vergisi = 1.000 × %0 = **0 TL**.
3. ÖTV matrahı = 1.000 (CIF) + 0 (GV) + 100 (tescil öncesi net ardiye; KDV'si ödenmiş olsa da ÖTV ile vergilendirilmediğinden ÖTV matrahına girer) = **1.100 TL**.
4. ÖTV = 1.100 × %20 = **220 TL**.
5. KDV matrahı = 1.000 (CIF) + 0 (GV) + 220 (ÖTV) = **1.220 TL** (100 TL ardiye gideri istisnadan vazgeçilerek %20 KDV ile vergilendirildiği için KDVK md. 21/c gereği KDV matrahına **girmez**).
6. KDV = 1.220 × %20 = **244 TL**.
7. Ödenmesi gereken toplam gümrük vergileri = 0 + 220 + 244 = **464 TL**.
**SONUÇ:** 464 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 3065 s. KDVK md. 21/a-b-c ("tescil tarihine kadar yapılan diğer giderler ve ödemelerden vergilendirilmeyenler"); 4760 s. ÖTVK md. 11/3; ÖTV (IV) Sayılı Liste Uygulama Genel Tebliği (ithalatta ÖTV matrahı).
**DOĞRULAMA:** Ters kontrol: (1.000 + 100) × 0,20 = 220; (1.000 + 220) × 0,20 = 244; 220 + 244 = 464 TL. `gm-envanter/envanter_2025_not.md` notuyla birebir uyumludur.
**TARTIŞMA/ÇELİŞKİ:** ÖTVK md. 11/3 lafzı "hesaplanacak ÖTV hariç, KDV matrahını oluşturan unsurlar" şeklinde olduğundan dar yorumla KDV'si ödenmiş ardiyenin ÖTV matrahına da girmeyeceği savunulabilir (bu yorumda ÖTV 200 + KDV 240 = 440 TL → şık B çıkar). Ancak GİB/Ticaret Bakanlığı yerleşik uygulamasında KDV ile vergilendirilen ardiye yalnız KDV yönünden "vergilendirilmiş" sayılır, ÖTV matrahına dahil edilir; resmî cevap D (464 TL) bu uygulamayı esas almıştır. *(Çapraz sınav notu: Aynı komisyon doktrini **GM-2022-094**'te Türkiye'de KDV'si ödenen 50.000 TL plan bedeli için de uygulanarak resmî D = 466.200 TL bulunmuştur; bkz. GM-2022-094 TARTIŞMA/ÇELİŞKİ bölümü.)*

---

### GM-2025-013 — Noksan kıymet beyanında GK 234/1-b para cezası (GV + EMY + KDV)
**Soru özeti:** Yükümlü (A) firmasının serbest dolaşıma giriş rejimi kapsamındaki ithalatında idarece tespit edilen noksan kıymet beyanı nedeniyle tahsili gereken GV 1.250 TL, EMY 1.250 TL, KDV 500 TL olarak hesaplanmıştır. Uygulanacak para cezası kaç TL'dir?
**Şıklar:** A) 5.250 B) 6.000 C) 7.750 D) 9.000 E) 9.900 | **Resmî cevap:** D
**VERİLER:**
- Noksan GV = 1.250 TL
- Noksan EMY = 1.250 TL
- Noksan KDV = 500 TL
**ADIM ADIM ÇÖZÜM:**
1. Noksan kıymet beyanına isabet eden toplam ithalat vergileri farkı = 1.250 (GV) + 1.250 (EMY) + 500 (KDV) = **3.000 TL**.
2. GK md. 234/1-b ve KDVK md. 51 uyarınca vergi farkının üç katı para cezası = 3.000 × 3 = **9.000 TL**.
**SONUÇ:** 9.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 234/1-b (noksan kıymet beyanında vergi farkının 3 katı para cezası), GK md. 3/8-a ve 3/9 (ithalat/gümrük vergileri tanımına eş etkili mali yüklerin/EMY'nin dahil olması); 3065 s. KDVK md. 51 (ithalde KDV farklarına GK esaslarına göre ceza uygulanması).
**DOĞRULAMA:** A şıkkı (5.250 TL) EMY'yi hariç bırakan çeldiricidir [(1.250 + 500) × 3 = 5.250]; B şıkkı (6.000 TL) 2 kat uygulayan çeldiricidir.

---

### GM-2025-014 — Beyan edilmeyen royalti (2 no'lu KDV mahsubu + GK 234/1-b)
**Soru özeti:** Serbest dolaşıma giriş rejiminde gümrük kıymetine dahil edilmesi gereken 10.000 TL royalti ödemesi gümrüğe beyan edilmemiş, buna tekabül eden 2.000 TL KDV ise 2 no'lu KDV beyannamesiyle vergi dairesine yatırılmıştır. Eşyada GV %10, KDV %20'dir. Yapılacak ek tahakkuk ve varsa ceza tutarlarının toplamı kaç TL'dir?
**Şıklar:** A) 4.800 B) 10.800 C) 12.000 D) 12.800 E) 18.800 | **Resmî cevap:** A
**VERİLER:**
- Beyan edilmeyen royalti = 10.000 TL
- Vergi dairesine 2 no'lu KDV beyannamesiyle ödenen KDV = 2.000 TL
- GV = %10, KDV = %20
**ADIM ADIM ÇÖZÜM:**
1. Ek Gümrük Vergisi = 10.000 × %10 = **1.000 TL**.
2. Royalti + ek GV üzerinden doğması gereken toplam KDV = (10.000 + 1.000) × %20 = 11.000 × %20 = **2.200 TL**.
3. 2 no'lu KDV beyannamesiyle vergi dairesine ödenen 2.000 TL KDV mahsup edildiğinde gümrükte noksan kalan KDV farkı = 2.200 − 2.000 = **200 TL** (yalnız 1.000 TL ek GV'nin %20 KDV'si).
4. Toplam ek tahakkuk = 1.000 (GV) + 200 (KDV farkı) = **1.200 TL**.
5. GK md. 234/1-b uyarınca para cezası = 1.200 × 3 = **3.600 TL**.
6. Ek tahakkuk + ceza toplamı = 1.200 + 3.600 = **4.800 TL**.
**SONUÇ:** 4.800 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 27/1-c (royaltinin kıymete dahiliyeti), GK md. 234/1-b (3 kat para cezası); KDVK md. 51; GGT (Gümrük Kıymeti) Seri No:2 md. 9/6 (yalnız KDV'ye tabi eşyada 2 no'lu beyanla KDV ödenmişse yalnız GK 241 uygulanır; GV'ye tabi eşyada ise ödenen KDV mahsup edilerek kalan GV + GV'nin KDV'si üzerinden ek tahakkuk ve 234/1-b cezası uygulanır).
**DOĞRULAMA:** Kısa yol: Ek tahakkuk = 1.000 × 1,20 = 1.200 TL; toplam (ek tahakkuk + 3 kat ceza) = 1.200 × 4 = 4.800 TL. Çeldiriciler: B (10.800 = 1.200 + 3.200×3), D (12.800 = 3.200×4).

---

### GM-2025-015 — ÖTV (I) sayılı liste ithalinde gümrükçe tahsil edilecek vergiler (KDVK 21/ç KRİTİK KONTROL)
**Soru özeti:** Yükümlü (A), ÖTV Kanunu eki (I) sayılı listenin (A) cetvelinde yer alan CIF 10.000 TL kıymetinde, 1.000 litre eşya ithal etmektedir. Litre başına ÖTV 15 TL, GV %10, KDV %20'dir. Serbest dolaşıma giriş beyannamesi kapsamında gümrük idaresince tahsil edilecek gümrük vergileri tutarı kaç TL'dir?
**Şıklar:** A) 3.000 B) 3.200 C) 4.500 D) 13.200 E) 21.000 | **Resmî cevap:** B
**VERİLER:**
- CIF kıymet = 10.000 TL
- Miktar = 1.000 litre; ÖTV (I)-(A) maktu tutar = 15 TL/litre
- GV = %10, KDV = %20
- Sınav tarihi = **30 Kasım 2025** (7555 s.K. ile eklenen KDVK md. 21/ç yürürlük tarihi: **24 Temmuz 2025**)
**ADIM ADIM ÇÖZÜM (Sınav tarihinde yürürlükte olan güncel mevzuata göre — ANA ÇÖZÜM):**
1. Gümrük Vergisi = 10.000 × %10 = **1.000 TL** (gümrükçe tahsil edilir).
2. ÖTV (I)-(A) = 1.000 litre × 15 TL/litre = **15.000 TL**. 4760 s. ÖTVK md. 16/4 gereği (I) sayılı listedeki malların ithalinde ÖTV gümrük idaresince **tahsil edilmez, teminata bağlanır**.
3. **KDV Matrahı (3065 s. KDVK md. 21/ç — 24.07.2025 yürürlük tarihli):** 4760 s. Kanunun 16/4 maddesi uyarınca teminat karşılığı ithal edilen malın teminatının hesaplanmasına esas ÖTV tutarı ithalatta KDV matrahına **dahildir**.
   - KDV Matrahı = 10.000 (CIF) + 1.000 (GV) + 15.000 (teminata bağlanan ÖTV) = **26.000 TL**.
4. KDV = 26.000 × %20 = **5.200 TL** (gümrükçe tahsil edilir).
5. Gümrük idaresince tahsil edilecek toplam vergi = 1.000 (GV) + 5.200 (KDV) = **6.200 TL**.
**SONUÇ:** 6.200 TL → şıklarda YOK | Resmî: B (3.200 TL) | **Durum: SIKLARDA_YOK**
**DAYANAK:** 4760 s. ÖTVK md. 16/4 (teminat); 3065 s. KDVK md. 21/a, 21/b ve **21/ç** (24.07.2025 tarihli 7555 s.K. değişikliği).
**DOĞRULAMA:** Aynı soru kalıbı 1 yıl sonraki **GM-2026-043** sorusunda tekrar sorulmuş ve bu kez yeni KDVK md. 21/ç kuralı eksiksiz uygulanarak doğru cevap D (12.800 / 16.800 TL) ilan edilmiştir (bkz. aşağıda GM-2026-043 karşılaştırması).
**TARTIŞMA/ÇELİŞKİ:**
- **Resmî cevabı (B = 3.200 TL) veren ESKİ kural (24.07.2025 öncesi):** KDVK md. 21/ç eklenmeden önce teminata bağlanan ÖTV(I) tutarı KDV matrahına girmiyordu: KDV matrahı = 10.000 + 1.000 = 11.000 TL → KDV = 2.200 TL → Toplam = 1.000 + 2.200 = **3.200 TL (şık B)**.
- **Mevzuat kanıtı (birebir alıntı):**
  - `2027gmnot/SAİR MEVZUAT KİTABI.md:8100-8111`:
    > `İTHALATTA MATRAH – Md.21`
    > `➢ İTHALATTA VERGİNİN MATRAHI aşağıda gösterilen unsurların toplamıdır:`
    > `...`
    > `ç) 4760 sayılı Kanunun 16 ncı maddesinin (4) numaralı fıkrası uyarınca teminat karşılığı ithal edilen malın teminatının hesaplanmasına esas özel tüketim vergisi tutarı. (24.07.2025) (ÖTV I sayılı listedeki malların ithalinde teminata bağlanan ÖTV tutarı)`
  - `2027gmnot/SAİR MEVZUAT KİTABI.md:9163-9165`:
    > `4. (I) SAYILI LİSTEDEKİ MALLARIN İTHALİNDE, − Ödenecek özel tüketim vergisine karşılık olmak üzere türü, tutarı ve çözümüne ilişkin usul ve esasları Maliye Bakanlığınca belirlenmek suretiyle TEMİNAT ALINIR.`
- **Sonuç:** Sınav tarihi olan **30.11.2025** itibarıyla KDVK md. 21/ç 4 ayı aşkın süredir yürürlükteydi. Buna rağmen soru ve resmî cevap eski mevzuata göre hazırlanmış; yürürlükteki mevzuata göre doğru sonuç olan **6.200 TL** şıklarda yer almamıştır.

---

### GM-2025-016 — Kesin dönüşte bedelsiz kullanılmış otomobil gümrük kıymeti (amortisman)
**Soru özeti:** 2025 yılında yurt dışından kesin dönüş yapan Yükümlü (A), 2023 yılında kullanılmış olarak satın aldığı 2022 model otomobili bedelsiz ithalat kapsamında yurda ithal etmek istemekte ve 2023 yılına ait 10.000 TL'lik faturayı ibraz etmektedir. Aracın gümrük kıymeti kaç TL'dir? (Navlun ve sigorta ihmal edilmiştir.)
**Şıklar:** A) 10.000 B) 8.000 C) 7.000 D) 6.000 E) 2.000 | **Resmî cevap:** D
**VERİLER:**
- Model yılı = 2022; Fatura (satın alma) yılı = 2023; İthalat yılı = 2025
- Fatura kıymeti = 10.000 TL
**ADIM ADIM ÇÖZÜM:**
1. Model yılı (2022) ile fatura yılı (2023) arasındaki fark **1 yıldır** (1 yıldan fazla değil).
2. Kullanılmış taşıtlarda bedelsiz ithalat amortisman uygulamasına (2025/06 Genelge / eski 2011/39 ve GGM tasarruflu yazısı) göre model-fatura yılı farkı 1 yıldan fazla olmadığında, **fatura yılından itibaren (fatura yılı dahil)** ilk yıl %20, takip eden yıllar %10 (6. yıl dahil) normal amortisman düşülür:
   - 2023 yılı (1. yıl): %20 → 2.000 TL
   - 2024 yılı (2. yıl): %10 → 1.000 TL
   - 2025 yılı (3. yıl): %10 → 1.000 TL
   - Toplam amortisman = %40 → **4.000 TL**.
3. Gümrük kıymeti = 10.000 − 4.000 = **6.000 TL**.
**SONUÇ:** 6.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 167/5-a; 2009/15481 s. BKK; 2025/06 sayılı Genelge (eski 2011/39) ve 15.02.2013/03051 sayılı tasarruflu yazı (`2027gmnot/VERGI_HESAPLAMA_DERLEMESI.md:606-613`).
**DOĞRULAMA:** Fark >1 yıl olsaydı (ör. 2021 model, 2023 fatura, 2025 ithal — GMY 2025/S34) fatura yılı hariç her yıl %10 (%20 toplam → 8.000 TL, şık B) uygulanırdı; burada fark 1 yıl olduğu için %40 düşülerek 6.000 TL elde edilir.

---

### GM-2025-017 — Gümrük kıymetine dahil edilecek royalti ve lisans ücretleri toplamı
**Soru özeti:** (A) firmasının yurt dışında üretilen ileri teknoloji makinelerin ithalinde satış sözleşmesi koşulları gereğince ödemesi gereken 5 kalem royalti/lisans ücreti verilmiştir: ticari marka 5.000 TL, üretim süreci patenti 4.000 TL, Türkiye'de çoğaltma hakkı 3.000 TL, know-how 2.000 TL, dağıtım ve tekrar satış hakları 1.000 TL. Gümrük kıymetine dahil edilmesi gereken toplam tutar kaç TL'dir?
**Şıklar:** A) 15.000 B) 14.000 C) 12.000 D) 11.000 E) 10.000 | **Resmî cevap:** C
**VERİLER:**
- Ticari marka lisansı = 5.000 TL (satış sözleşmesi koşulu → **DAHİL**)
- Üretim süreci patenti = 4.000 TL (satış sözleşmesi koşulu → **DAHİL**)
- Türkiye'de çoğaltma hakkı = 3.000 TL (GK 27/5-a ve GK 28/d → **HARİÇ**)
- Teknoloji know-how = 2.000 TL (satış sözleşmesi koşulu → **DAHİL**)
- Dağıtım ve tekrar satış hakkı = 1.000 TL (GK 27/5-b gereği satış koşulu **olduğundan** → **DAHİL**)
**ADIM ADIM ÇÖZÜM:**
1. Kıymete dahil kalemler = 5.000 + 4.000 + 2.000 + 1.000 = **12.000 TL**.
2. Türkiye'de çoğaltma hakkı (3.000 TL) satış koşulu olsa dahi GK md. 27/5-a ve 28/d uyarınca hariç bırakılır.
**SONUÇ:** 12.000 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 27/1-c, GK md. 27/5-a (Türkiye'de çoğaltma hakkı hariç), GK md. 27/5-b ("satış koşulu olmaması kaydıyla" dağıtım/tekrar satış hariç; burada satış sözleşmesi koşulu olduğu için dahil), GK md. 28/d; GY md. 56/1, 56/3.
**DOĞRULAMA:** Ters kontrol: Toplam 15.000 − 3.000 (TR'de çoğaltma) = 12.000 TL. D şıkkı (11.000 TL) dağıtım/tekrar satış hakkının satış koşulu istisnasını gözden kaçıran çeldiricidir.

---

### GM-2025-019 — Tam muafiyetli geçici ithalatın serbest dolaşıma girişinde GK 207 gecikme zammı ve vergi toplamı
**Soru özeti:** 10.000 TL kıymetinde tam muafiyet suretiyle geçici ithal edilen eşyanın serbest dolaşıma girişinde, banka mektubuyla teminata bağlanan gümrük vergileri için GK md. 207 uyarınca 4 aylık süreye %2,5 oranında gecikme zammı hesaplanmıştır (GV %10, KDV %20). Tahsili gereken vergiler toplamı kaç TL'dir?
**Şıklar:** A) 3.000 B) 3.200 C) 3.264 D) 3.520 E) 3.584 | **Resmî cevap:** C
**VERİLER:**
- Gümrük kıymeti = 10.000 TL
- GV = %10, KDV = %20
- GK md. 207 gecikme zammı = 4 ay × aylık %2,5 = %10 (teminat mektubu verildiğinden nakdî teminat dışıdır)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük Vergisi = 10.000 × %10 = **1.000 TL**.
2. Başlangıçta teminata bağlanan KDV = (10.000 + 1.000) × %20 = **2.200 TL**.
3. Teminata bağlanan toplam gümrük vergisi = 1.000 + 2.200 = **3.200 TL**.
4. GK md. 207/1-b gecikme zammı = 3.200 × (4 × %2,5) = 3.200 × %10 = **320 TL**.
5. Gecikme zammının KDV matrahına dahil edilmesi (KDVK md. 21/c uygulaması):
   - KDV matrahı = 10.000 (GK) + 1.000 (GV) + 320 (gecikme zammı) = **11.320 TL**.
   - KDV = 11.320 × %20 = **2.264 TL**.
6. Tahsili gereken **vergiler toplamı** (gecikme zammı vergi değildir, ayrıca tahsil edilir) = 1.000 (GV) + 2.264 (KDV) = **3.264 TL**.
**SONUÇ:** 3.264 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 207/1-b (şartlı muafiyet rejiminde nakdî teminat dışı teminata gecikme zammı); 3065 s. KDVK md. 21/a-b-c.
**DOĞRULAMA:** Tüm şıklar bu mekanizmanın türevleridir: B = 3.200 (GZ KDV matrahına girmezse), C = 3.264 (GZ KDV matrahına girer, yalnız vergiler), D = 3.520 (3.200 + 320), E = 3.584 (3.264 + 320).
**TARTIŞMA/ÇELİŞKİ:** `gm-envanter/envanter_2025_not.md` notunda da belirtildiği gibi, GK 207 gecikme zammının KDV matrahına girdiği hususu temel ders kaynaklarında açıkça vurgulanmasa da, sorunun şık mimarisi (3.264 ve 3.584) ve resmî cevap (C = 3.264 TL) bu kuralı (KDVK md. 21/c kapsamında tescile kadar doğan gecikme zammının KDV matrahına dahil edilmesini ve "vergiler toplamı" ifadesinin gecikme zammını dışarıda bırakmasını) kesinleştirmektedir.

---

### GM-2025-020 — Gümrük kıymeti (satıcı garantisi + stopajlı net lisans brütleştirme)
**Soru özeti:** 200 adet × 100 TL CIF Mersin sınai makine ithalinde: satıcı tarafından sağlanan garanti 1.500 TL; sözleşme uyarınca 400 TL net lisans ücreti ve buna ait %20 kurumlar vergisi stopajı; Türkiye'de üniversitede 1.000 TL KDV dahil ekspertiz; tescil sonrası 1.000 TL fazla mesai; 1.500 TL ardiye (1.000 öncesi, 500 sonrası); yazılı finansman anlaşmasıyla piyasa koşullarında 1.000 TL faiz + 50 TL BSMV; ithalatçı bankasına 1.000 TL akreditif teyit komisyonu ödenmiştir. Gümrük kıymeti kaç TL'dir?
**Şıklar:** A) 20.000 B) 21.500 C) 21.900 D) 22.000 E) 23.000 | **Resmî cevap:** D
**VERİLER:**
- I. CIF Mersin = 200 × 100 = 20.000 TL (**DAHİL**)
- II. Satıcı tarafından sağlanan garanti = 1.500 TL (**DAHİL**, GK 24/3-a)
- III. Net lisans = 400 TL, KV stopajı = %20 → Brüt lisans = 400 / (1 − 0,20) = **500 TL** (**DAHİL**, GK 27/1-c)
- IV. TR'de üniversite ekspertizi (1.000 TL KDV dahil) → **HARİÇ**
- V. Tescil sonrası fazla mesai (1.000 TL) → **HARİÇ**
- VI. Ardiye (1.000 + 500 = 1.500 TL) → **HARİÇ** (fiyattan ayrı antrepo muhafaza gideri)
- VII. Yazılı finansman anlaşması piyasa faizi (1.000 TL) + BSMV (50 TL) → **HARİÇ** (GK 28/c)
- VIII. İthalatçı bankasına akreditif teyit komisyonu (1.000 TL) → **HARİÇ**
**ADIM ADIM ÇÖZÜM:**
1. Temel CIF bedeli = 200 × 100 = **20.000 TL**.
2. Satıcı tarafından sağlanan garanti ödemesi = **+1.500 TL** (alıcının kendi hesabına yaptığı garanti hariçtir; satıcıya ödenen garanti bedeli fiilen ödenen/ödenecek fiyatın parçasıdır).
3. Stopaj dahil brüt lisans ücreti = 400 / 0,80 = **+500 TL** (kontrol: 500 × %20 = 100 TL stopaj, 500 − 100 = 400 TL net).
4. IV–VIII kalemleri gümrük kıymetine dahil edilmez.
5. Gümrük kıymeti = 20.000 + 1.500 + 500 = **22.000 TL**.
**SONUÇ:** 22.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 24/3-a, GK md. 27/1-c, GK md. 28/c; GY md. 43, 52, 56; GGM royalti stopaj brütleştirme uygulaması.
**DOĞRULAMA:** C şıkkı (21.900 TL) lisansı brütleştirmeden net 400 TL ekleyen çeldiricidir; E şıkkı (23.000 TL) fazladan 1.000 TL (ardiye/komisyon/mesai) ekleyen çeldiricidir.

---

### GM-2025-062 — 180 günü aşan vadeli ihracatta bedelin yurda getirilme süresi
**Soru özeti:** Türkiye'de yerleşik A firması ile Almanya'daki B firması beyaz eşya ihracatında fiili ihracat tarihinden itibaren 200 günlük vade belirlemiştir. A firması ihracat bedellerini TCMB İhracat Genelgesi uyarınca azami kaç gün içinde yurda getirmek zorundadır?
**Şıklar:** A) 270 gün B) 290 gün C) 320 gün D) 360 gün E) 380 gün | **Resmî cevap:** B
**VERİLER:**
- Sözleşmede belirlenen vade = 200 gün (> 180 gün)
- 180 günü aşan vadelerde vade bitiminden itibaren tanınan ek süre = 90 gün
**ADIM ADIM ÇÖZÜM:**
1. Sözleşmede 180 günden fazla vade (200 gün) öngörüldüğünden, ihracat bedellerinin vade bitiminden itibaren **90 gün** içinde yurda getirilmesi gerekir.
2. Fiili ihracat tarihinden itibaren azami süre = 200 + 90 = **290 gün**.
**SONUÇ:** 290 gün → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** TCMB İhracat Genelgesi md. 5/5 (`2027gmnot/SAİR MEVZUAT KİTABI.md:3936-3937`: "İhracat işlemlerine ait sözleşmelerde bedellerin tahsili için fiili ihraç tarihinden itibaren 180 GÜNDEN FAZLA VADE öngörülmesi durumunda, bedellerin vade bitiminden itibaren 90 GÜN içinde yurda getirilmesi zorunludur.").
**DOĞRULAMA:** A (270 = 180+90) ve E (380 = 200+180) çeldiricilerdir.

---

## GM 2026 (15 Kasım 2026)

### GM-2026-036 — İthalatta KDV matrahı (tescil öncesi/sonrası ardiye, ekspertiz, fazla mesai, yurt içi taşıma, ÖTV)
**Soru özeti:** Fatura kıymeti CIF 60.000 TL olan eşya için tescilden önce 700 TL, tescilden sonra 300 TL ardiye gideri; ithalattan sonra üniversitede 2.000 TL (KDV dahil) ekspertiz; tescilden sonra 1.000 TL fazla mesai ve ithalattan sonra limandan Ankara'ya 1.000 TL taşıma ödenmiştir. GV %0, ÖTV %20, KDV %20'dir. İthalatta KDV matrahı kaç TL'dir?
**Şıklar:** A) 72.840 TL B) 73.000 TL C) 73.200 TL D) 74.400 TL E) 75.600 TL | **Resmî cevap:** A
**VERİLER:**
- CIF kıymet = 60.000 TL
- Tescil öncesi ardiye = 700 TL (**DAHİL**, KDVK 21/c & ÖTVK 11/3)
- Tescil sonrası ardiye (300 TL), ithalat sonrası ekspertiz (2.000 TL), tescil sonrası fazla mesai (1.000 TL), yurt içi Ankara taşıması (1.000 TL) → **HARİÇ**
- GV = %0, ÖTV = %20, KDV = %20
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = **60.000 TL**; GV = 60.000 × %0 = **0 TL**.
2. ÖTV matrahı = 60.000 (CIF) + 0 (GV) + 700 (tescil öncesi ardiye) = **60.700 TL**.
3. ÖTV = 60.700 × %20 = **12.140 TL**.
4. KDV matrahı = 60.000 (CIF) + 0 (GV) + 700 (tescil öncesi ardiye) + 12.140 (ÖTV) = **72.840 TL**.
**SONUÇ:** 72.840 TL → şık A | Resmî: A | **Durum: TAMAM**
**DAYANAK:** 3065 s. KDVK md. 21/a-b-c; 4760 s. ÖTVK md. 11/3; GK md. 28/a.
**DOĞRULAMA:** Kısa yol: 60.700 × 1,20 = 72.840 TL. Çeldiriciler: C (73.200 = 61.000 × 1,20, tescil sonrası 300 TL ardiye de eklenirse), D (74.400 = 62.000 × 1,20).

---

### GM-2026-037 — Gümrük kıymeti (FOB + navlun + belgesiz %3 emsal sigorta; ortak veri S37–S38)
**Soru özeti:** A firması tanesi 1.000 USD'den 100 adet eşyayı FOB almıştır. 3.000 USD yurt dışı navlun, ithalat öncesi üniversitede 2.000 TL (KDV dahil) ekspertiz, tescil sonrası 3.000 TL fazla mesai, 3.000 TL ardiye (1.000 TL'si tescil sonrası), 1.000 USD satın alma komisyonu ödenmiş; sigorta belgesi sunulamamıştır. %10 GV, 10 USD/adet EMY, %10 KDV; 1 USD = 1 TL. Eşyanın gümrük kıymeti kaç TL'dir?
**Şıklar:** A) 100.000 B) 106.000 C) 109.000 D) 114.000 E) 116.000 | **Resmî cevap:** B
**VERİLER:**
- FOB = 100 × 1.000 USD × 1 = 100.000 TL
- Yurt dışı navlun = 3.000 TL (**DAHİL**, GK 27/1-e)
- Belgesiz sigorta = FOB × %3 = 3.000 TL (**DAHİL**, GY md. 51/9)
- Ekspertiz (2.000 TL KDV dahil), tescil sonrası fazla mesai (3.000 TL), ardiye (3.000 TL), satın alma komisyonu (1.000 TL) → **HARİÇ**
**ADIM ADIM ÇÖZÜM:**
1. FOB mal bedeli = 100 × 1.000 × 1 = **100.000 TL**.
2. Yurt dışı navlun = **+3.000 TL**.
3. Sigorta poliçesi ibraz edilemediğinden GY md. 51/9 uyarınca emsal sigorta = 100.000 × %3 = **+3.000 TL**.
4. Satın alma komisyonu (GK 28/e), ardiye, yurt içi ekspertiz ve tescil sonrası fazla mesai kıymete dahil edilmez.
5. Gümrük kıymeti = 100.000 + 3.000 + 3.000 = **106.000 TL**.
**SONUÇ:** 106.000 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 27/1-e, GK md. 28/e; GY md. 51/9 (`2027gmnot/GUMRUK_MEVZUATI_TUMU.md:16147`: "ithal eşyasının FOB kıymetinin %10'unun navlun ve %3'ünün sigorta bedeli olarak...").
**DOĞRULAMA:** Ters kontrol: 100.000 × 1,03 + 3.000 = 106.000 TL.

---

### GM-2026-038 — KDV matrahı (GK + GV + EMY + tescil öncesi ardiye + satın alma komisyonu; ortak veri S37–S38)
**Soru özeti:** S37'deki ortak verilere göre (GK 106.000 TL, GV %10, EMY 10 USD/adet, ardiye 3.000 TL olup 1.000 TL'si tescil sonrası, satın alma komisyonu 1.000 USD, KDV dahil ekspertiz 2.000 TL, tescil sonrası fazla mesai 3.000 TL, 1 USD = 1 TL) eşyanın KDV matrahı kaç TL'dir?
**Şıklar:** A) 117.000 B) 120.600 C) 130.600 D) 131.900 E) 143.500 | **Resmî cevap:** B
**VERİLER:**
- Gümrük kıymeti (S37) = 106.000 TL
- GV (%10) = 10.600 TL
- EMY (100 adet × 10 USD × 1 TL) = 1.000 TL
- Tescil öncesi ardiye = 3.000 − 1.000 = 2.000 TL (**DAHİL**, KDVK 21/c)
- Satın alma komisyonu = 1.000 TL (**DAHİL**, KDVK 21/c — tescil öncesi yurt dışına ödenen ve KDV ile vergilendirilmemiş gider)
- KDV dahil ekspertiz (2.000 TL — zaten KDV ile vergilendirilmiş), tescil sonrası fazla mesai (3.000 TL) ve tescil sonrası ardiye (1.000 TL) → **HARİÇ**
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = **106.000 TL**.
2. Gümrük Vergisi = 106.000 × %10 = **10.600 TL**.
3. Ek Mali Yükümlülük = 100 × 10 × 1 = **1.000 TL**.
4. KDVK md. 21/c unsurları = 2.000 (tescil öncesi ardiye) + 1.000 (satın alma komisyonu) = **3.000 TL**.
5. KDV matrahı = 106.000 + 10.600 + 1.000 + 2.000 + 1.000 = **120.600 TL**.
**SONUÇ:** 120.600 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** 3065 s. KDVK md. 21/a-b-c.
**DOĞRULAMA:** Satın alma komisyonunun gümrük kıymetine girmeyip KDVK md. 21/c uyarınca KDV matrahına girdiği `2027gmnot/Hesaplamaçıkmış.md:3012` notuyla da doğrulanmaktadır.

---

### GM-2026-039 — Gümrük vergisi matrahı (CIF + ambalaj + TR'deki C firmasına lisans; ortak veri S39–S40)
**Soru özeti:** Türkiye'deki A, Almanya'daki B'den 1.000 adet lisanslı okul çantasını adet başına CIF 20 USD'den almıştır. Ayrıca adet başına 1 USD ambalaj bedeli, kendi hesabına 3.000 USD pazarlama masrafı ve satış sözleşmesi koşulları gereğince ticari marka için Türkiye'de yerleşik C firmasına 10.000 USD lisans ücreti ödemiştir. GV %10, KDV %10, 1 USD = 1 TL. Gümrük vergisi matrahı kaç TL'dir?
**Şıklar:** A) 20.000 B) 21.000 C) 24.000 D) 31.000 E) 34.000 | **Resmî cevap:** D
**VERİLER:**
- CIF = 1.000 × 20 × 1 = 20.000 TL (**DAHİL**)
- Ambalaj bedeli = 1.000 × 1 × 1 = 1.000 TL (**DAHİL**, GK 27/1-a-iii)
- Ticari marka lisans ücreti (TR'deki C firmasına, satış koşulu) = 10.000 TL (**DAHİL**, GK 27/1-c, GY 56/3 ve 56/6)
- Kendi hesabına pazarlama masrafı = 3.000 TL (**HARİÇ**, GY 43)
**ADIM ADIM ÇÖZÜM:**
1. CIF bedel = 1.000 × 20 = **20.000 TL**.
2. Ambalaj bedeli = 1.000 × 1 = **+1.000 TL**.
3. Satış koşulu marka lisans ücreti = **+10.000 TL** (GY md. 56/6: royalti/lisans ücretini alacak olan kişinin yerleşik olduğu ülke dikkate alınmaz — Türkiye'de yerleşik C firmasına ödense bile kıymete girer).
4. Kendi hesabına pazarlama masrafı (3.000 TL) kıymete eklenmez.
5. Gümrük vergisi matrahı = 20.000 + 1.000 + 10.000 = **31.000 TL**.
**SONUÇ:** 31.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 27/1-a-iii, 27/1-c; GY md. 43, 56/3, 56/6 (`2027gmnot/GUMRUK_MEVZUATI_TUMU.md:16241`).
**DOĞRULAMA:** Çeldiriciler: B (21.000 = lisans hariç), E (34.000 = pazarlama dahil).

---

### GM-2026-040 — KDV ve gümrüklenmiş değer (ortak veri S39–S40)
**Soru özeti:** S39'daki ortak verilere göre (GV matrahı 31.000 TL, GV %10, KDV %10) ödenecek KDV ve gümrüklenmiş değer sırasıyla kaç TL'dir?
**Şıklar:** A) 2.200 / 24.200 B) 2.310 / 25.410 C) 2.640 / 29.040 D) 3.410 / 37.510 E) 3.740 / 40.140 | **Resmî cevap:** D
**VERİLER:**
- Gümrük kıymeti (S39) = 31.000 TL
- GV = %10, KDV = %10
**ADIM ADIM ÇÖZÜM:**
1. Gümrük Vergisi = 31.000 × %10 = **3.100 TL**.
2. KDV matrahı = 31.000 + 3.100 = **34.100 TL**.
3. KDV = 34.100 × %10 = **3.410 TL**.
4. Gümrüklenmiş değer = 31.000 (GK) + 3.100 (GV) + 3.410 (KDV) = **37.510 TL**.
**SONUÇ:** 3.410 / 37.510 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 3065 s. KDVK md. 21/a-b; 5607 s. Kaçakçılıkla Mücadele Kanunu md. 2/1-a (gümrüklenmiş değer = CIF/gümrük kıymeti + gümrük vergileri toplamı).
**DOĞRULAMA:** Kısa yol: Gümrüklenmiş değer = 31.000 × 1,10 × 1,10 = 31.000 × 1,21 = 37.510 TL; KDV = 31.000 × 1,10 × 0,10 = 3.410 TL.

---

### GM-2026-041 — Gümrük kıymeti (FOB + lisans + bedelsiz malzeme + nakliye + sigorta)
**Soru özeti:** A firması ABD'deki B'den tanesi FOB 10 USD'den 1.000 adet oyuncak araba ithal etmektedir. Satış koşullarına göre adet başına 1 USD lisans ücreti ödenecektir. A kendi adına 1.000 USD reklam ödemiş, üretimde kullanılacak 2.000 USD malzemeyi Kanada'dan alıp bedelsiz B'ye göndermiştir. Nakliye 2.000 USD, sigorta 500 USD'dir. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 12.500 B) 13.500 C) 14.500 D) 15.500 E) 16.500 | **Resmî cevap:** D
**VERİLER:**
- FOB = 1.000 × 10 = 10.000 USD (**DAHİL**)
- Satış koşulu lisans = 1.000 × 1 = 1.000 USD (**DAHİL**, GK 27/1-c)
- Kendi adına reklam = 1.000 USD (**HARİÇ**, GY 43)
- Kanada'dan bedelsiz gönderilen malzeme = 2.000 USD (**DAHİL**, GK 27/1-b-i)
- Nakliye = 2.000 USD, Sigorta = 500 USD (**DAHİL**, GK 27/1-e)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = 10.000 (FOB) + 1.000 (lisans) + 2.000 (bedelsiz malzeme) + 2.000 (nakliye) + 500 (sigorta) = **15.500 USD**.
2. Alıcının kendi hesabına yaptığı reklam ödemesi (1.000 USD) kıymete eklenmez.
**SONUÇ:** 15.500 USD → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 27/1-b-i (alıcı tarafından bedelsiz sağlanan malzeme/aksam), GK md. 27/1-c, GK md. 27/1-e; GY md. 43.
**DOĞRULAMA:** Çeldiriciler: E (16.500 = reklam dahil), C (14.500 = lisans hariç), B (13.500 = malzeme hariç).

---

### GM-2026-042 — Gümrük kıymeti (kalıp + navlun/sigorta + alıcının üstlendiği ihracat vergileri)
**Soru özeti:** Satış bedeli FOB 10.000 $; alıcı M tarafından üstlenilen kalıp bedeli 2.000 $; satıcı X tarafından üstlenilen ambalaj bedeli 500 $; Türkiye'deki ithalat vergileri (M) 3.000 $; giriş limanına kadar navlun ve sigorta 1.500 $; A ülkesindeki ihracat vergileri (M üstlenmiş) 400 $. Gümrük kıymeti kaç USD'dir?
**Şıklar:** A) 11.500 B) 13.500 C) 13.900 D) 14.000 E) 17.400 | **Resmî cevap:** C
**VERİLER:**
- FOB satış bedeli = 10.000 $ (**DAHİL**)
- Alıcı M'nin üstlendiği kalıp = 2.000 $ (**DAHİL**, GK 27/1-b-ii)
- Satıcı X'in üstlendiği ambalaj = 500 $ (**HARİÇ** — satıcı tarafından üstlenildiğinden zaten FOB fiyatın içindedir, GK 27/1-a yalnızca alıcının üstlendiği ek bedelleri ilave eder)
- Türkiye'deki ithalat vergileri (M) = 3.000 $ (**HARİÇ**, GK 28/f)
- Giriş limanına kadar navlun ve sigorta = 1.500 $ (**DAHİL**, GK 27/1-e)
- A ülkesindeki ihracat vergileri (M üstlenmiş) = 400 $ (**DAHİL**, GK 24/3-a — eşyanın ihraç edilebilmesi için alıcının üstlendiği zorunlu ödeme)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük kıymeti = 10.000 (FOB) + 2.000 (kalıp) + 1.500 (navlun + sigorta) + 400 (alıcının üstlendiği ihracat vergisi) = **13.900 USD**.
**SONUÇ:** 13.900 USD → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 24/3-a, GK md. 27/1-a, 27/1-b-ii, 27/1-e, GK md. 28/f.
**DOĞRULAMA:** Çeldiriciler: B (13.500 = ihracat vergisi hariç), D (14.000 = ihracat vergisi hariç + satıcı ambalajı 500 $ eklenirse), E (17.400 = tüm kalemler).

---

### GM-2026-043 — ÖTV (I) sayılı liste ithalinde KDV ve toplam vergi (YENİ KDVK 21/ç DOĞRULAMASI)
**Soru özeti:** ÖTV (I) sayılı liste (A) cetvelinde yer alan, toplam CIF 20.000 TL ve 2.000 litre eşyanın litre başına ÖTV'si 20 TL, GV %20, KDV %20'dir. Serbest dolaşıma giriş beyannamesi kapsamında gümrük idaresince tahsil edilecek KDV ve toplam vergi sırasıyla kaç TL'dir?
**Şıklar:** A) 4.800 / 8.800 B) 5.800 / 10.900 C) 10.700 / 14.600 D) 12.800 / 16.800 E) 14.500 / 20.200 | **Resmî cevap:** D
**VERİLER:**
- CIF kıymet = 20.000 TL
- Miktar = 2.000 litre; ÖTV (I)-(A) = 20 TL/litre
- GV = %20, KDV = %20
**ADIM ADIM ÇÖZÜM:**
1. Gümrük Vergisi = 20.000 × %20 = **4.000 TL** (gümrükçe tahsil edilir).
2. ÖTV (I)-(A) = 2.000 litre × 20 TL/litre = **40.000 TL** (ÖTVK md. 16/4 gereği gümrükte **teminata bağlanır**, nakden tahsil edilmez).
3. **KDV Matrahı (3065 s. KDVK md. 21/ç — 24.07.2025 tarihli 7555 s.K. hükmü):**
   - KDV Matrahı = 20.000 (CIF) + 4.000 (GV) + **40.000 (teminata bağlanan ÖTV)** = **64.000 TL**.
4. KDV = 64.000 × %20 = **12.800 TL** (gümrükçe tahsil edilir).
5. Gümrük idaresince tahsil edilecek toplam vergi = 4.000 (GV) + 12.800 (KDV) = **16.800 TL**.
6. Sırasıyla (KDV / toplam vergi) = **12.800 / 16.800 TL**.
**SONUÇ:** 12.800 / 16.800 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4760 s. ÖTVK md. 16/4; 3065 s. KDVK md. 21/a, 21/b ve **21/ç** (`2027gmnot/SAİR MEVZUAT KİTABI.md:8109-8111`).
**DOĞRULAMA — GM-2025-015 İLE DOĞRUDAN KARŞILAŞTIRMA:**
- **GM-2026-043** sorusunda **YENİ KDVK md. 21/ç** kuralı (teminata bağlanan 40.000 TL ÖTV(I)'in KDV matrahına eklenmesi) tam olarak uygulanmış ve resmî cevap **D (12.800 / 16.800)** olarak belirlenmiştir.
- Eski kurala (teminata bağlanan ÖTV'nin KDV matrahına dahil edilmemesi) göre hesaplanan sonuç: KDV = (20.000 + 4.000) × %20 = 4.800 TL, Toplam = 4.000 + 4.800 = 8.800 TL olup **A şıkkına (4.800 / 8.800)** özellikle çeldirici olarak konulmuştur!
- Bu durum, **GM-2025-015** sorusunun sınav tarihinde (30.11.2025) yürürlükte olan KDVK md. 21/ç hükmü gözden kaçırılarak eski kurala göre (3.200 TL) hazırlandığını ve doğru sonucun (6.200 TL) şıklarda yer almadığını ikinci kez kesin olarak kanıtlamaktadır.

---

### GM-2026-044 — Sonradan kontrolde GTİP farkından doğan İGV + KDV farkı ve GK 234/1-a cezası
**Soru özeti:** Sonradan kontrolde X GTİP'inde (%20 İGV, %20 KDV) beyan edilen 100.000 TL kıymetli eşyanın Y GTİP'inde (%25 İGV, %20 KDV) sınıflandırılması gerektiği tespit edilmiştir (her ikisinde GV %0). Tebliğ edilecek ceza toplamı kaç TL'dir?
**Şıklar:** A) 6.000 B) 12.000 C) 15.000 D) 18.000 E) 24.000 | **Resmî cevap:** D
**VERİLER:**
- Gümrük kıymeti = 100.000 TL; GV = %0; KDV = %20
- X GTİP (beyan): İGV %20
- Y GTİP (tespit): İGV %25
**ADIM ADIM ÇÖZÜM:**
1. Beyana göre (X GTİP):
   - İGV = 100.000 × %20 = **20.000 TL**
   - KDV = (100.000 + 20.000) × %20 = **24.000 TL**
   - Beyan toplam vergi = **44.000 TL**.
2. Olması gereken (Y GTİP):
   - İGV = 100.000 × %25 = **25.000 TL**
   - KDV = (100.000 + 25.000) × %20 = **25.000 TL**
   - Olması gereken toplam vergi = **50.000 TL**.
3. Vergi farkı ve %5 eşiği (GK md. 234/1-a):
   - İGV farkı = 5.000 TL; KDV farkı = 1.000 TL; Toplam vergi farkı = **6.000 TL**.
   - Fark oranı = 6.000 / 44.000 = **%13,64 > %5** (ceza eşiği aşılmıştır).
4. Para cezası (GK md. 234/1-a & KDVK md. 51) = 6.000 × 3 = **18.000 TL**.
**SONUÇ:** 18.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 234/1-a (tarife unsuru aykırılığında %5'i aşan vergi farkının 3 katı para cezası); 3065 s. KDVK md. 51; 3351 s. İGV Kararı (İGV hakkında GV usul ve hükümleri uygulanır).
**DOĞRULAMA:** Kısa yol: İGV farkı = 5.000 TL → KDV etkisi = 5.000 × 0,20 = 1.000 TL → Toplam fark = 6.000 TL → Ceza = 6.000 × 3 = 18.000 TL. Çeldiriciler: C (15.000 = yalnız İGV farkı × 3), E (24.000 = ek tahakkuk + ceza).

---

### GM-2026-045 — Kendiliğinden bildirimde (GK 234/3) eksik kıymet beyanı vergisi ve cezası
**Soru özeti:** A firması 4.000.000 TL makine ithal etmiş; beyan edilmediği anlaşılan 500.000 TL ödeme gümrük idaresince tespitinden önce firma tarafından bildirilmiştir. GV %6, İGV %20, KDV %20'dir. Tahsil edilecek vergi ve ceza kaç TL'dir?
**Şıklar:** A) 230.000 / 76.800 B) 230.000 / 115.200 C) 256.000 / 76.800 D) 256.000 / 115.200 E) 256.000 / 768.000 | **Resmî cevap:** C
**VERİLER:**
- Beyan edilmeyen kıymet farkı = 500.000 TL (idarece tespitten önce bildirim → GK 234/3)
- GV = %6, İGV = %20, KDV = %20
**ADIM ADIM ÇÖZÜM:**
1. Ek GV = 500.000 × %6 = **30.000 TL**.
2. Ek İGV = 500.000 × %20 = **100.000 TL**.
3. Ek KDV matrahı = 500.000 + 30.000 + 100.000 = **630.000 TL**.
4. Ek KDV = 630.000 × %20 = **126.000 TL**.
5. Toplam tahsil edilecek ek vergi = 30.000 + 100.000 + 126.000 = **256.000 TL**.
6. Normal ceza (GK md. 234/1-b) = 256.000 × 3 = **768.000 TL**.
7. Kendiliğinden bildirim cezası (GK md. 234/3 — %10) = 768.000 × %10 = **76.800 TL**.
**SONUÇ:** 256.000 / 76.800 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 234/1-b, GK md. 234/3 (`2027gmnot/GUMRUK_MEVZUATI_TUMU.md:39413`: "gümrük idaresince tespit edilmesinden önce beyan sahibince bildirilmesi durumunda söz konusu cezalar yüzde on nisbetinde uygulanır."); KDVK md. 21/a-b, md. 51.
**DOĞRULAMA:** Ters kontrol: 500.000 × (0,06 + 0,20 + 1,26 × 0,20) = 500.000 × 0,512 = 256.000 TL; 256.000 × 0,30 = 76.800 TL. Çeldiriciler: D (eski %15 oranı → 115.200), E (indirimsiz 3 kat → 768.000), A (KDV'yi yalnız 500.000 üzerinden alan 230.000).

---

### GM-2026-046 — Eksik kıymet beyanı cezası (nispi GV + maktu EMY + KDV)
**Soru özeti:** Birim kıymeti 5 $ beyan edilen 200 adet kameranın gerçek birim kıymetinin 20 $ olduğu anlaşılmıştır. %15 GV, adet başına 2 $ EMY, %10 KDV uygulanmaktadır (1 USD = 1 TL). Eksik kıymet beyanına ilişkin ceza tutarı kaç TL'dir?
**Şıklar:** A) 2.100 B) 2.265 C) 2.310 D) 2.385 E) 2.400 | **Resmî cevap:** D
**VERİLER:**
- Adet = 200; Beyan birim kıymeti = 5 $; Gerçek birim kıymeti = 20 $; Kur: 1 USD = 1 TL
- GV = %15 (nispi); EMY = 2 $/adet (maktu — kıymet değişiminden etkilenmez!); KDV = %10
**ADIM ADIM ÇÖZÜM:**
1. Beyana göre (kıymet = 200 × 5 = 1.000 TL):
   - GV = 1.000 × %15 = **150 TL**
   - EMY = 200 × 2 = **400 TL**
   - KDV = (1.000 + 150 + 400) × %10 = 1.550 × %10 = **155 TL**
   - Toplam beyan vergisi = 150 + 400 + 155 = **705 TL**.
2. Gerçek kıymete göre (kıymet = 200 × 20 = 4.000 TL):
   - GV = 4.000 × %15 = **600 TL**
   - EMY = 200 × 2 = **400 TL** (maktu olduğundan değişmez!)
   - KDV = (4.000 + 600 + 400) × %10 = 5.000 × %10 = **500 TL**
   - Toplam gerçek vergi = 600 + 400 + 500 = **1.500 TL**.
3. Vergi farkları:
   - GV farkı = 600 − 150 = **450 TL**
   - EMY farkı = 400 − 400 = **0 TL**
   - KDV farkı = 500 − 155 = **345 TL**
   - Toplam vergi farkı = 1.500 − 705 = **795 TL**.
4. GK md. 234/1-b para cezası = 795 × 3 = **2.385 TL**.
**SONUÇ:** 2.385 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 4458 s. GK md. 234/1-b; 3065 s. KDVK md. 21/a-b, md. 51.
**DOĞRULAMA:** Fark üzerinden doğrudan kontrol: Kıymet farkı = 3.000 TL; GV farkı = 3.000 × 0,15 = 450 TL; EMY maktu (fark 0); KDV farkı = (3.000 + 450) × 0,10 = 345 TL; Toplam vergi farkı = 795 TL; Ceza = 795 × 3 = 2.385 TL.

---

## GMY 2021–2026 (Aritmetik Hesap Soruları)

### GMY-2022-087 — Ek tahakkuk (ilave gümrük vergisi) müteselsil sorumluluk ödeme paylaşımı
**Soru özeti:** Ek Tahakkuk Kararı sonucu ödenmesi gereken 11.500 TL tutarındaki ilave gümrük vergisinin ödenmesinden, hesabına beyanda bulunulan X kişisi ile birlikte gümrük müşaviri de müştereken ve müteselsilen sorumludur. Ödemeye ilişkin verilen dört önermeden (I: X 10.000 TL + GM 1.500 TL öderse kapanır; II: hem X hem GM 11.500 TL ayrı ayrı ödemek zorundadır; III: yalnız X'in 11.500 TL ödemesi yeterlidir; IV: yalnız GM'nin 11.500 TL ödemesiyle kapanır) hangisi/hangilerinin yanlış olduğu sorulmaktadır.
**Şıklar:** A) Yalnız I  B) Yalnız II  C) I ve II  D) I, II ve IV  E) II, III ve IV | **Resmî cevap:** B
**VERİLER:**
- Ek tahakkuk tutarı (ilave gümrük vergisi): 11.500 TL
- Sorumluluk türü: Müştereken ve müteselsilen sorumluluk (X kişisi + gümrük müşaviri)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük vergisi (ilave gümrük vergisi) alacağında müşterek ve müteselsil sorumluluk gereği borç **tek bir 11.500 TL'lik borçtur**; yükümlülerden biri veya birlikte toplam 11.500 TL ödediğinde diğer yükümlüler bakımından da yükümlülük sona erer.
2. Önermelerin sayısal kontrolü:
   - I: 10.000 + 1.500 = **11.500 TL** → Ek Tahakkuk Kararı kapanır (**Doğru**).
   - II: 11.500 + 11.500 = **23.000 TL** → Her ikisinin ayrı ayrı tam tutar ödeme zorunluluğu yoktur (**Yanlış**).
   - III: 11.500 + 0 = **11.500 TL** → Yeterlidir (**Doğru**).
   - IV: 0 + 11.500 = **11.500 TL** → Karar kapanır (**Doğru**).
3. Yanlış olan önerme: **Yalnız II**.
**SONUÇ:** Yalnız II → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 181/2 (dolaylı temsilde temsilcinin bildiği/bilmesi gerektiği hallerde yükümlülüğü); GK md. 192 (`GUMRUK_MEVZUATI_TUMU.md:38147`: *"Aynı gümrük vergilerinin ödenmesinden birden çok yükümlünün sorumlu olduğu hallerde, bunlar söz konusu vergilerin ödenmesinden müştereken ve müteselsilen sorumludurlar."*); Gümrük Genel Tebliği (Tahsilat İşlemleri) (Seri No: 2) md. 5/4 (`GUMRUK_MEVZUATI_TUMU.md:38411`: *"Gelir eksiğinin yükümlülerden biri tarafından ödenmesi halinde, diğer yükümlüler açısından da yükümlülük sona erer."*).
**DOĞRULAMA:** `GMY-2024-085` (idari para cezası / iştirak) sorusuyla karşılaştırmalı olarak doğrulanmıştır: vergi aslında tek borç (11.500 TL), iştirak halinde kesilen idari para cezasında ayrı ayrı ödeme (25.000 + 25.000 = 50.000 TL) kuralı geçerlidir.

---

### GMY-2023-045 — İthal eşyasında gümrüklenmiş değer hesabı
**Soru özeti:** Yükümlü tarafından yapılan bir ithalatta, eşyanın toplam CIF kıymeti 50.000 TL, gümrük vergileri toplamı ise 5.000 TL olduğuna göre, bu eşyaya ilişkin gümrüklenmiş değerin kaç TL olduğu sorulmaktadır.
**Şıklar:** A) 25.000  B) 45.000  C) 50.000  D) 55.000  E) 66.000 | **Resmî cevap:** D
**VERİLER:**
- İthal eşyası CIF kıymeti: 50.000 TL
- Gümrük vergileri toplamı: 5.000 TL
**ADIM ADIM ÇÖZÜM:**
1. İthal eşyası için gümrüklenmiş değer = CIF kıymet + Gümrük vergileri toplamı.
2. Gümrüklenmiş değer = 50.000 + 5.000 = **55.000 TL**.
**SONUÇ:** 55.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** GK md. 3/26 (`GUMRUK_MEVZUATI_TUMU.md:1301`: *"Gümrüklenmiş değer deyimi, Uluslararası Kıymet Sözleşmesine göre belirlenecek; ithal eşyası için eşyanın CIF kıymeti ile gümrük vergileri toplamını, ihraç eşyası için FOB kıymeti ile gümrük vergileri toplamını ifade eder."*) ve 5607 s. Kaçakçılıkla Mücadele Kanunu md. 2/1-b (`kaçakçılık.md:16`).
**DOĞRULAMA:** Ters kontrol: 55.000 − 5.000 = 50.000 TL (CIF). Çeldiriciler: yalnız CIF (50.000 → C), hatalı çıkarma 50.000 − 5.000 (45.000 → B).

---

### GMY-2024-026 — İlişkili kişiler satışında ilişkinin beyan edilmemesi usulsüzlük cezası (2024)
**Soru özeti:** Vergi kaybı doğurmamasına karşın, 4458 sayılı Gümrük Kanununun 24 üncü maddesine göre birbirleriyle ilişkisi bulunan kişiler arasında bir satış işlemi olması ve bu ilişkinin beyan edilmemesi halinde uygulanacak usulsüzlük cezası tutarının 2024 yılı itibarıyla kaç TL olduğu sorulmaktadır.
**Şıklar:** A) 828  B) 1.656  C) 3.312  D) 4.968  E) 6.624 | **Resmî cevap:** B
**VERİLER:**
- 2024 yılı GK md. 241/1 usulsüzlük cezası (1 kat): **828 TL** (2023 yılı tutarı 523 TL × 1,5846 [2023 YDO %58,46] = 828,74 TL → GK md. 241/2 gereği 1 TL altı küsurat dikkate alınmaz = 828 TL)
- İhlal fiili: Vergi kaybı doğmasa da GK md. 24 kapsamındaki alıcı-satıcı ilişkisinin beyan edilmemesi → GK md. 241/3-b uyarınca **2 kat**
**ADIM ADIM ÇÖZÜM:**
1. GK md. 241/3-b uyarınca uygulanacak kat sayısı = **2**.
2. 2024 yılı ceza tutarı = 828 × 2 = **1.656 TL**.
**SONUÇ:** 1.656 TL → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** GK md. 241/1–2 (yeniden değerleme ile yıllık tutar, küsuratın dikkate alınmaması) ve GK md. 241/3-b (`GUMRUK_MEVZUATI_TUMU.md:39579-39583`: *"Usulsüzlük cezası aşağıdaki hallerde 1 inci fıkrada belirtilen miktarın iki katı olarak uygulanır: ... b) Vergi kaybı doğurmamasına karşın, [24 üncü] maddeye göre birbirleriyle ilişkisi bulunan kişiler arasında bir satış işlemi olması ve bu ilişkinin beyan edilmemesi"*).
**DOĞRULAMA:** Şıkların tamamı 2024 yılı taban tutarı 828 TL'nin GK md. 241 fıkralarındaki kat merdivenidir: A = 1×828 (828), B = 2×828 (1.656), C = 4×828 (3.312), D = 6×828 (4.968), E = 8×828 (6.624).

---

### GMY-2024-085 — Firmaya ve gümrük müşavirine tebliğ edilen idari para cezasının ödenmesi (iştirak)
**Soru özeti:** 25.000 TL tutarındaki idari para cezası hem X firmasına hem de gümrük müşavirine tebliğ edilmiştir. Ödemeye ilişkin beş önermeden (I: yalnızca X firmasının 25.000 TL ödemesi yeterlidir; II: öncelikle GM'nin 25.000 TL ödemesi gerekir; III: hem GM'nin hem X firmasının ayrı ayrı 25.000 TL ödemesi gerekir; IV: X 12.500 TL ve GM 12.500 TL öderse kapanır; V: X'in 50.000 TL ödemesi gerekir) hangisinin/hangilerinin doğru olduğu sorulmaktadır.
**Şıklar:** A) Yalnız I  B) Yalnız III  C) Yalnız V  D) I ve IV  E) I, II ve IV | **Resmî cevap:** B
**VERİLER:**
- Tebliğ edilen idari para cezası tutarı: 25.000 TL
- Tebliğ edilen muhataplar: X firması (ithalatçı) ve gümrük müşaviri (dolaylı temsilci)
**ADIM ADIM ÇÖZÜM:**
1. Gümrük vergisi aslından (`GMY-2022-087`) farklı olarak, idari para cezalarında cezaların şahsiliği ve 5326 s. Kabahatler Kanunu md. 14/1 "iştirak" rejimi geçerlidir.
2. Hem firmaya hem de gümrük müşavirine idari para cezası tebliğ edilmesi, dolaylı temsilcinin kabahat fiiline kasten iştirak ettiğinin tespiti halinde söz konusu olur; bu durumda her bir faile **ayrı ayrı** idari para cezası uygulanır ve her biri kendi adına tebliğ edilen **25.000 TL**'yi ayrı ayrı öder (toplam tahsilat: 2 × 25.000 = **50.000 TL**).
3. Önerme kontrolü:
   - I: Yalnızca X'in 25.000 TL ödemesi (GM'nin borcunu kapatmaz) → **Yanlış**.
   - II: Öncelik sırası yoktur → **Yanlış**.
   - III: Hem GM 25.000 TL hem X firması 25.000 TL ayrı ayrı öder → **Doğru**.
   - IV: 12.500 + 12.500 = 25.000 TL paylaşımı tek borç/müteselsil rejimine aittir, iştirak cezalarında geçersizdir → **Yanlış**.
   - V: X tek başına 50.000 TL ödemez → **Yanlış**.
4. Doğru önerme: **Yalnız III**.
**SONUÇ:** Yalnız III → şık B | Resmî: B | **Durum: TAMAM**
**DAYANAK:** 5326 s. Kabahatler Kanunu md. 14/1 ve Gümrük Genel Tebliği (Tahsilat İşlemleri) (Seri No: 2) md. 8/1–3 (`GUMRUK_MEVZUATI_TUMU.md:38461-38465`: *"MADDE 8 - (1) 30/3/2005 tarihli ve 5326 sayılı Kabahatler Kanununun [14 üncü] maddesinin birinci fıkrası kapsamında iştirak hükümlerinin uygulanabilmesi için, para cezasına konu kabahat fiilinin kasıtla yani bilerek ve istenilerek işlenmiş olması gerekir. (2) İştirak halinin varlığı tespit edildiğinde, para cezaları ilgililere ayrı ayrı uygulanır ve tebliğ edilir."*).
**DOĞRULAMA:** `GMY-2022-087` (ek tahakkukta tek ödeme = 11.500 TL) ile `GMY-2024-085` (idari para cezasında ayrı ayrı ödeme = 25.000 + 25.000 TL) ikili karşıt kurgusu mevzuatla tam uyumludur.
**TARTIŞMA/ÇELİŞKİ:** Soruda sıkça karıştırılan **GK md. 229/2** (`GUMRUK_MEVZUATI_TUMU.md:1449`: *"işlemi yapan kişi ile birlikte tüzel kişilik de gümrük idaresince alınan vergiler ve verilen para cezaları yönünden müteselsilen sorumludur"*) ve Tahsilat Tebliği md. 7/3 (`GUMRUK_MEVZUATI_TUMU.md:38457`), **gümrük müşaviri ile bağlı bulunduğu müşavirlik şirketi (tüzel kişilik)** arasındaki müteselsil sorumluluğu düzenler; **ithalatçı X firması ile gümrük müşaviri** arasında idari para cezası yönünden müteselsil sorumluluk değil, Tahsilat Tebliği md. 8/2 uyarınca iştirak halinde ayrı ayrı cezalandırma uygulanır. Vergi aslındaki gibi müteselsil tek borç (25.000 TL) varsayımı yapılsaydı alternatif olarak `I ve IV` (şık D) çıkardı; ancak mevzuat resmî cevap olan **B (Yalnız III)** şıkkını doğrulamaktadır.

---

### GMY-2025-024 — Kamu idaresi ithalatında noksan KDV ve kendiliğinden bildirim cezası (2025)
**Soru özeti:** 2025 yılında Maden ve Petrol İşleri Genel Müdürlüğünce serbest dolaşıma giriş rejimi kapsamında yapılan bir ithalatta, yükümlüce yapılan incelemede döviz cinsinin yanlış beyan edilmesi nedeniyle 1.000 TL noksan KDV ödendiği tespit edilmiş ve gümrük idaresince tespit yapılmadan önce idareye başvurulmuştur. Eşya diğer gümrük vergilerinden muaftır. Uygulanacak ceza miktarının kaç TL olduğu sorulmaktadır.
**Şıklar:** A) 0  B) 300  C) 500  D) 1.191  E) 3.000 | **Resmî cevap:** D
**VERİLER:**
- İthalatçı: Maden ve Petrol İşleri Genel Müdürlüğü (5018 s.K. ekli II sayılı cetvelde yer alan özel bütçeli idare → **genel yönetim kapsamındaki kamu idaresi**)
- Rejim: Serbest dolaşıma giriş rejimi
- Noksan ödenen vergi: 1.000 TL KDV (diğer gümrük vergilerinden muaf)
- Bildirim zamanı: Gümrük idaresinin tespitinden önce (kendiliğinden bildirim)
- Yıl: 2025 (2025 yılı GK md. 241/1 tutarı: 828 × 1,4393 [2024 YDO %43,93] = 1.191,74 → **1.191 TL**)
**ADIM ADIM ÇÖZÜM:**
1. **KDVK md. 51** uyarınca ithalde matrah farklarından doğan noksan KDV için GK md. 234 esaslarına göre ceza uygulanır.
2. **Asıl kanuni dayanak — GK md. 234/4 (Genel yönetim kapsamındaki kamu idareleri):** Maden ve Petrol İşleri Genel Müdürlüğü, 5018 s.K. uyarınca genel yönetim kapsamındaki kamu idaresi olduğundan GK md. 234/1–3'teki vergi katı ve %10 kendiliğinden bildirim cezaları **uygulanmaz**; bunun yerine doğrudan **GK md. 241/1** usulsüzlük cezası uygulanır.
3. 2025 yılı GK md. 241/1 tutarı: 828 × 1,4393 = 1.191,74 → küsurat atılarak **1.191 TL**.
4. **Çapraz doğrulama — GK md. 234/6 (Alt sınır kuralı):** İthalatçı özel sektör yükümlüsü olsaydı dahi:
   - GK md. 234/1-b tam ceza: 1.000 × 3 = 3.000 TL
   - GK md. 234/3 kendiliğinden bildirim (%10): 3.000 × %10 = 300 TL
   - **GK md. 234/6** ("Bir ila üçüncü fıkralara göre verilen cezalar 241 inci maddenin birinci fıkrasında belirtilen miktardan az olamaz"): max(300, 1.191) = **1.191 TL**.
**SONUÇ:** 1.191 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** KDVK md. 51 (`SAİR MEVZUAT KİTABI.md:8390-8393`: *"Mükelleflerin İTHALDE beyan ettikleri MATRAHLA ... BULDUKLARI MATRAHLAR ÜZERİNDEN hesaplanan vergi farkları hakkında Gümrük Kanunu uyarınca GÜMRÜK VERGİSİNDEKİ ESASLAR DAİRESİNDE ceza uygulanır."*), GK md. 234/4 (`GUMRUK_MEVZUATI_TUMU.md:39417`: *"4. Genel yönetim kapsamındaki kamu [idareleri] için yukarıda belirtilen cezalara ilişkin hükümler uygulanmaz. Bu gibi hallerde, [241 inci] maddenin birinci fıkra hükmüne göre işlem yapılır."*), GK md. 234/6 (`GUMRUK_MEVZUATI_TUMU.md:39421`: *"6. Bir ila üçüncü fıkralara göre verilen cezalar 241 inci maddenin [birinci] fıkrasında belirtilen miktardan az olamaz."*), GK md. 241/1–2.
**DOĞRULAMA:** Her iki kanuni yol (hem 234/4 kamu idaresi özel hükmü hem de özel sektör varsayımı altında 234/3 + 234/6 alt sınırı) aynı **1.191 TL (şık D)** sonucunu verir. Çeldiriciler: 3.000 TL (234/1-b tam 3 kat → E), 500 TL (234/1-c yarısı → C), 300 TL (234/3 %10 alt sınır ihmal edilirse → B), 0 TL (ceza yok → A).
**TARTIŞMA/ÇELİŞKİ:** `sorular_master.tsv`'deki kısa açıklama ceza türünü yalnızca "kendiliğinden başvuru → 241/1" diye özetlemiştir; oysa özel sektör yükümlüsü kendiliğinden başvurduğunda kural doğrudan 241/1 değil **GK md. 234/3 (%10)** olup, yalnızca sonuç 241/1'den düşük kalırsa **GK md. 234/6** alt sınırı devreye girer. Bu soruda doğrudan 241/1'e gidilmesinin birincil sebebi yükümlünün **Maden ve Petrol İşleri Genel Müdürlüğü** (genel yönetim kapsamındaki kamu idaresi — **GK md. 234/4**) olması, ikincil çapraz sebebi ise 300 TL'nin 234/6 alt sınırının altında kalmasıdır. Resmî cevap (**D = 1.191 TL**) yürürlükteki mevzuatla tam uyumludur.

---

### GMY-2025-025 — Kullanılmış otomobilin bedelsiz ithalatında amortisman indirimi
**Soru özeti:** 2025 yılında yurt dışından kesin dönüş yapan Yükümlü (A), yurt dışında 2023 yılında kullanılmış olarak satın aldığı 2021 model otomobili bedelsiz ithalat kapsamında yurda ithal etmek istemektedir. Otomobilin 2023 yılına ait 10.000 TL tutarındaki faturasını gümrüğe ibraz etmiştir. Navlun ve sigorta giderleri ihmal edilerek aracın gümrük kıymetinin kaç TL olduğu sorulmaktadır.
**Şıklar:** A) 2.000  B) 6.000  C) 7.000  D) 8.000  E) 10.000 | **Resmî cevap:** D
**VERİLER:**
- Model yılı: 2021
- Satın alma (fatura) yılı: 2023 (kullanılmış olarak satın alınmış; model yılı ile fatura yılı farkı = 2 yıl > 1 yıl)
- İthal yılı: 2025
- İbraz edilen 2023 yılı fatura bedeli: 10.000 TL
- Navlun ve sigorta: İhmal edilmiştir.
**ADIM ADIM ÇÖZÜM:**
1. 2025/06 sayılı Genelge ve 15.02.2013/03051 sayılı Tasarruflu Yazı uyarınca, fatura tarihi model yılından 1 yıldan fazla sonra olan kullanılmış taşıtlarda (fatura 2023, model 2021):
   - **Fatura yılı (2023) için amortisman indirimi yapılmaz.**
   - Fatura yılından beyanname tescil/ithal yılına (2025) kadar geçen **her yıl için %10** amortisman indirimi uygulanır (2024 yılı için %10, 2025 yılı için %10).
2. Geçen yıl sayısı = 2025 − 2023 = **2 yıl**.
3. Toplam amortisman oranı = 2 × %10 = **%20**.
4. Amortisman tutarı = 10.000 × %20 = **2.000 TL**.
5. Gümrük kıymeti = 10.000 − 2.000 = **8.000 TL**.
**SONUÇ:** 8.000 TL → şık D | Resmî: D | **Durum: TAMAM**
**DAYANAK:** 2025/06 sayılı Genelge ve 15.02.2013/03051 sayılı Tasarruflu Yazı (`VERGI_HESAPLAMA_DERLEMESI.md:614-620` ve `5978-6009`: *"Model ve fatura yılı farklı (1 yıldan fazla) — Fatura yılından sonra amortisman yap, her yıl için %10 (6. yıl dahil)"*; *"FATURA YILI İÇİN AMORTİSMAN İNDİRİMİ YAPILMAYACAKTIR. FATURA YILINDAN, beyanname tescil tarihine kadarki süre için ise AMORTİSMAN DÜŞÜLECEKTİR."*).
**DOĞRULAMA:** `VERGI_HESAPLAMA_DERLEMESI.md:5988-6009`'daki emsal çözümlü örnekte (2018 model, 2020 faturalı 10.000 USD araç, 2023 ithalatı → 2020 hariç 2021–2023 için 3 × %10 = %30 → 7.000 USD) birebir aynı formül uygulanmaktadır. Çeldiricilerin tümü kuralın varyantlarıdır: A = 2.000 (yalnız amortisman tutarı), B = 6.000 (model yılı 2021'den 4×%10), C = 7.000 (fatura yılından ilk yıl %20 + ikinci yıl %10 = %30), E = 10.000 (amortismansız fatura bedeli).

---

### GMY-2025-026 — EXW ithalatta sınır öncesi nakliye ve sigorta giderleriyle gümrük kıymeti
**Soru özeti:** (A) firmasının İran'dan yaptığı ithalata ilişkin eşyanın fatura kıymeti EXW 5.000 TL'dir. Satıcının Urumiye-İran'daki tesislerinden ithalatçının Van'daki tesislerine taşınması için toplam 1.000 TL'ye anlaşılmış; nakliye faturasında kat edilen mesafe dikkate alınarak Türkiye sınırına kadar 500 TL, kalan kısım için 500 TL ücret alındığı belirtilmiştir. Nakliye sigortası poliçesinde ise bu taşımanın sigortalanması karşılığında 100 TL ücret alındığı yazılıdır. Eşyanın gümrük kıymetinin kaç TL olduğu sorulmaktadır.
**Şıklar:** A) 5.500  B) 5.550  C) 5.600  D) 6.050  E) 6.100 | **Resmî cevap:** C
**VERİLER:**
- Fatura kıymeti (EXW): 5.000 TL
- Toplam nakliye (Urumiye → Van): 1.000 TL (faturada ayrılmış: Türkiye sınırına kadar 500 TL, sınırdan sonra 500 TL)
- Nakliye sigortası poliçe tutarı: 100 TL (sınır öncesi / sınır sonrası ayrımı yapılmamış)
**ADIM ADIM ÇÖZÜM:**
1. **EXW fatura bedeli:** 5.000 TL (gümrük kıymetinin temeli, GK md. 24).
2. **Nakliye gideri:** GK md. 27/1-e, GK md. 28/1-a ve GY md. 51/6 uyarınca Türkiye'deki giriş yerine (sınıra) kadar olan **500 TL** gümrük kıymetine eklenir; sınırdan sonraki **500 TL** faturada mesafe oranıyla açıkça ayrıldığı için hariç tutulur.
3. **Sigorta gideri:** GK md. 28'in başlangıç hükmü uyarınca giriş yerinden sonraki giderlerin hariç tutulabilmesi *"ayırt edilebilmeleri koşuluyla"* mümkündür. Ayrıca **GY md. 51/6** mesafe oranına göre paylaştırma kuralını yalnızca **"nakliye giderleri"** için öngörmüş, sigorta giderleri için mesafe oranlaması düzenlememiştir. Sigorta poliçesinde sınır öncesi/sonrası ayrımı bulunmadığından **100 TL** sigorta giderinin tamamı gümrük kıymetine eklenir.
4. Gümrük kıymeti = 5.000 + 500 + 100 = **5.600 TL**.
**SONUÇ:** 5.600 TL → şık C | Resmî: C | **Durum: TAMAM**
**DAYANAK:** GK md. 27/1-e (`GUMRUK_MEVZUATI_TUMU.md:15907`: *"28 inci maddenin (a) bendi hükmü saklı kalmak üzere, ithal eşyası için Türkiye'deki giriş liman veya yerine kadar yapılan nakliye ve sigorta giderleri"*), GK md. 28/1-a (`GUMRUK_MEVZUATI_TUMU.md:15923-15925`: *"İthal eşyasının fiilen ödenen veya ödenecek fiyatından ayırt edilebilmeleri koşuluyla aşağıdaki giderler gümrük kıymetine dahil edilmez: a) Eşyanın, Türkiye Cumhuriyeti Gümrük Bölgesi ... giriş yerine varışından sonra yapılan nakliye ve sigorta giderleri"*), GY md. 51/6 (`GUMRUK_MEVZUATI_TUMU.md:16141`: *"eşyanın giriş liman veya yerinden sonraki bir noktaya aynı taşıma şekliyle taşındığı durumlarda, nakliye giderleri giriş liman veya yerinden önce ve sonra katedilen mesafenin oranlarına göre belirlenir."*).
**DOĞRULAMA:** Çeldirici matrisi (sınıra kadar / tüm nakliye × sigortasız / yarım sigorta / tam sigorta): 5.500 (A), 5.550 (B), 5.600 (C — doğru), 6.050 (D), 6.100 (E).
**TARTIŞMA/ÇELİŞKİ:** Alternatif olarak nakliyedeki mesafe oranı (%50) kıyasen sigortaya da uygulanırsa 5.000 + 500 + 50 = 5.550 TL (şık B) elde edilir; ancak GY md. 51/6'nın açık lafzı yalnızca *"nakliye giderleri"*ni mesafe oranına bağladığından ve GK md. 28 uyarınca poliçede ayrılmayan sigorta gideri düşülemeyeceğinden resmî cevap **C (5.600 TL)** mevzuatın lafzı ve gümrük uygulamasıyla uyumludur.

---

## Aritmetik Hesap Gerektirmeyen Adaylar (`HESAP_DEGIL` — Toplam 97 Soru)

Aşağıdaki sorular `sorular_master.tsv` taramasında sayısal veri veya oran/süre/kat içerdiği için incelenmiş, ancak salt mevzuat bilgisi ölçtükleri (aritmetik işlem gerektirmedikleri) için kapsam dışı bırakılmıştır:

| ID | Gerekçe |
|---|---|
| `GM-2021-018` | OKSB özel koşulu asgari işçi sayısı (30); salt mevzuat bilgisi, aritmetik yok |
| `GM-2021-022` | Geri gelen eşyada özel amaçlı kullanım vergi oranı kuralı; salt bilgi, aritmetik yok |
| `GM-2021-071` | Kısmi muafiyet suretiyle geçici ithalatta aylık %3 oranı; salt bilgi, aritmetik yok |
| `GM-2022-005` | KKDF kesintisinde esas alınacak kur türü (TCMB döviz alış kuru); salt bilgi, aritmetik yok |
| `GM-2022-050` | Altından mamul ziynet ve sikke altınlarda KDV özel matrah tanımı (KDVK md. 23/e); salt bilgi, aritmetik yok |
| `GM-2022-057` | ÖTV III (A) cetveli vergileme yöntemi tanımı (ÖTVK md. 11/5); salt bilgi, aritmetik yok |
| `GM-2023-035` | 2009/15481 Karar üzerine metinsel 'hangisi yanlıştır' sorusu (şıklar önerme cümlesi). D şıkkında 430 Avro yolcu muafiyeti düşülmeden 630 Avro'nun tamamına %30 (189 Avro) uygulanması kural hatasını (Karar md. 63/1; doğrusu (630-430)x%30=60 Avro) ölçer; not: 07.01.2026 CK değişikliğiyle AB dışı oran %60 olduğundan güncel mevzuatta E şıkkı (%30+%20) da çelişkilidir. |
| `GM-2023-052` | 2004/7668 sayılı Karar'a göre Borsa İstanbul'da işlem görecek standart işlenmemiş kıymetli maden ithalinde KKDF oranı (kesinti yapılmaz) salt oran bilgisi sorusudur; aritmetik hesap gerektirmez. |
| `GM-2024-093` | Serbest bölgeye HİR kapsamında gönderilip üçüncü ülke girdisi olmadan yalnızca işçilik gören eşyada vergilendirme kuralını (30 USD işçilik bedeli üzerinden sadece KDV) ölçen metinsel bilgi sorusu; aritmetik hesap gerektirmez. |
| `GM-2024-099` | 6183 sayılı Kanun ve Tahsilat İşlemleri Tebliği (Seri No:2) kapsamında 5 öncüllü önerme sorusu (I: süre 36 ay, II: yazılı talep, III: YGM raporu, V: re'sen tecil yok). Yalnız IV. öncülde 2024 tarihli 6183 md. 48/2 hükmüyle (130.000 - 50.000) / 2 = 40.000 TL teminat kontrolü yer alır (not: teminatsız tecil eşiğine ilişkin tutar 09.07.2025 sonrası güncellenmiştir). |
| `GM-2024-100` | 2024 Asgari Ücret Tarifesi İTH-13 hizmet kodu tavan tutarı (44.085 TL) salt ezber tutar bilgisidir; aritmetik hesap gerektirmez. |
| `GM-2025-086` | GKAİR'de değişmemiş veya ara aşamadaki üründe vergi hesaplama usulünü soran salt mevzuat bilgisi; sayısal veri ve aritmetik işlem yok |
| `GMY-2021-026` | GK'daki gümrük rejimi sayısı (8); salt bilgi |
| `GMY-2021-030` | Geri gelen eşya muafiyet süresi (3 yıl); salt bilgi |
| `GMY-2021-039` | İndirgeme yönteminde satış süresi (90 gün); salt bilgi |
| `GMY-2021-040` | Yolcu eşyası geçici depolama uzatma süresi (3 ay); salt bilgi |
| `GMY-2021-041` | Antrepoda GOİK beyannamesi işlem tamamlama süresi (30 gün); salt bilgi |
| `GMY-2021-050` | Yanlış rejim nedeniyle beyanname iptal talep süresi (3 ay); salt bilgi |
| `GMY-2021-053` | Kısmi muafiyetle geçici ithalatta aylık vergi oranı (%3); salt bilgi |
| `GMY-2021-082` | YYS kısmi teminat oranı (%10); salt bilgi |
| `GMY-2021-084` | Gümrük müşaviri bilgi değişikliği bildirim süresi (1 hafta); salt bilgi |
| `GMY-2021-086` | Asgari ücret tarifesi ihracat indirim oranı (%25); salt bilgi |
| `GMY-2021-100` | 5607 s.K. üç veya daha fazla kişiyle suçta artırım oranı (yarı); salt bilgi |
| `GMY-2022-022` | 5607 s.K. örgüt faaliyeti artırım oranı (2 kat); salt bilgi |
| `GMY-2022-030` | FSMH re'sen alıkoyma azami süresi (3 iş günü); salt bilgi |
| `GMY-2022-032` | Özet beyan sonrası GOİK süreleri (45/20 gün); salt bilgi |
| `GMY-2022-042` | GK 235/1-a ithali yasak eşya ceza katı (gümrüklenmiş değerin 4 katı); salt bilgi |
| `GMY-2022-064` | GM/GMY izin belgesinin tedbiren geçici alınma azami süresi (6 ay); salt bilgi |
| `GMY-2022-065` | 2022 yılı GK 241/1 usulsüzlük cezası tutarı (235 TL, 1 kat); salt yıllık tablo bilgisi |
| `GMY-2022-066` | GK 242 itiraz süresi (15 gün); salt bilgi |
| `GMY-2022-069` | Antrepoda izinsiz elleçleme usulsüzlük ceza katı (4 kat); salt bilgi |
| `GMY-2022-082` | İhracat amaçlı geçici depolama süresi ve ek süre (1 ay / 3 ay); salt bilgi |
| `GMY-2022-086` | Yolcu beraberi hediyelik eşya limitleri (150/430 Avro); salt bilgi |
| `GMY-2022-088` | Ek tahakkuk ödeme süresi (15 gün); salt bilgi |
| `GMY-2022-090` | 250.000 TL geri verme talebinde yetkili birim (GY md. 500 eşik karşılaştırması); aritmetik yok |
| `GMY-2022-091` | Uluslararası anlaşma çerçevesinde geri verme başvuru süresi (1 yıl); salt bilgi |
| `GMY-2022-093` | YYS başvurusu için asgari faaliyet süresi (3 yıl); salt bilgi |
| `GMY-2023-023` | Gümrük müşavirlerinin belge saklama süresi (5 yıl); salt bilgi |
| `GMY-2023-024` | Disiplin cezaları uygulama zamanaşımı (3 yıl); salt bilgi |
| `GMY-2023-026` | Gümrük müşavirleri değişiklik bildirim süresi (1 hafta); salt bilgi |
| `GMY-2023-028` | Geçici mesleki faaliyetten alıkoyma süresi (6 ay – 1 yıl); salt bilgi |
| `GMY-2023-029` | Yetkisiz iş takibi usulsüzlük ceza katı (4 kat); salt bilgi |
| `GMY-2023-030` | GY Ek-82 stajyer/GMY bildirim ihlali usulsüzlük katı (1 kat); salt bilgi |
| `GMY-2023-032` | YGM antrepo rapor sınırı (en çok 2 genel / toplam 4 antrepo); salt bilgi |
| `GMY-2023-033` | GK 234/1-a %5'i aşan vergi farkı ceza katı (3 kat); salt bilgi |
| `GMY-2023-037` | Kısmi muafiyette aylık vergi oranı (%3); salt bilgi |
| `GMY-2023-039` | Özet beyan sonrası GOİK süreleri (45/20 gün); salt bilgi |
| `GMY-2023-043` | GK 24 ilişkisi beyan edilmemesi ceza katı (2 kat); salt bilgi |
| `GMY-2023-050` | Yolcu eşyası gümrük ambarı kalış süresi (3 ay); salt bilgi |
| `GMY-2023-053` | Geri gelen eşya muafiyet süresi (3 yıl); salt bilgi |
| `GMY-2023-060` | GK 239/1 beyansız ihracatta ceza oranı (FOB'un 1/10'u); salt bilgi |
| `GMY-2023-062` | Antrepoda GOİK beyanname işlem süresi (30 gün); salt bilgi |
| `GMY-2023-070` | Gümrük vergileri tebliğ zamanaşımı (3 yıl); salt bilgi |
| `GMY-2023-074` | Antrepo/denizyolu GOİK/yolcu ambarı süre doğruluğu; salt bilgi |
| `GMY-2023-086` | BTB geçerlilik süresi (6 yıl); salt bilgi |
| `GMY-2023-087` | BMB geçerlilik süresi (3 yıl); salt bilgi |
| `GMY-2023-094` | GM ve GMY sınavlarına azami giriş hakkı (3'er kez); salt bilgi |
| `GMY-2024-046` | İhracat amaçlı geçici depolama azami süresi (1 ay); salt bilgi |
| `GMY-2024-061` | TIR Tebliği Nisan–Eylül azami güzergâh süresi (120 saat); salt bilgi |
| `GMY-2024-064` | Özel antrepoda devredilen eşyanın çıkarılma süresi (5 iş günü); salt bilgi |
| `GMY-2024-065` | 5607 s.K. gümrük kapısı dışından sokmada artırım (1/3–1/2); salt bilgi |
| `GMY-2024-075` | OKS başvurusu için asgari faaliyet süresi (2 yıl); salt bilgi |
| `GMY-2024-076` | YYS geçerlilik süresi (süresiz); salt bilgi |
| `GMY-2024-079` | Gümrük vergileri tebliğ zamanaşımı (3 yıl); salt bilgi |
| `GMY-2024-082` | Vergi alacağına bağlı İPC tahakkuk zamanaşımı (3 yıl); salt bilgi |
| `GMY-2024-083` | Uluslararası anlaşma geri verme başvuru süresi (1 yıl); salt bilgi |
| `GMY-2024-088` | YGM DR2 tespit raporu sunum süresi (1 ay); salt bilgi |
| `GMY-2024-094` | GMY izin belgesi düzenleme süresi (60 gün); salt bilgi |
| `GMY-2024-095` | GK 242 itiraz süresi (15 gün); salt bilgi |
| `GMY-2024-097` | Geçici depolamasız ihracat kapatma ve uzatma süresi (2 ay / 2 ay); salt bilgi |
| `GMY-2024-098` | Yolcu beraberi puro muafiyet miktarı (50 adet); salt bilgi |
| `GMY-2025-027` | YYS/OKS nihai kullanım sonradan izin başvuru süresi (3 ay); salt bilgi |
| `GMY-2025-032` | GK 235/1-a mahrece iade / transit talep süresi (30 gün); salt bilgi |
| `GMY-2025-042` | Menşe şahadetnamesi sonradan ibraz süresi (6 ay); salt bilgi |
| `GMY-2025-052` | İhracatta eksik beyan tamamlama ve ek süre (1 ay / 3 ay); salt bilgi |
| `GMY-2025-061` | NCTS transit beyanı sunum süresi (30 gün); salt bilgi |
| `GMY-2025-065` | Kesin dönüşle yeniden muaf taşıt ithali için geçmesi gereken süre (5 yıl); salt bilgi |
| `GMY-2025-066` | Yolcu eşyasının gelişinden önce/sonra getirilme süresi (1 ay / 3 ay); salt bilgi |
| `GMY-2025-068` | Tüzel kişiye posta/hızlı kargo tek ve maktu vergi eşiği ve oranı (22 Avro, %60); salt bilgi |
| `GMY-2025-071` | Yolcu eşyası ambarı kalış süresi (3 ay); salt bilgi |
| `GMY-2025-082` | Geçici ithalat rejimi ihlal cezası (gümrüklenmiş değerin 2 katı); salt bilgi |
| `GMY-2025-084` | Geçici ithal taşıt/yolcu eşyası teslim ambarı kalış süresi (3 ay); salt bilgi |
| `GMY-2025-087` | YYS yerinde izleme periyodu (5 yılda bir); salt bilgi |
| `GMY-2025-090` | Gümrük vergileri tebliğ zamanaşımı (3 yıl); salt bilgi |
| `GMY-2025-091` | Ek tahakkuk ödeme süresi (15 gün); salt bilgi |
| `GMY-2025-096` | İdare kararlarına dayanak belge/bilginin yanlış verilmesi ceza katı (2 kat); salt bilgi |
| `GMY-2025-097` | Şirket ortağı YGM asgari hisse oranı (%20); salt bilgi |
| `GMY-2026-026` | Uzlaşma başvuru süresi (tebliğden itibaren 15 gün); salt bilgi |
| `GMY-2026-035` | TPÖ ve İGV uygulamasında esas alınacak tarih seçimi (tescil tarihi 05.01); tarih aritmetiği yok |
| `GMY-2026-041` | FSMH re'sen durdurma süresi (3 iş günü); salt bilgi |
| `GMY-2026-049` | Geri gelen eşya muafiyet süresi (3 yıl); salt bilgi |
| `GMY-2026-069` | Ticari kiralama geçici ihracat azami süresi (3 yıl); salt bilgi |
| `GMY-2026-074` | YYS yerinde izleme süresi (5 yılda bir); salt bilgi |
| `GMY-2026-083` | 15 yaş altı yolcu beraberi hediyelik eşya limiti (150 Avro); salt bilgi |
| `GMY-2026-085` | İlaç/takviye edici gıda tek ve maktu vergi eşik ve oranları (1500 Avro / %30 / %60 / %20); salt bilgi |
| `GMY-2026-092` | Gümrük müşaviri defter/belge saklama süresi (5 yıl); salt bilgi |
| `GMY-2026-093` | Disiplin cezaları uygulama zamanaşımı (3 yıl); salt bilgi |
