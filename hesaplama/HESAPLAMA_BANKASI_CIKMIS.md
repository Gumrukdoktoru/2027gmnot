# Geçmiş Yıllar Vergi Hesaplama Soruları — Çözümlü ve Python Doğrulamalı Banka

> **Kaynak:** `gm-kaynak/Hesaplamaçıkmış.pdf` (42 sayfa, iki sütunlu) — sütun farkındalığıyla temizlendi (`calisma/hesaplama/Hesaplamacikmis_TEMIZ.md`).
> **Python doğrulama betiği:** `calisma/hesaplama/cozumler_hesaplamacikmis.py` (`s001()`–`s112()`).
> **Özet İstatistik:** Toplam **112** soru | Doğrulanan (TAMAM): **112** | Fark: **0** | Güncel Kural Farkı (`GUNCEL_KURAL_FARKI`) işaretli: **30** | Ortak veri grubu: **11**.

> **Önemli Metodoloji Notu:** Her soru, soruda verilen dönem oranları (ör. KDV %18 / %8, dönemin ÖTV/maktu tutarları, damga vergisi vb.) esas alınarak çözülmüş ve cevap anahtarıyla doğrulanmıştır. 2026/2027 güncel mevzuatına göre oran veya kural değişikliği nedeniyle sonucun değişeceği sorular **`GUNCEL_KURAL_FARKI`** notuyla ayrıca belirtilmiştir.

---

## Özet Tablo (Sorular 1–112)

| Soru No | Konu | Doğru Şık | Python Doğrulaması | Güncel Kural Notu |
|---:|---|:---:|:---:|---|
| [1](#soru-1) | Yazılım (CD taşıyıcı ortam) gümrük kıymeti, GV ve KDV | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile 1 +… |
| [2](#soru-2) | Eksik ödenen kültür fonundan doğan ÖTV, KDV, ceza ve uzlaşma tutarı | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile eksik KDV =… |
| [3](#soru-3) | Sonradan kontrolde lisans ücreti, zamanaşımı ve peşin ödeme indirimi | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile KDV = 32.560… |
| [4](#soru-4) | Gümrük kıymeti unsurları (avans, lisans, aksam, satın alma komisyonu, ilk dizayn) | **C** | **TAMAM** | — |
| [5](#soru-5) | EXW teslim, yükleme/boşaltma demurajları, bakım ve garanti giderlerinin gümrük kıymeti | **B** | **TAMAM** | — |
| [6](#soru-6) | Hesaplanmış kıymet yöntemi ile gümrük kıymeti | **D** | **TAMAM** | — |
| [7](#soru-7) | Kolalı gazoz (22.02) ithalatında kısmi peşin/mal mukabili ödeme, KKDF, ÖTV ve KDV matrahı | **C** | **TAMAM** | — |
| [8](#soru-8) | Aynı eşyanın satış bedeli yöntemi (miktar ve ticari düzey düzeltmesi) | **C** | **TAMAM** | — |
| [9](#soru-9) | Kapsamlı tekstil makinesi ithalatında gümrük kıymeti (Grup 9-10) | **A** | **TAMAM** | — |
| [10](#soru-10) | Kapsamlı tekstil makinesi ithalatında KDV matrahı (Grup 9-10) | **B** | **TAMAM** | — |
| [11](#soru-11) | 18 ayar altın yüzük ithalatında KDV özel matrahı (külçe altın istisnası) | **B** | **TAMAM** | — |
| [12](#soru-12) | CFR teslimde sigorta, önceki alacak indirimi, pazarlama ve temettü (gümrük kıymeti) | **B** | **TAMAM** | — |
| [13](#soru-13) | Kısmi peşin ödemede peşin ödeme iskontosu, KKDF ve KDV matrahı | **B** | **TAMAM** | — |
| [14](#soru-14) | Ayakkabı (6402) ithalatında GV, maktu İGV, depolama ve KDV tutarı | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK); güncel %10… |
| [15](#soru-15) | Kuruluş kanunundaki muafiyetin geçersizliği, tescil kuru, GV, ÖTV ve KDV | **D** | **TAMAM** | **GUNCEL_KURAL_FARKI:** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile 229.064 ×… |
| [16](#soru-16) | Peşin ödeme iskontosu ve ithalat sonrası teknik yardım bedeli (gümrük kıymeti) | **D** | **TAMAM** | — |
| [17](#soru-17) | Kültür fonu, GV, ÖTV ve KDV içeren işlemde gümrüklenmiş değer | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile KDV =… |
| [18](#soru-18) | Gümrük vergilerinin hesaplanmasında uygulanacak döviz kuru (Grup 18-20) | **B** | **TAMAM** | — |
| [19](#soru-19) | FOB, navlun ve sigortadan gümrük kıymeti hesabı (Grup 18-20) | **C** | **TAMAM** | — |
| [20](#soru-20) | Gümrük kıymeti, GV ve tescil öncesi geçici depolamadan KDV matrahı (Grup 18-20) | **A** | **TAMAM** | — |
| [21](#soru-21) | Anti-damping ve damga vergisi bulunan ithalatta gümrüklenmiş değer | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK) ve gümrük… |
| [22](#soru-22) | Fransa'dan A.TR eşliğinde sanayi ürünü ithalatında KDV tutarı | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK); güncel %10… |
| [23](#soru-23) | EXW teslim, yurt dışı/yurt içi dizayn ve pazarlama giderlerinde gümrük kıymeti | **D** | **TAMAM** | — |
| [24](#soru-24) | Satış hasılatına bağlı royaltinin yükümlü talebiyle FOB bedel üzerinden hesaplanması | **A** | **TAMAM** | — |
| [25](#soru-25) | Fazla mesai, müşavirlik ve kısmen tescil öncesi depolama gideriyle KDV matrahı | **B** | **TAMAM** | — |
| [26](#soru-26) | Belediyenin eksik kıymet beyanında vergi farkı ve GK 234/4 kamu idaresi cezası | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 1) KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile vergiler… |
| [27](#soru-27) | Tam beyanlı yaygın basitleştirilmiş usulde (supalan) boşaltma gideri ve KDV matrahı | **D** | **TAMAM** | — |
| [28](#soru-28) | EXW teslim, Türkiye'de dizayn, satın alma komisyonu ve yurt içi giderlerde gümrük kıymeti | **A** | **TAMAM** | — |
| [29](#soru-29) | Kısmi Muafiyet Geçici İthalat Rejimi — Serbest Dolaşıma Giriş | **B** | **TAMAM** | — |
| [30](#soru-30) | İthalatta KDV Matrahı (Grup 30-31) | **B** | **TAMAM** | — |
| [31](#soru-31) | Gümrük Kıymeti — Satın Alma Komisyonu Hariç (Grup 30-31) | **A** | **TAMAM** | — |
| [32](#soru-32) | Motorlu Araç Ticareti Yapan Firmanın Binek Araç İthali — ÖTV İstisnası | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Genel KDV oranı 10.07.2023 tarihli 7346 sayılı CBK ile %18'den %20'ye çıkarılmıştır (%20… |
| [33](#soru-33) | GK 167/5-a İkametgah Nakli Kullanılmış Otomobil İthali | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Genel KDV oranı %18'den %20'ye yükselmiştir (2023/7346 CBK); binek araç ÖTV dilimleri de… |
| [34](#soru-34) | GK 167/5-a İkametgah Nakli Otomobil — Amortisman İndirimi ve Vergi Hesabı | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Genel KDV oranı %18→%20 olmuştur (2023/7346 CBK; %20 ile KDV 19.000 TL, toplam 64.000 TL).… |
| [35](#soru-35) | Norveç'ten İthalat — A.TR Geçersizliği, Royalti ve Aktarma Tahliyesi (Grup 35-36) | **D** | **TAMAM** | — |
| [36](#soru-36) | Norveç'ten İthalat — KDV Matrahı (Grup 35-36) | **B** | **TAMAM** | — |
| [37](#soru-37) | ÖTV (III) Sayılı Liste (A) Cetveli — Şarap | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Günümüzde (III-A) cetvelinde şarapta nispi ÖTV oranı %0 olarak uygulanmakta olup fiilen… |
| [38](#soru-38) | ÖTV (III) Sayılı Liste (A) Cetveli — Alkollü Bira | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Hesaplama formülü aynıdır; güncel nispi oran (%63) ve AMV tutarı (6 ayda bir Yİ-ÜFE ile… |
| [39](#soru-39) | ÖTV (III) Sayılı Liste (B) Cetveli — Sigara | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Hesaplama yöntemi [max(Nispi, AMV) + 20'li paket esaslı Maktu Vergi] aynıdır; güncel nispi… |
| [40](#soru-40) | ÖTV (III) Sayılı Liste (B) Cetveli — İçilen Tütün | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Hesaplama yöntemi [max(Nispi, AMV) + 50 g birim ambalaj esaslı Maktu Vergi] aynıdır; güncel… |
| [41](#soru-41) | ÖTV (III) Sayılı Liste (A) Cetveli — Viski | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Günümüzde yüksek alkollü içkilerde (viski vb.) nispi ÖTV oranı %0 uygulanmakta olup fiilen… |
| [42](#soru-42) | TRT Bandrol Ücreti Hesabı — Müzik Seti 8527 (Grup 42-43) | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Hesaplama sırası (GV → Bandrol → ÖTV → KDV) ve Bandrol matrahı (ÖTV hariç KDV matrahı)… |
| [43](#soru-43) | ÖTV Hesabı (Bandrol Dahil Matrah) — Müzik Seti 8527 (Grup 42-43) | **A** | **TAMAM** | — |
| [44](#soru-44) | Min-Max İlave Gümrük Vergisi (İGV) — Net Ağırlık Esası | **A** | **TAMAM** | — |
| [45](#soru-45) | Min-Max Gümrük Vergisi — Adet Esası (9101 Saat) | **A** | **TAMAM** | — |
| [46](#soru-46) | Dahilde İşleme Rejimi — Telafi Edici Vergi (TEV) | **A** | **TAMAM** | — |
| [47](#soru-47) | GK 167/5-a İkametgah Nakli Kullanılmış Otomobil — Amortismanlı Vergi Hesabı | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Genel KDV oranı %18→%20'ye yükselmiştir (2023/7346 CBK; %20 ile KDV 16.000 TL, toplam… |
| [48](#soru-48) | Anti-Damping Vergisi — Maktu (Net Ton) ve Firma Belirtilmemesi (Grup 48-49) | **B** | **TAMAM** | — |
| [49](#soru-49) | Toplam İthalat Vergileri Hesabı — GV + ADV + KDV (Grup 48-49) | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 10.07.2023 tarihli 7346 sayılı CBK ile %8 olan indirimli KDV oranı %10'a yükselmiştir (%10… |
| [50](#soru-50) | ÖTV (III) Sayılı Liste (B) Cetveli — Makaron İthalatı | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** İthalatta ÖTV doğması ve adet × AMV yöntemi aynıdır; güncel AMV tutarı Yİ-ÜFE ile… |
| [51](#soru-51) | GK 235/1-c İdari Para Cezası — Gümrüklenmiş Değer (Damga Vergisi Hariç) | **B** | **TAMAM** | — |
| [52](#soru-52) | Hariçte İşleme Rejimi — İthalat Vergileri Fark Hesabı (GK Md. 141) | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 10.07.2023 tarihli 7346 sayılı CBK ile tekstil/konfeksiyondaki %8 indirimli KDV oranı %10'a… |
| [53](#soru-53) | Tam Muafiyet Geçici İthal Taşıt İhlali — GK 238/1-b Ceza ve Uzlaşma | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** GK 238/1-b (1/4 ceza) ve Uzlaşma Yönetmeliği Md. 7/8 (derhal sonuçlandırma) halen… |
| [54](#soru-54) | Gümrük Kıymeti — GK Md. 27 ve 28 Unsurları | **A** | **TAMAM** | — |
| [55](#soru-55) | Gümrük Kıymeti — EXW, Yurt Dışı İç Nakliye, Satın Alma Komisyonu, Montaj | **A** | **TAMAM** | — |
| [56](#soru-56) | Gümrük Kıymeti — Bedelsiz Sağlanan Araçlar, Yurt Dışı Mühendislik, Faiz, Satış Komisyonu | **C** | **TAMAM** | — |
| [57](#soru-57) | İGV hesabı ve 474 sayılı Kanun tavanı (A.TR + 3. ülke menşeli) | **D** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 31.12.2023 tarihli 8044 sayılı CK ile değişik 3351 s. Karar m. 2/3 uyarınca tavan, 474… |
| [58](#soru-58) | İthalatta KDV hesabı (A.TR + İGV + KDV'li/KDV'siz yurt içi gider) | **A** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 8044 sayılı CK (31.12.2023) ile değişik 3351 s. Karar m. 2/3 uyarınca İGV tavanı %50… |
| [59](#soru-59) | Yatırım Teşvik Belgesi kapsamında vergi muafiyetleri (GV, İGV, KDV, KKDF, EMY) | **D** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 3305 sayılı Karar, 29.05.2025 tarihli 9903 sayılı Yatırımlarda Devlet Yardımları Hakkında… |
| [60](#soru-60) | YTB kapsamında GV muafiyeti sağlanmayan makine listesi (3305 Ek-8 / 9903 Ek-4) | **D** | **TAMAM** | **GUNCEL_KURAL_FARKI:** 29.05.2025 tarihli 9903 sayılı CK ile 3305 sayılı Karar yürürlükten kalkmış, GV muafiyeti… |
| [61](#soru-61) | İşlenmiş tarım ürünlerinde tarım payı (EMY) hesabı (T2, Net kg) | **A** | **TAMAM** | — |
| [62](#soru-62) | STA kapsamı dışında GV tahsili ve anti-dampingde menşe esası | **B** | **TAMAM** | — |
| [63](#soru-63) | DİİB kapsamında Telafi Edici Vergi (TEV) ve kendiliğinden bildirimde ceza (GK 234/5) | **C** | **TAMAM** | — |
| [64](#soru-64) | TR-İngiltere STA menşe şartı ve gözetim kıymeti üzerinden GV + İGV | **E** | **TAMAM** | — |
| [65](#soru-65) | Çevre Katkı Payı — Plastik Atık (%1 CIF) | **D** | **TAMAM** | — |
| [66](#soru-66) | Çevre Katkı Payı — Metal Hurda (binde 5 CIF) | **B** | **TAMAM** | — |
| [67](#soru-67) | İthalatta KDV matrahı (KDVK m. 21/c) | **C** | **TAMAM** | — |
| [68](#soru-68) | Nihai kullanım izninde peşin ödenen vergi (KDV) | **C** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Sorudaki %8 KDV oranı eski indirimli orandır: 13.02.2022 tarihli 5189 s. CK ile 08. fasıl… |
| [69](#soru-69) | Yazılım yüklü bilgi taşıyıcısının ihracat gümrük kıymeti (GY m. 54) | **A** | **TAMAM** | — |
| [70](#soru-70) | Sinematografik film kayıtlı CD'nin gümrük kıymeti (GY m. 54/2-b) | **B** | **TAMAM** | — |
| [71](#soru-71) | Gümrük Kontrolü Altında İşleme (9100→4091) — ithal kıymeti + işleme maliyeti yöntemi | **E** | **TAMAM** | — |
| [72](#soru-72) | Kısmi muafiyet suretiyle geçici ithalat (%3/ay) — gözetim ve dampinge karşı vergi | **C** | **TAMAM** | — |
| [73](#soru-73) | GK m. 75 lehe vergi oranı (tarımsal mali yük istisnası) + kıymet unsurları | **C** | **TAMAM** | — |
| [74](#soru-74) | Gümrüklenmiş değer hesabı (yurt dışı demuraj ve kültür fonu ayrımı) | **A** | **TAMAM** | — |
| [75](#soru-75) | Gümrük kıymeti — bedelsiz aksam/parça ve taşıması (GK m. 27/1-b) | **D** | **TAMAM** | — |
| [76](#soru-76) | Gümrük kıymetine dahil edilmeyecek giderler (çoğaltma hakkı, ithal sonrası montaj, pazarlama) | **A** | **TAMAM** | — |
| [77](#soru-77) | Gümrük kıymeti — satış koşulu olan ticari marka ve dağıtım/tekrar satış royaltisi | **D** | **TAMAM** | — |
| [78](#soru-78) | Toplam ithalat vergileri — satın alma komisyonu, bedelsiz malzeme ve Türkiye'deki planlar | **C** | **TAMAM** | — |
| [79](#soru-79) | GK m. 234/1-b ve 234/3 — kendiliğinden bildirimde KDV para cezası | **B** | **TAMAM** | — |
| [80](#soru-80) | Gümrük kıymeti — 3. ülkedeki patent sahibine royalti vs montaj ve üretim planı | **B** | **TAMAM** | — |
| [81](#soru-81) | Bedelsiz/eski model araç ithali — KDV ve diplomatik indirim + amortisman | **B** | **TAMAM** | — |
| [82](#soru-82) | Sigara ÖTV hesabı (ÖTVK III-B: nispi, asgari maktu ve maktu vergi) | **E** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Hesaplama yöntemi [maktu + max(nispi, asgari maktu)] güncel mevzuatta aynen geçerlidir;… |
| [83](#soru-83) | Viski ÖTV hesabı (ÖTVK III-A: nispi vs saf alkol litresi başına asgari maktu) | **B** | **TAMAM** | **GUNCEL_KURAL_FARKI:** Güncel uygulamada 22.08 yüksek alkollü içkilerde nispi ÖTV oranı %0 olup doğrudan saf alkol… |
| [84](#soru-84) | Saat ithalatında Min-Max maktu sınırlı nispi GV + İGV | **C** | **TAMAM** | — |
| [85](#soru-85) | Gümrük kıymeti (EXW, GK 27/28 unsurları) | **C** | **TAMAM** | — |
| [86](#soru-86) | İthalatta KDV matrahı (KDVK 21) | **D** | **TAMAM** | — |
| [87](#soru-87) | Gümrük kıymeti (EXW, ara nakliye, bağımsız test, antrepo) | **A** | **TAMAM** | — |
| [88](#soru-88) | İthalatta KDV matrahı (bağımsız test ve tescil öncesi antrepo) | **D** | **TAMAM** | — |
| [89](#soru-89) | Kendi kendini taşıyan deniz taşıtının gümrük kıymeti | **D** | **TAMAM** | — |
| [90](#soru-90) | Serbest bölgeden ithalatta gümrük kıymeti ve depolama gideri | **B** | **TAMAM** | — |
| [91](#soru-91) | Gözetim kıymetinde vergiler dahil toplam ödeme | **C** | **TAMAM** | — |
| [92](#soru-92) | Gümrük kıymeti (alıcı destekleri, yurt içi yazılım, reklam, montaj, test) | **A** | **TAMAM** | — |
| [93](#soru-93) | Motorlu araç distribütörü ithalatında ödenecek vergiler (ÖTV II sayılı liste) | **C** | **TAMAM** | — |
| [94](#soru-94) | Gümrük kıymeti (finansman faizi ve önceki yıl özel indirimi) | **C** | **TAMAM** | — |
| [95](#soru-95) | Gümrük kıymeti (yeniden satış net kârından satıcıya hasıla payı) | **C** | **TAMAM** | — |
| [96](#soru-96) | Gümrük kıymeti (EXW, ihracat kotası, özel ambalaj, marka lisansı) | **C** | **TAMAM** | — |
| [97](#soru-97) | İthalatta KDV matrahı (tescil öncesi analiz, tahliye, memur yolluğu) | **D** | **TAMAM** | — |
| [98](#soru-98) | Aynı eşyanın satış bedeli yöntemi — miktar düzeltmesi | **C** | **TAMAM** | — |
| [99](#soru-99) | Kullanılmış araç ithalatında amortisman indirimi (fatura yılı > model yılı + 1) | **D** | **TAMAM** | — |
| [100](#soru-100) | GK 234/1-b ve 234/3 (başka gümrükte tespit sonrası kendiliğinden bildirim) | **E** | **TAMAM** | — |
| [101](#soru-101) | Uzlaşılan idari para cezasında peşin ödeme indirimi | **E** | **TAMAM** | — |
| [102](#soru-102) | Gümrük kıymeti (EXW, demuraj, satış komisyonu, özel kılıf, lisans) | **D** | **TAMAM** | — |
| [103](#soru-103) | İthalatta KDV matrahı (TR demuraj, tescil öncesi tahliye ve ardiye) | **A** | **TAMAM** | — |
| [104](#soru-104) | İlişkili kişiden ithalatta yurt dışı transferler (dolaylı ödeme, temettü) | **B** | **TAMAM** | — |
| [105](#soru-105) | CFR teslimde gümrük kıymeti (sigorta, satın alma komisyonu, reklam) | **B** | **TAMAM** | — |
| [106](#soru-106) | Bedelsiz ithalatta 6 yaşından büyük otomobilin gümrük kıymeti | **B** | **TAMAM** | — |
| [107](#soru-107) | Sonradan kontrolde royalti kıymet noksanlığı ve 3 yıllık zamanaşımı | **A** | **TAMAM** | — |
| [108](#soru-108) | 91.02 kol saatlerinde nispi + MIN/MAX maktu gümrük vergisi | **B** | **TAMAM** | — |
| [109](#soru-109) | İthalatta ödenecek KDV (GV, İGV, ÖTV, KDV zinciri) | **C** | **TAMAM** | — |
| [110](#soru-110) | Gümrük kıymeti (bedelsiz sağlanan ana eşya/donanım, satış komisyonu, navlun) | **D** | **TAMAM** | — |
| [111](#soru-111) | Gümrük kıymeti (patent kullanım bedeli, kurulum ve bağımsız anlaşma) | **C** | **TAMAM** | — |
| [112](#soru-112) | Gözetim uygulamasında indirime konu edilebilecek KDV (7846 s. CB Kararı) | **B** | **TAMAM** | — |

---

## Ayrıntılı Çözümler (Sorular 1–112)

### Soru 1

**Konu:** Yazılım (CD taşıyıcı ortam) gümrük kıymeti, GV ve KDV

**Soru Metni:**

İthalatçı (A) firması, yurt dışından CD üzerine kaydedilmiş durumda, bilgisayarlarda kullanılmak üzere getirilen yazılım ithalatı yapmaktadır. Eşyanın faturasında, taşıyıcı ortamın kıymeti olarak 10 ABD Doları, yazılım kıymeti olarak ise 1.000 ABD Doları şeklinde iki kalem bulunmaktadır.

Söz konusu eşyaya ilişkin Gümrük Vergisi oranı %10; KDV oranı %18’dir. Bu verilere göre ödenmesi gereken gümrük Vergisi ve KDV tutarı toplamını ABD Doları olarak hesaplayınız.

**Şıklar:**

- **a)** 182,98 ✓
- **b)** 181,98
- **c)** 198,98
- **d)** 299,98
- **e)** 282,80

**VERİLER:**

- Taşıyıcı ortam (CD) kıymeti: 10 USD
- Yazılım kıymeti: 1.000 USD (faturada ayrı gösterilmiş)
- Gümrük Vergisi oranı: %10, KDV oranı: %18

**ADIM ADIM ÇÖZÜM:**

1. Gümrük Yönetmeliği 54. madde uyarınca, veri/komut bedeli taşıyıcı ortam bedelinden faturada ayrı gösterildiğinden gümrük kıymeti yalnızca taşıyıcı ortam bedeli olan 10 USD'dir.
2. Gümrük Vergisi = 10 × %10 = 1 USD.
3. KDV matrahı (KDVK 21) = 10 (CD) + 1.000 (yazılım) + 1 (GV) = 1.011 USD.
4. KDV = 1.011 × %18 = 181,98 USD.
5. Toplam GV + KDV = 1 + 181,98 = 182,98 USD.

**SONUÇ:** 182,98 USD → Doğru şık: **A) 182,98**

**DAYANAK:** GK 27; Gümrük Yönetmeliği 54; KDVK 21

**Python Doğrulaması:** **TAMAM** (`s001()` = `182,98 USD` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile 1 + 1.011×%20 = 203,20 USD olur.

---

### Soru 2

**Konu:** Eksik ödenen kültür fonundan doğan ÖTV, KDV, ceza ve uzlaşma tutarı

**Soru Metni:**

Gümrük idaresince yapılan incelemede, yükümlü (A) firmasınca yapılan 100.000 ABD doları tutarındaki bir ithalat ile ilgili olarak kültür fonu (5846 sayılı Fikir ve Sanat Eserleri Kanunu'nun 44’üncü maddesi gereğince gerçekleştirilen kültür fonu kesintisi) ödemesi yapılmadığı anlaşılmıştır.

Gümrük İdaresince kültür fonu yönüyle ilgili kuruma bildirimde bulunularak gereğinin yapılması sağlanmış, gümrük vergileri ile ilgili olarak ise, ek tahakkuk ve ceza uygulaması yapılmıştır. İthal eşyasının Gümrük Vergisi oranı %0, ÖTV oranı %5, KDV oranı %18, Kültür Fonu oranı %3’tür.

Söz konusu serbest dolaşıma giriş beyannamesine ilişkin

döviz kuru 1 ABD Doları = 8 ₺ şeklindedir.

Firma konu ile ilgili olarak Gümrük mevzuatı çerçevesinde uzlaşma talep etme hakkı olan bütün tutarlara ilişkin uzlaşma başvurusunda bulunmak istemektedir. Firma hangi tutar üzerinden uzlaşma talep edecektir?

**Şıklar:**

- **a)** 22.080
- **b)** 22.944 ✓
- **c)** 24.000
- **d)** 46.944
- **e)** 94.944

**VERİLER:**

- İthalat kıymeti (CIF): 100.000 USD, döviz kuru: 1 USD = 8 TL
- GV: %0, ÖTV: %5, KDV: %18, Kültür Fonu: %3
- Kültür fonu ödenmemiş; ilgili kuruma bildirim ve gümrük vergileri için ek tahakkuk/ceza yapılmış

**ADIM ADIM ÇÖZÜM:**

1. CIF kıymet = 100.000 × 8 = 800.000 TL.
2. Eksik Kültür Fonu = 800.000 × %3 = 24.000 TL (kültür fonu 'gümrük vergileri' tanımına girmediğinden uzlaşma ve GK 234 cezası kapsamı dışındadır, ancak ÖTV ve KDV matrahına girer).
3. Eksik kültür fonundan doğan ÖTV = 24.000 × %5 = 1.200 TL.
4. Eksik kültür fonundan doğan KDV = (24.000 + 1.200) × %18 = 4.536 TL.
5. Eksik vergiler toplamı = 1.200 + 4.536 = 5.736 TL; GK 234/1-a uyarınca 3 kat ceza = 5.736 × 3 = 17.208 TL.
6. Uzlaşmaya konu tutar = 5.736 + 17.208 = 22.944 TL.

**SONUÇ:** 22.944 TL → Doğru şık: **B) 22.944**

**DAYANAK:** 5846 s. FSEK 44; ÖTVK 11; KDVK 21; GK 3/8-9, 234/1-a, 244; Gümrük Uzlaşma Yönetmeliği

**Python Doğrulaması:** **TAMAM** (`s002()` = `22.944 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile eksik KDV = 5.040 TL, eksik vergiler = 6.240 TL, 3 kat ceza = 18.720 TL ve uzlaşma toplamı = 24.960 TL olur.

---

### Soru 3

**Konu:** Sonradan kontrolde lisans ücreti, zamanaşımı ve peşin ödeme indirimi

**Soru Metni:**

01/7/2021 tarihinde yapılan sonradan kontrol çalışmalarında, yükümlü (A) firmasınca, 2/1/2018 tarihinde yapılan sözleşme uyarınca, yurt dışında yerleşik ihracatçı (X) firmasına yapılan ve ithal eşyasının gümrük kıymetine dahil edilmesi gereken lisans ücreti ödemelerinin gümrük idaresine beyan edilmediği anlaşılmıştır. Lisans ücreti ödemeleri her yıl nisan ayı içerisinde yapılmış, arkasından aynı ay içerisinde ithalatlar birer beyanname kapsamında gerçekleştirilmiştir. Lisans ücreti ödemelerinin tutarları yıllar itibariyle; 2018 yılında 12.000 ABD Doları, 2019 yılında 10.000 ABD Doları ve 2020 yılında 14.000 ABD Dolarıdır.

Döviz kuru 2018 yılı için 1 ABD Doları = 4 ₺, 2019 yılı için 1

ABD Doları = 5 ₺, 2020 yılı için 1 ABD Doları = 7 ₺

şeklindedir. Yükümlü (A), söz konusu ödemelerin sehven beyan edilmediği ve bu ödemelerle ilgili olarak da herhangi bir KDV ödemesi yapılmadığını bildirmiştir.

Eşyaya ilişkin Gümrük Vergisi oranı %10, KDV oranı ise %18’dir. Yükümlü (A), söz konusu vergiler ile, bu vergilere ilişkin para cezalarını kanun yoluna başvurmadan ödemek istemektedir.

Vergi ve cezalar dâhil yapılacak toplam tahsilat tutarı ne kadardır?

**Şıklar:**

- **a)** 143.338 ✓
- **b)** 176.416
- **c)** 189.826
- **d)** 196.000
- **e)** 233.632

**VERİLER:**

- Sonradan kontrol tarihi: 01.07.2021; sözleşme tarihi: 02.01.2018
- Beyan edilmeyen lisans ücretleri (her yıl Nisan ithalatı): 2018: 12.000 USD (kur 4 TL), 2019: 10.000 USD (kur 5 TL), 2020: 14.000 USD (kur 7 TL)
- GV: %10, KDV: %18; 2 No.lu KDV beyannamesiyle KDV ödenmemiş; kanun yoluna başvurmadan peşin ödeme yapılacak

**ADIM ADIM ÇÖZÜM:**

1. Nisan 2018 ithalatı, 01.07.2021 kontrol tarihi itibarıyla 3 yıllık tahakkuk/ceza zamanaşımını doldurduğundan (GK 197/2, 231/2) vergi ve ceza düzenlenmez.
2. Zamanaşımına uğramayan eksik kıymet = (10.000 × 5) + (14.000 × 7) = 50.000 + 98.000 = 148.000 TL.
3. Eksik GV = 148.000 × %10 = 14.800 TL; Eksik KDV = (148.000 + 14.800) × %18 = 29.304 TL; Toplam eksik vergi = 44.104 TL.
4. GK 234/1-a uyarınca 3 kat ceza = 44.104 × 3 = 132.312 TL.
5. Kanun yoluna başvurmadan 15 gün içinde peşin ödemede cezaya %25 indirim uygulanır (5326 s. Kabahatler K. 17/6): 132.312 × %75 = 99.234 TL.
6. Toplam tahsilat = 44.104 + 99.234 = 143.338 TL.

**SONUÇ:** 143.338 TL → Doğru şık: **A) 143.338**

**DAYANAK:** GK 27/1-c, 197/2, 231, 234/1-a; 2 Seri No.lu Gümrük Kıymeti Tebliği 11/6; 5326 s. Kabahatler K. 17/6

**Python Doğrulaması:** **TAMAM** (`s003()` = `143.338 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile KDV = 32.560 TL, eksik vergi = 47.360 TL, %25 indirimli 3 kat ceza = 106.560 TL ve toplam tahsilat = 153.920 TL olur.

---

### Soru 4

**Konu:** Gümrük kıymeti unsurları (avans, lisans, aksam, satın alma komisyonu, ilk dizayn)

**Soru Metni:**

i) İthalatçı (A) firması, yurt dışından elektronik aksamlı makine ithalatı yapmıştır. İthalattan önce, (A) firması, istenen özelliklerde imalat yapabilecek donanıma sahip bir firma bulunması için Vietnam’da bulunan (Y) komisyoncusu ile anlaşmıştır. Bu firma tarafından tespit edilen aynı ülkede yerleşik üretici (X) firması ile bir satış sözleşmesi yapılmış, ithalatçı (A) firması (Y) komisyoncusunun yurt dışında sunduğu bu temsil hizmeti karşılığında 5.000 USD komisyon ödenmiştir.

ii) İthalatçı (A) firması sipariş aşamasında, üretim sürecine başlanabilmesi için gerekli giderlerin yapılabilmesini teminen, (X) firmasına 10.000 ABD Doları avans ödemesi yapmıştır. Sevkiyattan sonra da mal bedeli olarak 20.000 USD ödeme yapılmıştır. Teslim şekli CIF İstanbul’dur.

iii) İthal eşyasının üretiminde kullanılan imalat prosesleri ile ilgili olarak Çin’de bulunan ve hak sahibi (Z) firmasına, satış sözleşmesi gereği 1.000 USD lisans ücreti ödemesi yapılmıştır.

İV) Makinalarda kullanılacak elektronik aksam, (A) firması tarafından Hindistan’da bulunan satıcıdan 10.000 USD bedelle satın alınarak üretici firmaya bedelsiz olarak göndertilmiştir.

V) Vietnam’da bulunan üretici (X) firmasının, araştırma ve ilk dizayn taslak gideri olarak 5.000 USD ödenmiştir.

VI) İthalatçı (A) firması, ithal ürünlerin pazarlanması ile ilgili olarak 1.000 USD gideri kendi hesabına yapmıştır.

VII) İthal eşyasının satışından bağımsız olarak, söz konusu eşyaların tekrar satış hakkı için satıcı firmaya 5.000 USD ödenmiştir. Yukarıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymetini ₺ olarak hesaplayınız. (Döviz kuru; 1 Dolar 8 ₺ alınacaktır.)

**Şıklar:**

- **a)** 248.000
- **b)** 253.000
- **c)** 328.000 ✓
- **d)** 333.000
- **e)** 334.000

**VERİLER:**

- Satın alma komisyonu (Vietnam temsilci): 5.000 USD
- Avans: 10.000 USD + sevkiyat sonrası mal bedeli (CIF İstanbul): 20.000 USD
- İmalat prosesi lisans ücreti (satış sözleşmesi gereği, Çin): 1.000 USD
- Hindistan'dan alınıp üreticiye bedelsiz gönderilen elektronik aksam: 10.000 USD
- Araştırma ve ilk dizayn taslak gideri: 5.000 USD; kendi hesabına pazarlama: 1.000 USD; satıştan bağımsız tekrar satış hakkı: 5.000 USD
- Kur: 1 USD = 8 TL

**ADIM ADIM ÇÖZÜM:**

1. Kıymete dahil olanlar: Avans (10.000) + CIF mal bedeli (20.000) + satış koşulu lisans ücreti (1.000, GK 27/1-c) + bedelsiz gönderilen aksam (10.000, GK 27/1-b-i) = 41.000 USD.
2. Hariç tutulanlar: Satın alma komisyonu (5.000, GK 27/1-a-i & 28/1-e), araştırma ve ilk dizayn taslak gideri (5.000, GY 51/2), kendi hesabına pazarlama (1.000, GY 45/3) ve satıştan bağımsız tekrar satış hakkı (5.000, 2 Seri No.lu Tebliğ md. 9).
3. Gümrük kıymeti = 41.000 × 8 = 328.000 TL.

**SONUÇ:** 328.000 TL → Doğru şık: **C) 328.000**

**DAYANAK:** GK 24, 27/1-a-b-c, 28/1-e; GY 45/3, 51/2; 2 Seri No.lu Gümrük Kıymeti Tebliği 9

**Python Doğrulaması:** **TAMAM** (`s004()` = `328.000 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 5

**Konu:** EXW teslim, yükleme/boşaltma demurajları, bakım ve garanti giderlerinin gümrük kıymeti

**Soru Metni:**

i) Türkiye’de yerleşik (A) firması, Hindistan’da bulunan (X) firmasından elektronik aletler ithal etmektedir. Eşya fiyatı;1.000 adet eşya için, adet başına 25 ABD Doları olarak belirlenmiştir.

İİ) Eşyalar Mumbai ’de, satıcının fabrikasında EXW olarak teslim edilmiştir. Fabrika ile ihraç limanı arasındaki taşıma 500 ABD Dolarına yaptırılmıştır.

İİİ) Mal bedelinin transferi işlemleri ile ilgili olarak 200 ₺ banka masrafı ödenmiştir. İV) Yükleme limanında, eşyanın yüklenmesindeki gecikme dolayısıyla 750 ABD Doları demuraj ödenmiştir.

V) Mersin limandaki boşaltma gecikmesi dolayısıyla da 600 ABD Doları demuraj ödemesi yapılmıştır.

VI) Mersin limanında eşyanın boşaltılması için yapılan masraf 500 ABD Dolarıdır.

VII) Eşyanın, Mersin limanından, firmanın Ankara’da bulunan tesislerine nakliyesi için 1.000 ₺ ödeme yapılmıştır.

VIII) Adet başına 1 ABD Doları olmak üzere toplam 1.000 ABD Doları ücret, ithal eşyası için ithalattan sonra yapılacak bakım hizmeti karşılığı olarak faturada ayrıca yer almaktadır.

İX) Satış sözleşmesi uyarınca, satıcı tarafından sağlanan garanti nedeniyle toplam 500 ABD Doları tutarın alıcı tarafından ödenmesi gerekmektedir.

Yukarıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymetini ₺ olarak hesaplayınız. (Döviz kuru; 1 USD 8 ₺)

**Şıklar:**

- **a)** 210.000
- **b)** 214.000 ✓
- **c)** 218.800
- **d)** 220.000
- **e)** 221.000

**VERİLER:**

- Eşya bedeli (EXW Mumbai): 1.000 adet × 25 USD = 25.000 USD
- Fabrika–ihraç limanı taşıma: 500 USD; yükleme limanı demurajı: 750 USD
- Satış sözleşmesi uyarınca satıcıya garanti ödemesi: 500 USD
- Banka masrafı: 200 TL; Mersin demurajı: 600 USD; Mersin boşaltma: 500 USD; Mersin–Ankara nakliye: 1.000 TL; faturada ayrı ithalat sonrası bakım: 1.000 USD
- Kur: 1 USD = 8 TL

**ADIM ADIM ÇÖZÜM:**

1. Kıymete dahil olanlar: EXW bedel (25.000) + ihraç limanına taşıma (500, GK 27/1-e) + yükleme limanı demurajı (750, GK 27/1-e & 2009/32 Genelge) + satış sözleşmesi gereği garanti ödemesi (500, GK 24) = 26.750 USD.
2. Hariç tutulanlar: Banka transfer masrafı (200 TL), varış limanı Mersin demurajı (600 USD, 2009/32 Genelge), Mersin boşaltma (500 USD, GK 28), yurt içi nakliye (1.000 TL, GK 28/1-a) ve faturada ayrı gösterilen ithalat sonrası bakım (1.000 USD, GK 28/1-b).
3. Gümrük kıymeti = 26.750 × 8 = 214.000 TL.

**SONUÇ:** 214.000 TL → Doğru şık: **B) 214.000**

**DAYANAK:** GK 24, 27/1-e, 28/1-a-b; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s005()` = `214.000 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 6

**Konu:** Hesaplanmış kıymet yöntemi ile gümrük kıymeti

**Soru Metni:**

İthalatçı (A) firmasının ithalini yaptığı 10.000 adet elektrikli matkap cinsi eşyanın gümrük kıymeti, önceki yöntemlere göre belirlenemediği için, hesaplanmış kıymet yöntemine göre belirlenecektir. Üreticinin muhasebe kayıtlarından elde edilen bilgiler şu şekildedir:

I) Üreticiye başka ülkelerden gönderilen malzemeler 10.000 $

II) Yerli malzemeler 8.000 $

III) Fabrika sabit masrafları 1.000 $

IV) Üretim ücretleri 2.000 ABD Doları

V) Dış paketleme 700 $

VI) Satış masrafları 400 $

VII) İdari masraflar 100 ABD Doları

VIII) CIF fiyat üzerinden %15 kâr

IX) İhracatçı ülkede taşıma masrafı 100 $

X) Yurt dışı taşıma ve sigorta gideri 600 $

XI) 10.000 adet elektrik fişi ithalatçı tarafından ücretsiz olarak üreticiye sağlanmış olup kıymeti 5.000 $

XII) İthal eşyasının yurt içi taşınması için ödenen ücret 1.000 $ Gümrük kıymetini ABD Doları olarak hesaplanmış kıymet yöntemine göre hesaplayınız.

**Şıklar:**

- **a)** 26.335
- **b)** 27.900
- **c)** 30.760
- **d)** 31.335 ✓
- **e)** 32.085

**VERİLER:**

- Başka ülkelerden malzemeler: 10.000 $, yerli malzemeler: 8.000 $, fabrika sabit masrafları: 1.000 $, üretim ücretleri: 2.000 $
- Dış paketleme: 700 $, satış masrafları: 400 $, idari masraflar: 100 $
- İhracatçı ülkede taşıma: 100 $, yurt dışı taşıma ve sigorta: 600 $, CIF fiyat üzerinden %15 kâr
- İthalatçıca ücretsiz sağlanan 10.000 adet elektrik fişi: 5.000 $; yurt içi taşıma: 1.000 $

**ADIM ADIM ÇÖZÜM:**

1. Üreticinin malzeme, üretim, genel gider ve giriş limanına kadar taşıma/sigorta toplamı = 10.000 + 8.000 + 1.000 + 2.000 + 700 + 400 + 100 + 100 + 600 = 22.900 USD.
2. CIF fiyat üzerinden %15 kâr = 22.900 × %15 = 3.435 USD.
3. İthalatçı tarafından ücretsiz sağlanan elektrik fişleri (5.000 USD, GK 27/1-b-i) üreticinin kâr hesabına esas maliyetine girmeksizin gümrük kıymetine eklenir; yurt içi taşıma (1.000 USD) hariçtir.
4. Gümrük kıymeti = 22.900 + 3.435 + 5.000 = 31.335 USD.

**SONUÇ:** 31.335 USD → Doğru şık: **D) 31.335**

**DAYANAK:** GK 25/2-d, 27/1-b-i, 27/1-e; GY 49

**Python Doğrulaması:** **TAMAM** (`s006()` = `31.335 USD` → eşleşen şık: **D**, beklenen şık: **D**)

> **Not:** kaynak_cozum metninde ara toplam bir satırda sehven 22.990 yazılmış, ancak sonraki satırlarda doğru tutar olan 22.900 üzerinden 31.335 USD bulunmuştur.

---

### Soru 7

**Konu:** Kolalı gazoz (22.02) ithalatında kısmi peşin/mal mukabili ödeme, KKDF, ÖTV ve KDV matrahı

**Soru Metni:**

İthalatçı (A), ABD’de yerleşik (X) firmasından, 22.02 tarife pozisyonunda sınıflandırılan kolalı gazoz cinsi eşya ithal etmektedir. 100.000 litre miktarındaki eşya için toplam CIF İzmir teslim şekline göre 10.000 ABD Doları ödenmesi kararlaştırılmış, bunun 2.000 ABD Doları sipariş aşamasında peşin olarak gönderilmiş, kalan kısım ise mal mukabili olarak ödenmiştir.

Sipariş aşamasında 2.000 ABD Doları ödeme yapılan tarihte 1

ABD Doları = 8,50 ₺; gümrük beyannamesinin tescil tarihinde

1 ABD Doları = 8 ₺’dir.

Vergisel yüklere ilişkin bilgiler şöyledir: Gümrük Vergisi:

%9,6; KDV: %8; ÖTV: Vergi oranı %35, Asgari maktu vergi

tutarı (₺): (-); KKDF oranı %6. Bu veriler çerçevesinde KDV matrahını ₺ olarak hesaplayınız.

**Şıklar:**

- **a)** 108.000
- **b)** 123.072
- **c)** 123.552 ✓
- **d)** 124.848
- **e)** 131.274

**VERİLER:**

- CIF İzmir: 10.000 USD (2.000 USD sipariş aşamasında peşin, 8.000 USD mal mukabili)
- Sipariş kuru: 8,50 TL; beyanname tescil kuru: 8 TL
- GV: %9,6, KKDF: %6, ÖTV: %35 (AMV yok), KDV: %8

**ADIM ADIM ÇÖZÜM:**

1. GK 30 uyarınca beyanname tescil tarihindeki kur (8 TL) esas alınır; sipariş tarihindeki 8,50 TL kur kullanılmaz.
2. Gümrük Vergisi = 10.000 × %9,6 = 960 USD.
3. KKDF yalnızca vadeli/mal mukabili kısım üzerinden hesaplanır = 8.000 × %6 = 480 USD.
4. ÖTV matrahı = 10.000 + 960 + 480 = 11.440 USD; ÖTV = 11.440 × %35 = 4.004 USD.
5. KDV matrahı = 11.440 + 4.004 = 15.444 USD = 15.444 × 8 = 123.552 TL.

**SONUÇ:** 123.552 TL → Doğru şık: **C) 123.552**

**DAYANAK:** GK 30; KKDF Kararı (88/12944); ÖTVK 11; KDVK 21

**Python Doğrulaması:** **TAMAM** (`s007()` = `123.552 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Not:** Soruda KDV oranı %8 verilmişse de (güncel indirimli oran %10) sorulan tutar KDV matrahı olduğundan sonuç değişmez. Tek döviz kuru verildiği için KKDF'de de 8 TL kullanılmıştır.

---

### Soru 8

**Konu:** Aynı eşyanın satış bedeli yöntemi (miktar ve ticari düzey düzeltmesi)

**Soru Metni:**

İthalatçı (A), 2.000 adet ürünü, tanesi 2 ABD Doları fiyatla ABD’de yerleşik (X) firmasından satın almıştır. (A) firması toptancı olup, ABD’de yerleşik satıcı (X) firması ile ilişkili firmalardır. İlişkinin fiyatı etkilemesi nedeniyle satış bedeli yöntemi uygulanamamıştır. Gümrük idaresinin, aynı veya yakın tarihte, aynı ticari düzeyde ancak 3.000 adet satılan ve 2,5 ABD doları birim fiyatla beyan edilerek gümrük idaresi tarafından kıymeti kabul edilen, aynı ülkede (Y) firması tarafından üretilmiş aynı eşyanın satış bedeline ilişkin bilgisi vardır. Aynı eşya, 2.500 adetten düşük alımlar için 3 birim fiyat, 2.500 adet ve daha fazla alımlar için ise 2,5 ABD Doları birim fiyat gösteren liste fiyatından satılmaktadır. Bu fiyat listesine göre perakende düzeyinde yapılan satışlarda birim fiyat 3,5 ABD Doları olarak uygulanmaktadır.

Bu veriler çerçevesinde, aynı eşyanın satış bedeli yöntemine göre gümrük kıymetini ABD Doları olarak hesaplayınız.

**Şıklar:**

- **a)** 4.000
- **b)** 5.000
- **c)** 6.000 ✓
- **d)** 7.000
- **e)** 9.000

**VERİLER:**

- İthalatçı toptancı; 2.000 adet, beyan birim fiyatı 2 USD (ilişki fiyatı etkilediği için satış bedeli reddedilmiş)
- Aynı ticari düzeyde 3.000 adet emsal satış: 2,5 USD/adet
- Fiyat listesi: <2.500 adet toptan 3 USD, >=2.500 adet toptan 2,5 USD, perakende 3,5 USD

**ADIM ADIM ÇÖZÜM:**

1. İthalatçı toptancı düzeyinde ve 2.000 adet (<2.500 adet) alım yapmaktadır.
2. GK 25/2-a ve GY 47 uyarınca aynı eşyanın satış bedelinde miktar düzeltmesi yapılarak 2.500 adetten düşük toptan alımlara ait 3 USD birim fiyat esas alınır.
3. Gümrük kıymeti = 2.000 × 3 = 6.000 USD.

**SONUÇ:** 6.000 USD → Doğru şık: **C) 6.000**

**DAYANAK:** GK 25/2-a; GY 47

**Python Doğrulaması:** **TAMAM** (`s008()` = `6.000 USD` → eşleşen şık: **C**, beklenen şık: **C**)

---

## Ortak Veri Grubu: Sorular 9, 10

### Soru 9

**Konu:** Kapsamlı tekstil makinesi ithalatında gümrük kıymeti (Grup 9-10) *(Ortak veri grubu: 9–10)*

**Soru Metni:**

I) Türkiye’de yerleşik (A) firması tekstil sektöründe faaliyet göstermektedir. Bu firma ABD’de yerleşik (X) firması ile, tekstil makinaları alımı için anlaşmıştır. 3 adet makine için CIF Amsterdam teslim şekline göre makine başına 100.000 ABD Doları fiyat belirlenmiştir.

II) Amsterdam İstanbul arasında karayolu ile nakledilen eşyalar için nakliye ve sigorta gideri olarak toplam 5.000 ABD Doları ödenmiştir. Bu taşımaya ait fatura incelendiğinde, taşıma ücretinin 4.500 ABD Dolarının Amsterdam Kapıkule, kalan 500 ABD Dolarlık kısmın Kapıkule İstanbul arası taşıma hizmetine ilişkin navlun ve sigorta gideri olduğunun belirtildiği görülmüştür.

III) Satış sözleşmesine göre (A) firması bu tutara ilave olarak, (X) firmasının Çin’den ham madde alımı nedeniyle borçlandığı (Y) firmasına olan 9.000 ABD Doları borcunu ödemeyi üstlenmiş ve bu ödemeyi yapmıştır.

IV) İhraç limanındaki gecikme nedeniyle 500 ABD Doları Demuraj gideri ödenmiştir.

V) ABD’de yerleşik (X) firması Türkiye’de yerleşik (A) firmasının %30 hissesini elinde bulundurmakta olup, bu kapsamda (X) firmasına 100.000 ABD Doları temettü ödemesi yapılmıştır.

Ayrıca firma Yönetim Kurulu toplantısına katılan (X) firması temsilcisine 3.000 ABD Doları huzur hakkı ücreti ödemesi yapılmıştır.

VI) (X) firmasınca, söz konusu makine ile ilgili olarak (A) firması teknisyenlerine teslimattan önce fabrikada 2 günlük eğitim verilmesi ve bu eğitimin bedeli olarak 2.000 ABD Doları ödenmesi satış sözleşmesinde yer alan koşullardandır.

Söz konusu eğitim alınmış ve bedel ödenmiştir.

VII) Söz konusu makine demonte vaziyette Türkiye’ye getirilecek, daha sonra (X) firması teknisyenleri tarafından (A) firmasının fabrikasında montajı yapılacaktır. Montaj bedeli olarak, montajın ardından 5.000.- ABD Doları ödenecektir.

VIII) Makinede kullanılan yazılım, ihracatçı (X) firması tarafından Japonya’da yerleşik (Y) firmasından satın alınmış olup, anlaşma gereğince üretilecek makineyi satın alan ithalatçı firmanın program için (Y) firmasına 3.000.- ABD Doları lisans ücreti ödenmesi gerekmektedir. Söz konusu hususta, (X) ve (A) firmaları arasında yapılan sözleşmeye de hüküm konulmuştur.

IX) İthal konusu eşyanın, Türkiye’deki boşaltma limanında gemiden gecikmeli indirilmesi nedeniyle 500.- ABD Doları Demuraj gideri ödenmiştir.

X) Eşyanın ithaline kadar boşaltma limanında antrepoda depolanması nedeniyle, beyannamenin tescil tarihine kadar 600 ₺ ardiye ücreti ödenmiştir, tescil tarihinden sonra eşyanın depolanması için ise ayrıca 400 ₺ daha ödenmiştir.

XI) Eşyanın gümrük işlemleri ile ilgili olarak, beyanname tescilinden önce gümrük personelince yapılan fazla mesai nedeniyle 100.- ₺ fazla mesai ücreti ödenmiştir.

XII) Makinaların gümrük laboratuvarında analize tabi tutulması nedeniyle KDV dâhil 100 ₺ tahlil ücreti ödenmiştir.

XIII) Söz konusu ithalatla ilgili olarak KDV dâhil 500 ₺ gümrük müşavirliği ücreti ödenmiştir. Eşya kıymetinin satış bedeli yöntemine göre belirlenebildiği anlaşılmıştır. Döviz kuru: 1 ABD Doları = 8₺ olarak dikkate alınacaktır.

Yukarıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymetini TL olarak hesaplayınız.

**Şıklar:**

- **a)** 2.552.000 ✓
- **b)** 2.552.600
- **c)** 2.556.000
- **d)** 2.592.000
- **e)** 3.376.000

**VERİLER:**

- 3 makine × 100.000 USD (CIF Amsterdam) = 300.000 USD
- Amsterdam–Kapıkule taşıma/sigorta: 4.500 USD (Kapıkule–İstanbul: 500 USD ayrı gösterilmiş)
- Satıcının borcunu üstlenme: 9.000 USD; ihraç limanı demuraj: 500 USD
- Teslimat öncesi zorunlu eğitim: 2.000 USD; satış sözleşmesi gereği yazılım lisansı: 3.000 USD
- Hariç tutulanlar: 100.000 USD temettü, 3.000 USD huzur hakkı, 5.000 USD Türkiye montajı, 500 USD Türkiye liman demurajı, antrepo ardiye/fazla mesai/tahlil/müşavirlik
- Kur: 1 USD = 8 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymetine dahil unsurlar: CIF Amsterdam (300.000) + Amsterdam–Kapıkule navlun/sigorta (4.500, GK 27/1-e) + dolaylı ödeme/borç üstlenme (9.000, GK 24/3) + ihraç limanı demurajı (500, 2009/32 Genelge) + satış koşulu teslimat öncesi eğitim (2.000, GK 24) + satış koşulu yazılım lisansı (3.000, GK 27/1-c) = 319.000 USD.
2. Kapıkule–İstanbul nakliye (GK 28/1-a), temettü/huzur hakkı (GY 45/4), Türkiye montajı (GK 28/1-b), Türkiye boşaltma limanı demurajı ve yurt içi gümrük/ardiye giderleri gümrük kıymetine dahil edilmez.
3. Gümrük kıymeti = 319.000 × 8 = 2.552.000 TL.

**SONUÇ:** 2.552.000 TL → Doğru şık: **A) 2.552.000**

**DAYANAK:** GK 24, 27/1-c-e, 28/1-a-b; GY 45/4; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s009()` = `2.552.000 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 10

**Konu:** Kapsamlı tekstil makinesi ithalatında KDV matrahı (Grup 9-10) *(Ortak veri grubu: 9–10)*

**Soru Metni:**

Yukarıda soruda yer alan veriler dikkate alındığında (diğer vergiler ihmal edilmiştir) KDV matrahı ₺ olarak ne kadardır?

**Şıklar:**

- **a)** 2.556.600
- **b)** 2.556.700 ✓
- **c)** 2.556.900
- **d)** 2.557.100
- **e)** 2.557.400

**VERİLER:**

- Gümrük kıymeti (9. sorudan): 2.552.000 TL (diğer vergiler ihmal edilmiştir)
- Türkiye boşaltma limanı demurajı: 500 USD × 8 = 4.000 TL
- Antrepo ardiye: tescil tarihine kadar 600 TL, tescil sonrası 400 TL
- Tescil öncesi fazla mesai: 100 TL; KDV dahil tahlil: 100 TL; KDV dahil gümrük müşavirliği: 500 TL

**ADIM ADIM ÇÖZÜM:**

1. KDV matrahına (KDVK 21) gümrük kıymeti (2.552.000 TL) üzerine tescil tarihine kadar yapılan ve vergilendirilmeyen giderler eklenir.
2. Türkiye liman demurajı (500 USD × 8 = 4.000 TL, 2009/32 Genelge) + tescil öncesi antrepo ardiyesi (600 TL) + tescil öncesi fazla mesai (100 TL) = 4.700 TL eklenir.
3. Tescil sonrası ardiye (400 TL) ile KDV dahil tahsil edilen tahlil (100 TL) ve gümrük müşavirliği (500 TL) giderleri matraha dahil edilmez.
4. KDV matrahı = 2.552.000 + 4.000 + 600 + 100 = 2.556.700 TL.

**SONUÇ:** 2.556.700 TL → Doğru şık: **B) 2.556.700**

**DAYANAK:** KDVK 21/a-b-c; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s010()` = `2.556.700 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Not:** 1) kaynak_cozum metninde sehven '(600 TL + 400 TL)' yazılmışsa da toplamda yalnızca tescil öncesi 600 TL eklenerek doğru sonuç 2.556.700 TL bulunmuştur (400 TL eklenseydi 2.557.100 TL olurdu). 2) II. maddedeki Kapıkule–İstanbul 500 USD ile IX. maddedeki liman demurajı 500 USD'den yalnızca biri (4.000 TL) matraha alınmıştır; tüm şıklar bu kurguya göre oluşturulmuştur.

---

### Soru 11

**Konu:** 18 ayar altın yüzük ithalatında KDV özel matrahı (külçe altın istisnası)

**Soru Metni:**

4 gr. ağırlığında, 18 ayar altından mamul bir yüzük ithal edilmektedir. Yüzük için ödenen toplam tutar işçilik dahil CIF 400 ABD doları, ödeme şekli peşindir. Has altın gr fiyatı 50 ABD dolarıdır. Eşyanın gümrük vergisi oranı %0 dır. Bu veriler ışığında bu yüzük için KDV matrahını ABD doları olarak hesaplayınız. (Külçe altın 24 ayardır.)

**Şıklar:**

- **a)** 200
- **b)** 250 ✓
- **c)** 350
- **d)** 400
- **e)** 450

**VERİLER:**

- 4 gr ağırlığında 18 ayar altın yüzük, işçilik dahil CIF: 400 USD (peşin ödeme)
- Has (24 ayar) altın gram fiyatı: 50 USD; GV: %0

**ADIM ADIM ÇÖZÜM:**

1. KDVK 23/e uyarınca altından mamul ziynet eşyası ithalinde KDV matrahı, külçe (has) altın bedeli düşüldükten sonra kalan tutardır.
2. Yüzüğün içerdiği has altın miktarı = 4 × (18 / 24) = 3 gram.
3. Külçe altın bedeli = 3 × 50 = 150 USD.
4. KDV matrahı = 400 − 150 = 250 USD.

**SONUÇ:** 250 USD → Doğru şık: **B) 250**

**DAYANAK:** KDVK 23/e (Özel Matrah Şekilleri)

**Python Doğrulaması:** **TAMAM** (`s011()` = `250 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 12

**Konu:** CFR teslimde sigorta, önceki alacak indirimi, pazarlama ve temettü (gümrük kıymeti)

**Soru Metni:**

Aşağıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymetini ABD Doları olarak hesaplayınız.

I) İthalatçı (A), Çin’de bulunan (X) firmasından kadın- erkek spor kıyafetleri ithal etmektedir. Ürünler 1.000 adet kadın ve 1000 adet erkek için olmak üzere toplam 2.000 adet olup, ürünlerin birim fiyatı 20 ABD Dolarıdır.

II) Ürünlerin teslim şekli CFR olup, ayrıca 50 ABD Doları sigorta gideri yapılmıştır.

III) İthalatçı (A)’nın, satıcı (X)’den önceki işlemlerden kalan 500 ABD Doları alacağı nedeniyle satış bedelinden bu tutar kadar indirim yapılmıştır.

IV) İthalatçı, ithal konusu ürünler ile ilgili olarak 5.000 ABD Doları tutarında kendi hesabına pazarlama ve reklam gideri yapmıştır.

V) (A) firması, (X) firmasına sahip olduğu hisseler nedeniyle 1.000 ABD Doları tutarında temettü ödemesi yapmıştır.

**Şıklar:**

- **a)** 39.550
- **b)** 40.050 ✓
- **c)** 44.550
- **d)** 45.550
- **e)** 46.550

**VERİLER:**

- 2.000 adet spor kıyafeti (1.000 kadın + 1.000 erkek) × 20 USD (CFR) = 40.000 USD
- Sigorta gideri: 50 USD
- Önceki işlemlerden kalan 500 USD alacak nedeniyle satış bedelinden yapılan indirim
- Kendi hesabına pazarlama/reklam: 5.000 USD; temettü ödemesi: 1.000 USD

**ADIM ADIM ÇÖZÜM:**

1. CFR satış bedeli = 2.000 × 20 = 40.000 USD (navlun dahil); sigorta (50 USD, GK 27/1-e) eklenir.
2. Önceki işlemlerden kalan 500 USD alacağın mahsubu şeklinde yapılan indirim bu sevkiyata ilişkin mutat iskonto olmadığından gümrük kıymetinden düşülmez.
3. Kendi hesabına pazarlama/reklam (5.000 USD, GY 45/3) ve temettü (1.000 USD, GY 45/4) kıymete dahil edilmez.
4. Gümrük kıymeti = 40.000 + 50 = 40.050 USD.

**SONUÇ:** 40.050 USD → Doğru şık: **B) 40.050**

**DAYANAK:** GK 24, 27/1-e; GY 45/3-4

**Python Doğrulaması:** **TAMAM** (`s012()` = `40.050 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 13

**Konu:** Kısmi peşin ödemede peşin ödeme iskontosu, KKDF ve KDV matrahı

**Soru Metni:**

Yükümlü (A), ABD’de yerleşik (X) firması ile, 20.000 ABD Doları fiyatında (CIF) bir cihaz satın alınması hususunda anlaşmıştır. Mal bedelinin yarısı peşin, kalan kısmı ithalattan 3 ay sonra ödenecektir. Satıcı, peşin ödeme nedeniyle, peşin ödenen kısmın %5’i tutarında, kalan kısımdan indirim yapmıştır. Eşyaya ilişkin olarak KDV matrahını etkileyecek KKDF dışında başkaca bir gider veya unsur olmadığı gibi bu eşya için herhangi bir KKDF muafiyeti de bulunmamaktadır.

Bu veriler çerçevesinde KDV matrahını TL cinsinden hesaplayınız. Döviz kuru: 1 ABD Doları = 5 TL

**Şıklar:**

- **a)** 97.850
- **b)** 100.350 ✓
- **c)** 100.500
- **d)** 102.850
- **e)** 103.000

**VERİLER:**

- CIF bedel: 20.000 USD (10.000 USD peşin, 10.000 USD ithalattan 3 ay sonra vadeli)
- Peşin ödenen kısmın %5'i kadar (500 USD) kalan kısımdan indirim yapılmış
- KKDF: %6 (muafiyet yok); başka vergi/gider yok; kur: 1 USD = 5 TL

**ADIM ADIM ÇÖZÜM:**

1. Bu sevkiyata ilişkin peşin ödeme iskontosu (10.000 × %5 = 500 USD) gümrük kıymetinden indirilebilir; vadeli kalan kısım = 10.000 − 500 = 9.500 USD.
2. Gümrük kıymeti = 10.000 + 9.500 = 19.500 USD.
3. KKDF yalnızca vadeli (mal mukabili) kısım üzerinden hesaplanır = 9.500 × %6 = 570 USD.
4. KDV matrahı = 19.500 + 570 = 20.070 USD = 20.070 × 5 = 100.350 TL.

**SONUÇ:** 100.350 TL → Doğru şık: **B) 100.350**

**DAYANAK:** GK 24; GY 45; KKDF Kararı (88/12944); KDVK 21

**Python Doğrulaması:** **TAMAM** (`s013()` = `100.350 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 14

**Konu:** Ayakkabı (6402) ithalatında GV, maktu İGV, depolama ve KDV tutarı

**Soru Metni:**

HM Ltd. Şti.’nce Türkiye ile arasında herhangi bir tercihli tarife anlaşması bulunmayan bir ülkeden ithal edilen, o ülke menşeli 6402 Tarife pozisyonunda sınıflandırılan 150 çift ayakkabıya ilişkin fatura değeri 15.000 $’dır. Sigorta ve Navlun bedeli olarak söz konusu eşya için 1000 $’lık harcama yapılmıştır. Söz konusu eşya için çift başına 3 $ ilave gümrük vergisi uygulanmakta olup, ayrıca eşyaya uygulanacak olan gümrük vergisi oranı %17, KDV oranı ise %8’dir. Yine bu eşya için, varış limanına girişinden beyannamenin tescil edildiği ana kadar geçen süre içerisinde 100$’lık depolama gideri mevcuttur. Bu durumda, eşya için ne kadar KDV ödenecektir? (1$=3,8 TL)

**Şıklar:**

- **a)** 6.490,88
- **b)** 4.864
- **c)** 5.858,08 ✓
- **d)** 6.627,68

**VERİLER:**

- 150 çift ayakkabı; fatura: 15.000 USD, sigorta + navlun: 1.000 USD
- GV: %17, İGV: 3 USD/çift, KDV: %8; tescile kadar depolama: 100 USD
- Kur: 1 USD = 3,8 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti (CIF) = (15.000 + 1.000) × 3,8 = 60.800 TL.
2. Gümrük Vergisi = 60.800 × %17 = 10.336 TL.
3. İlave Gümrük Vergisi (İGV) = 150 × 3 × 3,8 = 1.710 TL.
4. Tescile kadar depolama gideri = 100 × 3,8 = 380 TL (KDVK 21/c).
5. KDV matrahı = 60.800 + 10.336 + 1.710 + 380 = 73.226 TL.
6. KDV = 73.226 × %8 = 5.858,08 TL.

**SONUÇ:** 5.858,08 TL → Doğru şık: **C) 5.858,08**

**DAYANAK:** GK 24, 27/1-e, 30; İRK / İGV Kararı; KDVK 21

**Python Doğrulaması:** **TAMAM** (`s014()` = `5.858,08 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK); güncel %10 KDV ile 73.226 × %10 = 7.322,60 TL olur.

---

### Soru 15

**Konu:** Kuruluş kanunundaki muafiyetin geçersizliği, tescil kuru, GV, ÖTV ve KDV

**Soru Metni:**

Bilgi Teknolojileri İletişim Kurumu 01.01.2018 tarihinde 10 adet Projektör siparişi vermiş ve CIF 40.000 $ olan eşya için ödemeyi 01.01.2018 tarihinde ihracatçı ülkeye gönderiyor. (01.01.2018 tarihinde Kur 1$=3,50 TL) Bilgi Teknolojileri İletişim Kurumunun sadece Kuruluş Kanununda tüm vergilerden muafiyet hakkı yer almaktadır. Bilgi Teknolojileri İletişim Kurumu ithalata ilişkin serbest dolaşıma ilişkin gümrük beyannamesini 17.01.2018 tarihinde tescil ediyor. (Tescil tarihinde kur 1$ = 3,80 TL). Aşağıda ithalat ilişkin vergi oranları belirten mezkûr eşya için Bilgi Teknolojileri İletişim Kurumunun ödeyeceği KDV miktarı ne kadardır?

GTİP Gümrük Vergisi KDV ÖTV 8528 10% 18% 37%

**Şıklar:**

- **a)** 0 TL
- **b)** 61.864 TL
- **c)** 37.976,4 TL
- **d)** 41.231,52 TL ✓

**VERİLER:**

- BTK, 10 adet projektör (GTİP 8528), CIF 40.000 USD, 01.01.2018'de peşin ödeme (kur 3,50 TL)
- SDGB tescil tarihi: 17.01.2018 (kur 3,80 TL)
- Sadece Kuruluş Kanununda tüm vergilerden muafiyet hükmü var; GV: %10, ÖTV: %37, KDV: %18

**ADIM ADIM ÇÖZÜM:**

1. KDVK 19/1 ve ÖTVK 10/1 gereği diğer kanunlardaki (kuruluş kanunu) muafiyet hükümleri bu vergiler bakımından geçersizdir; ödeme peşin olduğundan KKDF doğmaz.
2. GK 30 uyarınca beyanname tescil tarihindeki kur (3,80 TL) kullanılır: CIF = 40.000 × 3,80 = 152.000 TL.
3. GV = 152.000 × %10 = 15.200 TL.
4. ÖTV matrahı = 152.000 + 15.200 = 167.200 TL; ÖTV = 167.200 × %37 = 61.864 TL.
5. KDV matrahı = 167.200 + 61.864 = 229.064 TL; KDV = 229.064 × %18 = 41.231,52 TL.

**SONUÇ:** 41.231,52 TL → Doğru şık: **D) 41.231,52 TL**

**DAYANAK:** GK 30, 167; KDVK 19/1, 21; ÖTVK 10/1, 11

**Python Doğrulaması:** **TAMAM** (`s015()` = `41.231,52 TL` → eşleşen şık: **D**, beklenen şık: **D**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile 229.064 × %20 = 45.812,80 TL olur.

---

### Soru 16

**Konu:** Peşin ödeme iskontosu ve ithalat sonrası teknik yardım bedeli (gümrük kıymeti)

**Soru Metni:**

Türkiye’deki (T) ithalatçısı, Almanya’daki (A) ihracatçısından tek bir sevkiyatla 50 adet elektrik süpürgesi ithali işlemini 200 €/CIF İSTANBUL birim fiyatla peşin olarak gerçekleştirmiştir. Satıcının peşin ödemelerde %5 fiyat ıskontosu uyguladığı kabul edilmiştir. Alıcı, ithalattan sonra satıcıya teknik yardım bedeli olarak 1000 € ödemiştir.

Eşyanın gümrük kıymeti aşağıdakilerden hangisidir?

**Şıklar:**

- **a)** 11000 €
- **b)** 10500 €
- **c)** 10000 €
- **d)** 9500 € ✓

**VERİLER:**

- 50 adet elektrik süpürgesi × 200 EUR/CIF İstanbul (peşin ödeme)
- Peşin ödeme iskontosu: %5
- İthalattan sonra satıcıya ödenen teknik yardım bedeli: 1.000 EUR

**ADIM ADIM ÇÖZÜM:**

1. Brüt CIF bedel = 50 × 200 = 10.000 EUR.
2. Peşin ödeme iskontosu (%5 = 500 EUR) bu sevkiyata ilişkin olduğundan gümrük kıymetinden indirilir: 10.000 − 500 = 9.500 EUR.
3. İthalattan sonra verilen teknik yardım bedeli (1.000 EUR) GK 28/1-b uyarınca gümrük kıymetine dahil edilmez.

**SONUÇ:** 9.500 EUR → Doğru şık: **D) 9500 €**

**DAYANAK:** GK 24, 28/1-b; GY 45

**Python Doğrulaması:** **TAMAM** (`s016()` = `9.500 EUR` → eşleşen şık: **D**, beklenen şık: **D**)

> **Not:** kaynak_cozum metninde 10.000 Euro yerine sehven '1.000 Euro' yazılmış, ancak doğru sonuç 9.500 Euro olarak bulunmuştur.

---

### Soru 17

**Konu:** Kültür fonu, GV, ÖTV ve KDV içeren işlemde gümrüklenmiş değer

**Soru Metni:**

Eşyaya ve vergi oranlarına ilişkin bilgiler aşağıdaki şekildedir:

Fatura bedeli : 10.000 TL

Sigorta ücreti: 500 TL – Navlun : 800 TL

Gümrük Vergisi: %6 – KDV: %18 – ÖTV: %20

Kültür Fonu: %2

Söz konusu eşyanın gümrüklenmiş değeri hangisidir?

(Virgülden sonraki basamakları 0,5’ten büyükse bir üst sayıya yuvarlayınız)

**Şıklar:**

- **a)** 11.978 TL
- **b)** 14.419 TL
- **c)** 17.055 TL ✓
- **d)** 17.280 TL

**VERİLER:**

- Fatura bedeli: 10.000 TL, sigorta: 500 TL, navlun: 800 TL
- GV: %6, Kültür Fonu: %2, ÖTV: %20, KDV: %18
- Virgülden sonrası 0,5'ten büyükse bir üst sayıya yuvarlanacak

**ADIM ADIM ÇÖZÜM:**

1. CIF (GVM) = 10.000 + 500 + 800 = 11.300 TL.
2. GV = 11.300 × %6 = 678 TL; Kültür Fonu = 11.300 × %2 = 226 TL.
3. ÖTV matrahı = 11.300 + 678 + 226 = 12.204 TL; ÖTV = 12.204 × %20 = 2.440,80 TL.
4. KDV matrahı = 12.204 + 2.440,80 = 14.644,80 TL; KDV = 14.644,80 × %18 = 2.636,064 TL.
5. Kültür fonu 'gümrük vergileri' tanımına girmediğinden gümrüklenmiş değere doğrudan eklenmez: Gümrüklenmiş değer = 11.300 + 678 + 2.440,80 + 2.636,064 = 17.054,864 ≈ 17.055 TL.

**SONUÇ:** 17.055 TL → Doğru şık: **C) 17.055 TL**

**DAYANAK:** GK 3/8-9, 24; 5607 s. KMK 2/1-a; 5846 s. FSEK 44; ÖTVK 11; KDVK 21

**Python Doğrulaması:** **TAMAM** (`s017()` = `17.055 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile KDV = 2.928,96 TL, gümrüklenmiş değer = 17.347,76 ≈ 17.348 TL olur.

> **Not:** kaynak_cozum metninde ÖTV matrahı satırında 11.300 TL yerine sehven '1.300 TL' yazılmış, ancak toplam doğru şekilde 12.204 TL hesaplanmıştır.

---

## Ortak Veri Grubu: Sorular 18, 19, 20

> 18, 19 ve 20’inci soruları aşağıdaki metne göre cevaplandırınız. İtalya’nın Trieste Limanından 01.01.2011 tarihinde yola çıkan Solak1 Gemisi başka bir limana uğramadan İstanbul Haydarpaşa limanına 06.01.2011 tarihinde ulaşmıştır. Aynı tarihte gümrüğe sunulan Solak1’e yüklü 111 numaralı konteynerde bulunan ABC firmasına ait 20 ton sentetik kumaşın FOB kıymeti 50.000 Euro’dur. Eşya için 3000 Euro navlun, 200 Euro sigorta ödenmiştir. 10.01.2011 tarihinde Gümrük Müşaviri Ali KUZU eşya için Serbest Dolaşıma Giriş Beyannamesini Bilge sisteminde tescil etmiş, 11.01.2011 tarihinde tescil memuru beyannameyi onaylamıştır. Eşyanın muayene işlemleri sona erip vergileri ödendikten sonra konteyner liman sahasından 13.01.2011 tarihinde çıkmıştır.
> Beyanname tescil tarihine kadar 300 Euro, toplamda ise 500 Euro geçici depolama ücreti ödenmiştir. Eşyanın Gümrük Vergisi %10, KDV'si %8'dir.
> EURO için TCMB alış ve satış kurları aşağıdaki şekildedir:
> Tarih Alış Satış 10.01.2011 2,010 2,014 11.01.2011 2,110 2,113

### Soru 18

**Konu:** Gümrük vergilerinin hesaplanmasında uygulanacak döviz kuru (Grup 18-20) *(Ortak veri grubu: 18–20)*

**Soru Metni:**

Eşyanın gümrük vergilerinin hesaplanmasında aşağıdaki kurlardan hangisi kullanılır?

**Şıklar:**

- **a)** 2,010
- **b)** 2,014 ✓
- **c)** 2,110
- **d)** 2,113

**VERİLER:**

- SDGB BİLGE tescil tarihi: 10.01.2011; tescil memuru onay tarihi: 11.01.2011
- 10.01.2011 TCMB EUR alış: 2,010, satış: 2,014
- 11.01.2011 TCMB EUR alış: 2,110, satış: 2,113

**ADIM ADIM ÇÖZÜM:**

1. GK 15, 30 ve 181 uyarınca ithalatta gümrük yükümlülüğü SDGB'nin tescil edildiği tarihte (10.01.2011) başlar.
2. GK 30 gereği yükümlülüğün başladığı tarihte yürürlükte olan TCMB döviz satış kuru uygulanır: 2,014.

**SONUÇ:** 2,014 → Doğru şık: **B) 2,014**

**DAYANAK:** GK 15, 30, 61, 181; GY 111

**Python Doğrulaması:** **TAMAM** (`s018()` = `2,014 TL/EUR` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 19

**Konu:** FOB, navlun ve sigortadan gümrük kıymeti hesabı (Grup 18-20) *(Ortak veri grubu: 18–20)*

**Soru Metni:**

Eşyanın gümrük kıymeti kaç Euro’dur?

**Şıklar:**

- **a)** 53.700
- **b)** 53.500
- **c)** 53.200 ✓
- **d)** 53.000

**VERİLER:**

- FOB kıymet: 50.000 EUR, navlun: 3.000 EUR, sigorta: 200 EUR
- Geçici depolama ücreti: tescile kadar 300 EUR, toplam 500 EUR

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti (CIF) = FOB + Navlun + Sigorta = 50.000 + 3.000 + 200 = 53.200 EUR.
2. Türkiye'deki geçici depolama giderleri GK 28 gereği gümrük kıymetine dahil edilmez.

**SONUÇ:** 53.200 EUR → Doğru şık: **C) 53.200**

**DAYANAK:** GK 24, 27/1-e, 28

**Python Doğrulaması:** **TAMAM** (`s019()` = `53.200 EUR` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 20

**Konu:** Gümrük kıymeti, GV ve tescil öncesi geçici depolamadan KDV matrahı (Grup 18-20) *(Ortak veri grubu: 18–20)*

**Soru Metni:**

Eşyanın KDV matrahı kaç Euro’dur?

**Şıklar:**

- **a)** 58.820 ✓
- **b)** 59.020
- **c)** 59.050
- **d)** 59.070

**VERİLER:**

- Gümrük kıymeti (19. sorudan): 53.200 EUR; GV oranı: %10
- Geçici depolama ücreti: tescil tarihine kadar 300 EUR, toplam 500 EUR

**ADIM ADIM ÇÖZÜM:**

1. Gümrük Vergisi = 53.200 × %10 = 5.320 EUR.
2. KDVK 21/c uyarınca yalnızca beyanname tescil tarihine kadar yapılan 300 EUR geçici depolama ücreti KDV matrahına eklenir (tescil sonrası 200 EUR hariç).
3. KDV matrahı = 53.200 + 5.320 + 300 = 58.820 EUR.

**SONUÇ:** 58.820 EUR → Doğru şık: **A) 58.820**

**DAYANAK:** KDVK 21/a-b-c

**Python Doğrulaması:** **TAMAM** (`s020()` = `58.820 EUR` → eşleşen şık: **A**, beklenen şık: **A**)

> **Not:** Soruda KDV oranı %8 verilmiş olsa da (güncel indirimli oran %10) sorulan tutar KDV matrahı olduğundan sonuç değişmez.

---

### Soru 21

**Konu:** Anti-damping ve damga vergisi bulunan ithalatta gümrüklenmiş değer

**Soru Metni:**

ABC firması tarafından bir serbest dolaşıma giriş beyannamesi kapsamında ithal edilen X eşyasının CIF bedeli 1.000 TL’dir. Söz konusu eşyaya tekabül eden gümrük vergisi 40 TL, anti-damping vergisi de 280 TL olarak hesaplanmıştır.

Eşyanın ithalinde uygulanması gereken KDV oranı %8 olup ayrıca 55 TL de damga vergisi ödenmesi gerekmektedir. Bu durumda eşyanın gümrüklenmiş değeri aşağıdakilerden hangisidir?

**Şıklar:**

- **a)** 1.430 ✓
- **b)** 1.485
- **c)** 1.425,60
- **d)** 1.480,60

**VERİLER:**

- CIF: 1.000 TL, GV: 40 TL, Anti-damping vergisi: 280 TL
- Damga vergisi: 55 TL, KDV oranı: %8

**ADIM ADIM ÇÖZÜM:**

1. KDV matrahı (KDVK 21/a-b) = 1.000 + 40 + 280 + 55 = 1.375 TL (damga vergisi KDV matrahına girer).
2. KDV = 1.375 × %8 = 110 TL.
3. Damga vergisi 'gümrük vergileri' (GK 3/8-9) tanımında yer almadığından gümrüklenmiş değere dahil edilmez.
4. Gümrüklenmiş değer = 1.000 + 40 + 280 + 110 = 1.430 TL.

**SONUÇ:** 1.430 TL → Doğru şık: **A) 1.430**

**DAYANAK:** GK 3/8-9; 5607 s. KMK 2/1-a; KDVK 21/a-b

**Python Doğrulaması:** **TAMAM** (`s021()` = `1.430 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK) ve gümrük beyannamesi damga vergisi her yıl yeniden değerleme oranında artar; güncel %10 KDV ile (55 TL damga sabit kabul edilirse) KDV = 137,50 TL ve gümrüklenmiş değer = 1.457,50 TL olur.

---

### Soru 22

**Konu:** Fransa'dan A.TR eşliğinde sanayi ürünü ithalatında KDV tutarı

**Soru Metni:**

ABC Ltd. Şirketince, Fransa’dan, A.TR Dolaşım Belgesi eşliğinde, 9606.21.00.00.00 GTİP’inde sınıflandırılan plastik maddeden mamul düğme ithal edilmiştir. İthalat Rejim Kararı eki II sayılı listede yer alan söz konusu eşya için mezkûr listenin 8 No’lu sütununda %3,7 oranı kayıtlı bulunmaktadır. Eşyaya uygulanması gereken KDV oranı ise %8’dir. Eşyanın fatura bedeli 4.600 TL’dir. Eşya için yapılan yurt dışı gider toplamı 400 TL’dir. Ayrıca, bu eşya için varış limanına girişinden beyannamenin tescil edildiği ana kadar geçen süre içerisinde 200 TL’lik çeşitli yurt içi gider ile beyannamenin tescil tarihinden sonra 100 TL’lik yükleme- boşaltma gideri yapılmıştır.

Verilenlere göre eşyanın ithalinde alınacak KDV tutarı kaç TL’dir?

**Şıklar:**

- **a)** 416 ✓
- **b)** 424
- **c)** 428,80
- **d)** 438,80

**VERİLER:**

- Fransa'dan A.TR Dolaşım Belgesi eşliğinde 9606.21.00.00.00 plastik düğme (İRK II sayılı liste; 8 No'lu sütun %3,7)
- Fatura bedeli: 4.600 TL, yurt dışı gider: 400 TL, KDV: %8
- Tescile kadar yurt içi gider: 200 TL; tescil sonrası yükleme-boşaltma: 100 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti = 4.600 + 400 = 5.000 TL.
2. AB'den A.TR Dolaşım Belgesi eşliğinde gelen II sayılı liste sanayi ürünü için Gümrük Vergisi %0 (0 TL) uygulanır (8 No'lu sütundaki %3,7 Diğer Ülkeler oranıdır); ancak A.TR KDV muafiyeti sağlamaz.
3. KDV matrahı (KDVK 21) = 5.000 + 0 + 200 (tescile kadar yurt içi gider) = 5.200 TL (tescil sonrası 100 TL hariç).
4. KDV = 5.200 × %8 = 416 TL.

**SONUÇ:** 416 TL → Doğru şık: **A) 416**

**DAYANAK:** 1/95 sayılı OKK; İthalat Rejimi Kararı (II sayılı liste); KDVK 21

**Python Doğrulaması:** **TAMAM** (`s022()` = `416 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK); güncel %10 KDV ile 5.200 × %10 = 520 TL olur.

---

### Soru 23

**Konu:** EXW teslim, yurt dışı/yurt içi dizayn ve pazarlama giderlerinde gümrük kıymeti

**Soru Metni:**

İthalatçı (A), Hindistan’dan kadın-erkek konfeksiyon ürünleri ithal etmektedir. Ürünler toplam 1.000 parça olup parça başına birim fiyat 250 USD’dır. EXW teslim şekline göre ülke içinde bulunan Haydarabat şehrinde teslim alınmış, oradan 500 USD ücretle Mumbai limanına kadar taşınması yaptırılmıştır. Mumbai-İstanbul taşıma ücreti 2500 USD sigorta ücreti 100 USD’dır. Söz konusu konfeksiyon ürünlerinin kadınlara yönelik olanların dizaynı Paris’te bir modacıya yaptırılmış ve 10.000 USD ödenmiş, erkeklere yönelik olanların dizaynı ise İstanbul’da bulunan bir modacıya 8.000 USD’a yaptırılmıştır. Dizaynlar modacılar tarafından doğrudan üreticiye gönderilmiştir. İthalatçı, bu ithalatla ilgili olarak 60.000 USD kendi hesabına pazarlama gideri yapmıştır.

Yukarıdaki verilere göre eşyanın gümrük kıymetini USD cinsinden hesaplayınız?

**Şıklar:**

- **a)** 262.600 USD
- **b)** 271.100 USD
- **c)** 331.100 USD
- **d)** 263.100 USD ✓

**VERİLER:**

- 1.000 parça × 250 USD (EXW Haydarabat) = 250.000 USD
- Haydarabat–Mumbai taşıma: 500 USD; Mumbai–İstanbul taşıma: 2.500 USD; sigorta: 100 USD
- Paris'te yaptırılan dizayn: 10.000 USD; İstanbul'da yaptırılan dizayn: 8.000 USD
- Kendi hesabına pazarlama gideri: 60.000 USD

**ADIM ADIM ÇÖZÜM:**

1. Kıymete dahil olanlar: EXW bedel (250.000) + ihraç limanına taşıma (500) + uluslararası navlun (2.500) + sigorta (100, GK 27/1-e) + Türkiye dışında (Paris) yaptırılan dizayn (10.000, GK 27/1-b-iv) = 263.100 USD.
2. Türkiye içinde (İstanbul) yaptırılan dizayn (8.000 USD, GK 27/1-b-iv) ve kendi hesabına pazarlama gideri (60.000 USD, GY 45/3) gümrük kıymetine dahil edilmez.

**SONUÇ:** 263.100 USD → Doğru şık: **D) 263.100 USD**

**DAYANAK:** GK 24, 27/1-b-iv, 27/1-e; GY 45/3

**Python Doğrulaması:** **TAMAM** (`s023()` = `263.100 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 24

**Konu:** Satış hasılatına bağlı royaltinin yükümlü talebiyle FOB bedel üzerinden hesaplanması

**Soru Metni:**

İthalatçı (M), ABD’de bulunan (E) firmasından elektronik aletler ithal etmekte ve bu aletlerin Türkiye’deki satışını yapmaktadır. (M) firması, ithal eşyası ile ilgili ve satış koşulu olarak lisans ücreti ödemesi gerekmekte olup, ödenecek miktar brüt satış hasılatının %2’sidir. Eşyanın CIF kıymeti 10.000 USD olup, sigorta ücreti 100 USD, navlun gideri 900 USD’dır. İthalatçı (M), ithal anında gümrük kıymetine dahil edilecek lisans ücretinin, eşyanın FOB bedeli esas alınarak brüt satış hasılatına uygulanacak royalti oranına göre hesaplanması yönünde talepte bulunmuş gümrük idaresince söz konusu talep kabul edilmiştir.

İthal anında gümrük kıymeti ne kadar beyan edilmelidir (Başka bir kıymet unsuru bulunmadığı kabul edilecektir)?

**Şıklar:**

- **a)** 10.180 USD ✓
- **b)** 10.182 USD
- **c)** 10.198 USD
- **d)** 10.200 USD

**VERİLER:**

- CIF kıymet: 10.000 USD (sigorta: 100 USD, navlun: 900 USD)
- Satış koşulu lisans ücreti: brüt satış hasılatının %2'si
- Yükümlünün FOB bedel üzerinden %2 royalti beyan talebi gümrük idaresince kabul edilmiş

**ADIM ADIM ÇÖZÜM:**

1. FOB bedel = CIF − Navlun − Sigorta = 10.000 − 900 − 100 = 9.000 USD.
2. 2 Seri No.lu Gümrük Kıymeti Tebliği md. 11/3 uyarınca idarece kabul edilen talep doğrultusunda royalti = 9.000 × %2 = 180 USD.
3. İthal anında beyan edilecek gümrük kıymeti = 10.000 + 180 = 10.180 USD.

**SONUÇ:** 10.180 USD → Doğru şık: **A) 10.180 USD**

**DAYANAK:** GK 27/1-c; 2 Seri No.lu Gümrük Genel Tebliği (Gümrük Kıymeti) 11/3

**Python Doğrulaması:** **TAMAM** (`s024()` = `10.180 USD` → eşleşen şık: **A**, beklenen şık: **A**)

> **Not:** kaynak_cozum metninde son satırda 10.000 USD yerine sehven '1000 USD' yazılmış, ancak toplam doğru olarak 10.180 USD verilmiştir.

---

### Soru 25

**Konu:** Fazla mesai, müşavirlik ve kısmen tescil öncesi depolama gideriyle KDV matrahı

**Soru Metni:**

Yükümlü (M) 10.000 USD CIF kıymet ile bir tekstil makinesi satın almıştır. Bu ithalatla ilgili olarak beyannamenin tescil tarihinden önce 1.000 TL gümrük idaresine fazla mesai ödemesi yapılmış, 500 TL Gümrük Müşaviri hizmet bedeli, ithalattan sonra alınan depolama faturasında ise 500 TL bedel yer almakta olup bunun yarısı beyannamenin tescil tarihine kadarki süreyle ilgilidir.

Mevcut verilere göre KDV matrahı nedir? (1 USD = 2,5 TL)

**Şıklar:**

- **a)** 25.250 TL
- **b)** 26.250 TL ✓
- **c)** 26.500 TL
- **d)** 26.750 TL

**VERİLER:**

- CIF kıymet: 10.000 USD; kur: 1 USD = 2,5 TL
- Beyanname tescilinden önce fazla mesai: 1.000 TL
- Gümrük müşavirliği hizmet bedeli: 500 TL
- Depolama faturası: 500 TL (yarısı = 250 TL tescil tarihine kadar, yarısı tescil sonrası)

**ADIM ADIM ÇÖZÜM:**

1. CIF (TL) = 10.000 × 2,5 = 25.000 TL.
2. KDVK 21/b-c uyarınca tescil öncesi fazla mesai (1.000 TL) ve depolama faturasının tescil tarihine kadarki yarısı (250 TL) matraha eklenir.
3. Gümrük müşavirliği hizmet bedeli (500 TL, yurt içi KDV'ye tabi hizmet) ve tescil sonrası depolama (250 TL) dahil edilmez.
4. KDV matrahı = 25.000 + 1.000 + 250 = 26.250 TL.

**SONUÇ:** 26.250 TL → Doğru şık: **B) 26.250 TL**

**DAYANAK:** KDVK 21/a-b-c

**Python Doğrulaması:** **TAMAM** (`s025()` = `26.250 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 26

**Konu:** Belediyenin eksik kıymet beyanında vergi farkı ve GK 234/4 kamu idaresi cezası

**Soru Metni:**

2015 yılında, X Belediyesi, faaliyetlerinde kullanmak üzere yurt dışından 100.000 TL değerinde ekipman ithal etmiştir. İthalattan sonra yapılan bir denetimde, eşya kıymeti ile ilgili olarak yapılan 10.000 TL tutarında bir ödemenin beyan edilmediği anlaşılmıştır. Gümrük vergisi oranı %10, KDV oranı %18’dir. Bu verilere göre tahsil edilecek vergi ve uygulanacak ceza tutarlarını hesaplayınız.

**Şıklar:**

- **a)** 2.800 vergiler toplamı, 8.400 TL ceza
- **b)** 2.800 vergiler toplamı, 2.800 TL ceza
- **c)** 2.980 vergiler toplamı, 60 TL ceza ✓
- **d)** 2.980 vergiler toplamı, 8.940 TL ceza

**VERİLER:**

- 2015 yılında X Belediyesi ithalatında 10.000 TL tutarındaki ödeme beyan edilmemiş
- GV: %10, KDV: %18

**ADIM ADIM ÇÖZÜM:**

1. Eksik GV = 10.000 × %10 = 1.000 TL.
2. Eksik KDV = (10.000 + 1.000) × %18 = 1.980 TL.
3. Tahsil edilecek vergiler toplamı = 1.000 + 1.980 = 2.980 TL.
4. Belediyeler 5018 s. KMYKK kapsamında genel yönetim kapsamındaki kamu idaresi olduğundan GK 234/4 uyarınca vergi kaybı cezası (3 kat = 8.940 TL) yerine GK 241/1 usulsüzlük cezası (soruda kanun metnindeki taban 60 TL) uygulanır.

**SONUÇ:** 2.980 TL vergiler toplamı, 60 TL ceza → Doğru şık: **C) 2.980 vergiler toplamı, 60 TL ceza**

**DAYANAK:** GK 234/4, 241/1-2; 5018 s. KMYKK 3/a; KDVK 21

**Python Doğrulaması:** **TAMAM** (`s026()` = `2.980 / 60 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 1) KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile vergiler toplamı 1.000 + 11.000×%20 = 3.200 TL olur. 2) GK 241/1 usulsüzlük cezası GK 241/2 gereği her yıl yeniden değerleme oranında artar (sınav kaynaklarında 2024: 828 TL, 2025: 1.191 TL; 2026/2027'de ilgili yılın yeniden değerlenmiş tutarı uygulanır).

> **Not:** Soruda 2015 yılı verilmesine rağmen şıkta 2015 yeniden değerlenmiş tutarı yerine GK 241/1 kanun metnindeki taban tutar (60 TL) kullanılmıştır.

---

### Soru 27

**Konu:** Tam beyanlı yaygın basitleştirilmiş usulde (supalan) boşaltma gideri ve KDV matrahı

**Soru Metni:**

Tam beyanlı yaygın basitleştirilmiş usul kapsamında işlem gören serbest dolaşıma giriş beyannamesi muhteviyatı eşya ithalatı ile ilgili olarak ortaya çıkan giderler; 850 USD gümrük kıymeti (FOB İstanbul teslim şekline göre teslim edilmiştir), 100 USD nakliye gideri, 50 USD sigorta gideri, 100 TL İstanbul’da yapılan boşaltma gideri, 50 TL Kaynak Kullanımını Destekleme Fonu’ndan oluşmaktadır Yukarıdaki verilere göre KDV matrahı aşağıdakilerden hangisidir? (1 USD = 2 TL; GV %10)

**Şıklar:**

- **a)** 2.050 TL
- **b)** 2.150 TL
- **c)** 2.200 TL
- **d)** 2.250 TL ✓
- **e)** 2.350 TL

**VERİLER:**

- Tam beyanlı yaygın basitleştirilmiş usul (supalan) kapsamı SDGB
- 850 USD FOB + 100 USD nakliye + 50 USD sigorta = 1.000 USD CIF; kur: 1 USD = 2 TL
- GV: %10, KKDF: 50 TL, İstanbul'da boşaltma gideri: 100 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti (CIF) = (850 + 100 + 50) × 2 = 2.000 TL.
2. Gümrük Vergisi = 2.000 × %10 = 200 TL.
3. Tam beyanlı yaygın basitleştirilmiş usulde (supalan) beyanname gemi tahliyesine başlanmadan önce tescil edildiğinden, İstanbul'daki 100 TL boşaltma gideri tescil sonrası gider olup KDVK 21/c uyarınca KDV matrahına dahil edilmez.
4. KDV matrahı = 2.000 + 200 + 50 (KKDF) = 2.250 TL.

**SONUÇ:** 2.250 TL → Doğru şık: **D) 2.250 TL**

**DAYANAK:** GK 24, 27/1-e; GY 155; KDVK 21/a-b-c

**Python Doğrulaması:** **TAMAM** (`s027()` = `2.250 TL` → eşleşen şık: **D**, beklenen şık: **D**)

> **Not:** Soru metninde 850 USD için 'FOB İstanbul' ifadesi kullanılmışsa da 100 USD nakliye ve 50 USD sigorta eklenerek 1.000 USD CIF'e ulaşıldığından ihraç limanı FOB bedelinin kastedildiği açıktır.

---

### Soru 28

**Konu:** EXW teslim, Türkiye'de dizayn, satın alma komisyonu ve yurt içi giderlerde gümrük kıymeti

**Soru Metni:**

Yükümlü (A), Çin’den 10.000 USD fiyat ile EXW teslim şekline göre bir makine satın almıştır. Söz konusu makine Türkiye’de bulunan (Z) Mühendislik firması tarafından 500 TL karşılığında dizayn edilmiş ve dizayna ilişkin çizimler Çin’e gönderilerek, üretim bu çizimlere göre yapılmıştır.

Eşya Çin’de satıcının fabrikasında teslim alınmıştır. Eşyanın Çin’deki teslim yerinden ihraç limanına kadar sevki için 500 USD nakliye gideri; ihraç limanından Türkiye’ye taşınması için 1.000 USD nakliye gideri, 300 USD sigorta bedeli ödenmiştir. Ayrıca ithalattan sonra eşyanın İstanbul’dan Ankara’da bulunan tesise kadar taşınma için de 1.000 TL ödenmiştir. İthalatçı bu ithalatla ilgili olarak ayrıca, vergilendirilmemiş 100 USD satın alma komisyonu, 100 TL de Türkiye’deki giriş limanında ardiye ücreti ödemiştir.

Gümrük işlemleri için gümrük müşavirine 500 TL ödenmiştir. Bu ithalatla ilgili olarak gümrük kıymeti nedir?

(1 USD = 2 TL alınacaktır)

**Şıklar:**

- **a)** 23.600 TL ✓
- **b)** 23.800 TL
- **c)** 24.100 TL
- **d)** 24.300 TL

**VERİLER:**

- EXW Çin makine bedeli: 10.000 USD; Çin içi ihraç limanına nakliye: 500 USD
- İhraç limanı–Türkiye nakliye: 1.000 USD; sigorta: 300 USD
- Hariç tutulanlar: Türkiye'de dizayn (500 TL), İstanbul–Ankara nakliye (1.000 TL), satın alma komisyonu (100 USD), Türkiye ardiye (100 TL), gümrük müşavirliği (500 TL)
- Kur: 1 USD = 2 TL

**ADIM ADIM ÇÖZÜM:**

1. Kıymete dahil olanlar: EXW (10.000) + Çin içi taşıma (500) + uluslararası navlun (1.000) + sigorta (300, GK 27/1-e) = 11.800 USD.
2. Türkiye'de yapılan dizayn (500 TL, GK 27/1-b-iv), satın alma komisyonu (100 USD, GK 27/1-a-i & 28/1-e), ithalat sonrası nakliye (1.000 TL, GK 28/1-a), ardiye (100 TL) ve gümrük müşavirliği (500 TL) gümrük kıymetine dahil edilmez.
3. Gümrük kıymeti = 11.800 × 2 = 23.600 TL.

**SONUÇ:** 23.600 TL → Doğru şık: **A) 23.600 TL**

**DAYANAK:** GK 24, 27/1-a-b-e, 28/1-a-e

**Python Doğrulaması:** **TAMAM** (`s028()` = `23.600 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 29

**Konu:** Kısmi Muafiyet Geçici İthalat Rejimi — Serbest Dolaşıma Giriş

**Soru Metni:**

Gümrük kıymeti 1.000 TL olan eşya gümrük vergilerinden kısmi muafiyet uygulanmak suretiyle 05/01/2013 tarihinde geçici ithalat rejimine tabi tutulmuş ve 25/10/2013 tarihinde serbest dolaşıma giriş rejimine tabi tutulmak istenilmiştir.

Söz konusu eşya için geçerli ithalat vergileri belirtilen tarihler itibariyle aşağıda yer almaktadır. Tarih/Oranlar Gümrük vergisi K.D.V. 05/01/2013 %10 %10 25/10/2013 %5 %10 Ayrıca, 5/5/2013 tarihi itibariyle söz konusu eşya için %20 oranında dampinge karşı vergi yürürlüğe girmiş ve söz konusu vergi 25/10/2013 tarihi itibariyle de geçerlidir.

Gecikme faizi dikkate alınmaksızın, söz konusu eşyanın serbest dolaşıma girişinde ödenecek gümrük vergileri tutarı ne kadardır?

**Şıklar:**

- **a)** 92
- **b)** 147 ✓
- **c)** 292
- **d)** 347

**VERİLER:**

- Gümrük kıymeti: 1.000 TL
- Geçici ithalat tescil tarihi: 05/01/2013 (GV %10, KDV %10)
- Serbest dolaşıma giriş tarihi: 25/10/2013 (GV %5, KDV %10)
- 05/05/2013'te yürürlüğe giren Dampinge Karşı Vergi: %20

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 134 gereği geçici ithalat beyannamesinin tescil tarihindeki (05/01/2013) oranlar (GV %10, KDV %10) esas alınır; 05/05/2013 tarihli %20 ADV ve 25/10/2013 tarihli %5 GV dikkate alınmaz.
2. GV = 1.000 × %10 = 100 TL
3. KDV = (1.000 + 100) × %10 = 110 TL; Toplam vergi = 210 TL
4. Süre (05/01/2013 – 25/10/2013): 9 ay 20 gün → ay kesri tam ay sayılır = 10 ay (GK Md. 133).
5. Kısmi muafiyette ödenen vergi = 210 × %3 × 10 = 63 TL
6. Serbest dolaşıma girişte ödenecek bakiye = 210 − 63 = 147 TL

**SONUÇ:** 147 TL (b) → Doğru şık: **B) 147**

**DAYANAK:** 4458 sayılı Gümrük Kanunu Md. 133, 134

**Python Doğrulaması:** **TAMAM** (`s029()` = `147 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

## Ortak Veri Grubu: Sorular 30, 31

### Soru 30

**Konu:** İthalatta KDV Matrahı (Grup 30-31) *(Ortak veri grubu: 30–31)*

**Soru Metni:**

AAA firması aşağıdaki giderleri ödemiştir.

– Serbest Dolaşıma Giriş Beyannamesinin tesciline kadar

yapılan yurt içi tahmil ve tahliye gideri: 500 TL

– Eşyanın EXW Satış Bedeli: 10.000 TL

– Eşyanın TGB’ye girişine kadar yapılan navlun bedeli:

1.000 TL

– Eşyaya ilişkin sigorta bedeli: 100 TL

– Serbest dolaşıma giriş beyannamesinin tesciline kadar

yapılan Antrepo ücreti: 200 TL

– Ödenen Gümrük Vergisi: 100 TL

– Ödenen ÖTV: 200 TL

Eşyanın KDV matrahı nedir?

**Şıklar:**

- **a)** 11.800 TL
- **b)** 12.100 TL ✓
- **c)** 11.900TL
- **d)** 12.000 TL

**VERİLER:**

- EXW satış bedeli: 10.000 TL
- TGB'ye girişe kadar navlun: 1.000 TL; Sigorta: 100 TL
- SDG beyannamesi tesciline kadar yurt içi tahmil-tahliye: 500 TL
- SDG beyannamesi tesciline kadar antrepo ücreti: 200 TL
- Ödenen Gümrük Vergisi: 100 TL; Ödenen ÖTV: 200 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti (CIF) = 10.000 + 1.000 + 100 = 11.100 TL
2. İthalat sırasındaki vergiler (GV + ÖTV) = 100 + 200 = 300 TL
3. Beyanname tesciline kadar yapılan yurt içi giderler = 500 + 200 = 700 TL
4. KDV Matrahı = 11.100 + 300 + 700 = 12.100 TL

**SONUÇ:** 12.100 TL (b) → Doğru şık: **B) 12.100 TL**

**DAYANAK:** 3065 sayılı KDVK Md. 21

**Python Doğrulaması:** **TAMAM** (`s030()` = `12.100 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Not:** Kaynak çözümün son toplama satırında +100 +200 yazımı atlanmış ancak toplam 12.100 TL doğru yazılmıştır.

---

### Soru 31

**Konu:** Gümrük Kıymeti — Satın Alma Komisyonu Hariç (Grup 30-31) *(Ortak veri grubu: 30–31)*

**Soru Metni:**

AAA firması ile ilgili bir önceki soruda verilen giderlere ilave olarak 500 TL satın alma komisyonu da ödendiği dikkate alındığında eşyanın gümrük kıymeti ne kadardır?

**Şıklar:**

- **a)** 11.100 TL ✓
- **b)** 11.600 TL
- **c)** 11.800 TL
- **d)** 11.900 TL

**VERİLER:**

- Soru 30'daki verilere ek olarak satın alma komisyonu: 500 TL
- EXW: 10.000 TL; Navlun: 1.000 TL; Sigorta: 100 TL
- Yurt içi tahmil-tahliye (500 TL), antrepo (200 TL), GV (100 TL), ÖTV (200 TL)

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 27/1-a-i gereği satın alma komisyonu (500 TL) gümrük kıymetine eklenmez.
2. Yurt içi giderler (tahmil-tahliye, antrepo) ve ithalat vergileri (GV, ÖTV) gümrük kıymetine dahil edilmez (GK Md. 28).
3. Gümrük Kıymeti = 10.000 + 1.000 + 100 = 11.100 TL

**SONUÇ:** 11.100 TL (a) → Doğru şık: **A) 11.100 TL**

**DAYANAK:** 4458 sayılı Gümrük Kanunu Md. 24, 27/1-a-i, 28

**Python Doğrulaması:** **TAMAM** (`s031()` = `11.100 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 32

**Konu:** Motorlu Araç Ticareti Yapan Firmanın Binek Araç İthali — ÖTV İstisnası

**Soru Metni:**

Motorlu araç ticareti yapan A firmasının, ticari amaçlı satış için ithal ettiği bir binek araç için aşağıda verilen bilgilere göre gümrük idaresince tahsil edilmesi gereken toplam vergi tutarı ne kadardır?

Aracın:

CIF bedeli: 100.000 TL

Gümrük Vergisi oranı: %10

Katma Değer Vergisi oranı: %18

Özel Tüketim Vergisi oranı: %80

**Şıklar:**

- **a)** 28.000 TL
- **b)** 29.800 TL ✓
- **c)** 123.640 TL
- **d)** 133.640 TL

**VERİLER:**

- İthalatçı: Motorlu araç ticareti yapan A firması (ticari satış amaçlı)
- CIF bedeli: 100.000 TL
- GV: %10, KDV: %18, ÖTV: %80

**ADIM ADIM ÇÖZÜM:**

1. Kayıt ve tescile tabi binek araçların motorlu araç ticareti yapanlarca satmak üzere ithalinde gümrükte ÖTV doğmaz (ilk iktisapta vergi dairesine ödenir).
2. GV = 100.000 × %10 = 10.000 TL
3. KDV Matrahı = 100.000 + 10.000 = 110.000 TL → KDV = 110.000 × %18 = 19.800 TL
4. Toplam vergi = 10.000 + 19.800 = 29.800 TL

**SONUÇ:** 29.800 TL (b) → Doğru şık: **B) 29.800 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 1/1-b, 2/1-b, 3/b; ÖTV (II) Sayılı Liste Uygulama Genel Tebliği; KDVK Md. 21

**Python Doğrulaması:** **TAMAM** (`s032()` = `29.800 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Genel KDV oranı 10.07.2023 tarihli 7346 sayılı CBK ile %18'den %20'ye çıkarılmıştır (%20 KDV ile KDV 22.000 TL, toplam 32.000 TL olur). Motorlu araç ticareti yapanların ÖTV'siz ithal kuralı geçerlidir.

---

### Soru 33

**Konu:** GK 167/5-a İkametgah Nakli Kullanılmış Otomobil İthali

**Soru Metni:**

Gümrük Kanunu’nun 167. maddesinde yer alan muafiyet hükümleri çerçevesinde ikametgahını Türkiye’ye nakleden Yükümlü (A), ilgili mevzuat hükümlerine uygun olarak kullanılmış otomobilini ithal etmek istemektedir. Aracın vergiye esas gümrük kıymeti 20.000 TL olarak hesaplanmıştır. İthal tarihi itibariyle gümrük vergisi oranı %10, KDV oranı %18 ve ÖTV oranı %40’tır.

Yukarıdaki verilere göre İthalde ödenecek vergiler toplamı hangisidir?

**Şıklar:**

- **a)** 0 TL
- **b)** 11.600 TL
- **c)** 13.040 TL ✓
- **d)** 13.600 TL

**VERİLER:**

- Vergiye esas gümrük kıymeti: 20.000 TL
- GK Md. 167/5-a kapsamında ikametgah nakli ile kullanılmış otomobil ithali
- GV: %10, KDV: %18, ÖTV: %40

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 167/5-a gereği araç Gümrük Vergisinden muaftır (GV = 0 TL).
2. KDVK Md. 16/1-b ve ÖTVK Md. 7/6 gereği GK 167/5-a istisna kapsamı dışında tutulduğundan ÖTV ve KDV tahsil edilir.
3. ÖTV = 20.000 × %40 = 8.000 TL
4. KDV Matrahı = 20.000 + 8.000 = 28.000 TL → KDV = 28.000 × %18 = 5.040 TL
5. Toplam vergi = 8.000 + 5.040 = 13.040 TL

**SONUÇ:** 13.040 TL (c) → Doğru şık: **C) 13.040 TL**

**DAYANAK:** 4458 sayılı GK Md. 167/5-a; 3065 sayılı KDVK Md. 16/1-b; 4760 sayılı ÖTVK Md. 7/6

**Python Doğrulaması:** **TAMAM** (`s033()` = `13.040 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Genel KDV oranı %18'den %20'ye yükselmiştir (2023/7346 CBK); binek araç ÖTV dilimleri de güncellenmiştir. İkametgah naklinde GV muafiyeti ve ÖTV+KDV yükümlülüğü kuralı değişmemiştir.

---

### Soru 34

**Konu:** GK 167/5-a İkametgah Nakli Otomobil — Amortisman İndirimi ve Vergi Hesabı

**Soru Metni:**

Gümrük Kanunu’nun 167. maddesinde yer alan muafiyet hükümleri çerçevesinde ikametgahını Türkiye’ye nakleden Yükümlü (A), ilgili mevzuat hükümlerine uygun olarak kullanılmış otomobilini ithal etmek istemektedir. Araç, 2010 model olup, eşyanın yurt dışında, Yükümlü (A) tarafından yeni olarak satın alınışına ilişkin faturasında; 50.000 USD araç bedeli ve 5.000 USD KDV yer almaktadır. 2014 yılında aracın ithal edilmek istenmesi durumunda, ithalde ödenecek vergiler ne kadardır. İthal tarihi itibariyle gümrük vergisi oranı %10, KDV oranı %18 ve ÖTV oranı %90’tır. (1 USD = 2 TL, navlun ve sigorta ihmal edilmiştir) Yukarıdaki verilere göre ithalde ödenecek vergiler toplamı aşağıdakilerden hangisidir?

**Şıklar:**

- **a)** 59.000 TL
- **b)** 62.100 TL ✓
- **c)** 73.310 TL
- **d)** 124.200 TL

**VERİLER:**

- 2010 model araç, 2014 yılında ithal ediliyor (GK 167/5-a)
- Yeni alış faturası: 50.000 USD araç bedeli + 5.000 USD yurt dışı KDV
- Kur: 1 USD = 2 TL; GV %10, KDV %18, ÖTV %90

**ADIM ADIM ÇÖZÜM:**

1. Yurt dışında ödenen 5.000 USD KDV gümrük kıymetine dahil edilmez; model yılı kıymeti = 50.000 × 2 = 100.000 TL.
2. Amortisman (2025/06 Genelge: model yılı hariç ilk yıl %20, müteakip yıllar %10, 6 yaşa kadar): 2011 (%20) + 2012 (%10) + 2013 (%10) + 2014 (%10) = %50.
3. Gümrük kıymeti = 100.000 × (1 − 0,50) = 50.000 TL
4. GK 167/5-a gereği GV muaf; ÖTV = 50.000 × %90 = 45.000 TL
5. KDV = (50.000 + 45.000) × %18 = 17.100 TL
6. Toplam vergi = 45.000 + 17.100 = 62.100 TL

**SONUÇ:** 62.100 TL (b) → Doğru şık: **B) 62.100 TL**

**DAYANAK:** 4458 sayılı GK Md. 167/5-a; 2025/06 sayılı Genelge; KDVK Md. 16/1-b; ÖTVK Md. 7/6

**Python Doğrulaması:** **TAMAM** (`s034()` = `62.100 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Genel KDV oranı %18→%20 olmuştur (2023/7346 CBK; %20 ile KDV 19.000 TL, toplam 64.000 TL). Amortisman indirimi yöntemi (%20 ilk yıl, %10 sonraki yıllar, 6 yaştan eski %20 kalıntı değer) 2025/06 sayılı Genelge ile halen geçerlidir.

---

## Ortak Veri Grubu: Sorular 35, 36

### Soru 35

**Konu:** Norveç'ten İthalat — A.TR Geçersizliği, Royalti ve Aktarma Tahliyesi (Grup 35-36) *(Ortak veri grubu: 35–36)*

**Soru Metni:**

ABC Firması Norveç’te yerleşik XYZ firmasından FOB 150.000.-EURO bedelle satın aldığı Sanayi Tipi Dikiş Makinası (İthalat Rejim Kararı II sayılı listede yer almaktadır) isimli eşya için satış koşulu olarak Türkiye’de yerleşik makinenin tasarımcısı olan Ahmet Aslı güzel isimli hak sahibine eşyanın satış bedelinin %5 i oranında ayrıca bir ödeme yapmıştır. Söz konusu eşyanın navlun bedeli olarak 1.500.-EURO ayrıca 200.-EURO İtalya’daki aktarma limanında tahliye ücreti ödemiştir. Eşyanın sigorta bedeli 300.-TL olup beyannamenin tescil tarihine kadar vergilendirilmemiş 1.500.-TL ardiye gideri ödemiştir.

Söz konusu eşyanın gümrük vergisi oranı %10, KDV oranı ise %18 dir. Beyannamenin tescili sırasında beyanname ekinde ATR dolaşım Belgesi ibraz edilmiştir. 1 EURO =5 TL’dir.

Yukarıdaki verilere göre ödenecek gümrük vergisi ne kadardır?

**Şıklar:**

- **a)** 0
- **b)** 75.880 TL
- **c)** 79.530 TL
- **d)** 79.630 TL ✓

**VERİLER:**

- Satıcı: Norveç (EFTA üyesi, AB üyesi değil) — A.TR ibraz edilmiş
- FOB: 150.000 EUR; Kur: 1 EUR = 5 TL
- Satış koşulu royalti (Türkiye'deki tasarımcıya): FOB'un %5'i = 7.500 EUR
- Navlun: 1.500 EUR; İtalya aktarma limanı tahliye ücreti: 200 EUR
- Sigorta: 300 TL; Tescile kadar vergilendirilmemiş ardiye: 1.500 TL
- GV: %10, KDV: %18

**ADIM ADIM ÇÖZÜM:**

1. Norveç AB Gümrük Birliği üyesi olmadığından A.TR dolaşım belgesi kabul edilmez ve %10 GV uygulanır.
2. GK Md. 27/1-c gereği satış koşulu olan %5 royalti (Türkiye'deki hak sahibine ödense bile) ve GK Md. 27/1-e gereği aktarma limanı tahliye gideri (200 EUR) kıymete eklenir.
3. Gümrük Kıymeti = (150.000 + 7.500 + 1.500 + 200) × 5 + 300 = 796.300 TL (ardiye yurt içi gider olduğundan hariç).
4. Gümrük Vergisi = 796.300 × %10 = 79.630 TL

**SONUÇ:** 79.630 TL (d) → Doğru şık: **D) 79.630 TL**

**DAYANAK:** 4458 sayılı GK Md. 27/1-c, 27/1-e; 1/95 sayılı OKK (A.TR yalnız AB ülkeleriyle geçerlidir)

**Python Doğrulaması:** **TAMAM** (`s035()` = `79.630 TL` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 36

**Konu:** Norveç'ten İthalat — KDV Matrahı (Grup 35-36) *(Ortak veri grubu: 35–36)*

**Soru Metni:**

Yukarıdaki verilere göre KDV matrahı ne kadardır?

**Şıklar:**

- **a)** 797.800 TL
- **b)** 877.430 TL ✓
- **c)** 836.180 TL
- **d)** 876.330 TL

**VERİLER:**

- Soru 35 verileri: Gümrük Kıymeti = 796.300 TL, GV = 79.630 TL
- Tescile kadar vergilendirilmemiş ardiye gideri: 1.500 TL

**ADIM ADIM ÇÖZÜM:**

1. KDVK Md. 21 gereği beyanname tesciline kadar vergilendirilmemiş yurt içi ardiye gideri (1.500 TL) ve ödenen GV (79.630 TL) KDV matrahına eklenir.
2. KDV Matrahı = 796.300 + 79.630 + 1.500 = 877.430 TL

**SONUÇ:** 877.430 TL (b) → Doğru şık: **B) 877.430 TL**

**DAYANAK:** 3065 sayılı KDVK Md. 21

**Python Doğrulaması:** **TAMAM** (`s036()` = `877.430 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 37

**Konu:** ÖTV (III) Sayılı Liste (A) Cetveli — Şarap

**Soru Metni:**

ÖTV Kanunu III sayılı listenin (A) Cetvelinde yer alan 1,5 Litrelik 1000 şişe “Şarap” ticari isimli eşyanın birim fiyatı 40.- TL dir. Nispi ÖTV oranı %70, Asgari maktu vergi tutarı ise 20.- TL’dir. Söz konusu şarabın hacmen alkol oranı %20 dir.

Yukarıdaki verilere göre ödenmesi gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 28.000.-TL
- **b)** 30.000.-TL ✓
- **c)** 6.000.- TL
- **d)** 42.000.-TL

**VERİLER:**

- 1.000 şişe × 1,5 L = 1.500 litre şarap
- Birim fiyat: 40 TL → Toplam bedel: 40.000 TL
- Nispi ÖTV: %70; Asgari Maktu Vergi (AMV): 20 TL/L; Alkol oranı: %20

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV = 40.000 × %70 = 28.000 TL
2. ÖTVK Md. 11/2-a gereği şarapta (22.04) AMV her bir litre üzerinden hesaplanır (alkol oranı çarpılmaz): 1.500 × 20 = 30.000 TL
3. Ödenecek ÖTV = max(28.000, 30.000) = 30.000 TL

**SONUÇ:** 30.000 TL (b) → Doğru şık: **B) 30.000.-TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 11/2-a, 12/2-c ve (III) Sayılı Liste (A) Cetveli

**Python Doğrulaması:** **TAMAM** (`s037()` = `30.000 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Günümüzde (III-A) cetvelinde şarapta nispi ÖTV oranı %0 olarak uygulanmakta olup fiilen yalnızca litre başına güncel AMV tutarı (6 ayda bir Yİ-ÜFE ile güncellenir) tahsil edilmektedir; kanuni max(Nispi, AMV) ve litre esası aynıdır.

---

### Soru 38

**Konu:** ÖTV (III) Sayılı Liste (A) Cetveli — Alkollü Bira

**Soru Metni:**

ÖTV Kanunu III sayılı listenin (A) Cetvelinde yer alan 0,5 Litrelik 500 şişe “Alkollü Bira” ticari isimli eşyanın birim fiyatı 3.-TL dir. Söz konusu eşyanın nisbi ÖTV oranı %60, Asgari maktu vergi tutarı ise 2.-TL’dir. Söz konusu biranın alkol derecesi %8 dir.

Yukarıdaki verilere göre ödenmesi gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 900 TL
- **b)** 4.000 TL ✓
- **c)** 8.000 TL
- **d)** 1.000 TL

**VERİLER:**

- 500 şişe × 0,5 L = 250 litre alkollü bira
- Birim fiyat: 3 TL → Toplam bedel: 1.500 TL
- Nispi ÖTV: %60; AMV: 2 TL (litredeki her bir alkol derecesi başına); Alkol derecesi: %8 (8 derece)

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV = 1.500 × %60 = 900 TL
2. ÖTVK Md. 11/2-a gereği birada (2203.00) AMV = Litre × Derece × AMV tutarı = 250 × 8 × 2 = 4.000 TL
3. Ödenecek ÖTV = max(900, 4.000) = 4.000 TL

**SONUÇ:** 4.000 TL (b) → Doğru şık: **B) 4.000 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 11/2-a ve (III) Sayılı Liste (A) Cetveli

**Python Doğrulaması:** **TAMAM** (`s038()` = `4.000 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Hesaplama formülü aynıdır; güncel nispi oran (%63) ve AMV tutarı (6 ayda bir Yİ-ÜFE ile güncellenir) değişmiştir.

---

### Soru 39

**Konu:** ÖTV (III) Sayılı Liste (B) Cetveli — Sigara

**Soru Metni:**

ÖTV Kanunu III sayılı listenin (B) Cetvelinde yer alan 1000 paket (her bir pakette 25 dal sigara vardır) “Sigara” ticari isimli eşyanın gümrükte beyan edilen toplam CIF Kıymeti 3.000.-TL, perakende satış fiyatı ise paket başına 7.-TL dir.

Söz konusu eşyanın nisbi ÖTV oranı %50, Asgari maktu vergi tutarı 0,20.-TL, Maktu vergi tutarı ise 0,30.-TL’dir. Yukarıdaki verilere göre ödenmesi gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 3.500 TL
- **b)** 5.000 TL
- **c)** 5.375 TL ✓
- **d)** 5.300 TL

**VERİLER:**

- 1.000 paket × 25 dal = 25.000 dal sigara
- CIF: 3.000 TL (dikkate alınmaz); Perakende satış fiyatı: 7 TL/paket → 7.000 TL
- Nispi ÖTV: %50; AMV: 0,20 TL/dal; Maktu Vergi: 0,30 TL (20'li birim paket başına)

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV (perakende satış fiyatı üzerinden) = 7.000 × %50 = 3.500 TL
2. AMV = 25.000 dal × 0,20 TL = 5.000 TL
3. 20'li birim paket sayısı = 25.000 / 20 = 1.250 paket → Maktu Vergi = 1.250 × 0,30 = 375 TL
4. Toplam ÖTV = max(3.500, 5.000) + 375 = 5.375 TL

**SONUÇ:** 5.375 TL (c) → Doğru şık: **C) 5.375 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 11/2-b, 11/3, 12/5 ve (III) Sayılı Liste (B) Cetveli

**Python Doğrulaması:** **TAMAM** (`s039()` = `5.375 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Hesaplama yöntemi [max(Nispi, AMV) + 20'li paket esaslı Maktu Vergi] aynıdır; güncel nispi oran, AMV ve maktu tutarlar CBK ve Yİ-ÜFE ile güncellenmiştir.

---

### Soru 40

**Konu:** ÖTV (III) Sayılı Liste (B) Cetveli — İçilen Tütün

**Soru Metni:**

ÖTV Kanunu III sayılı listenin (B) Cetvelinde yer alan 100 paket (her bir pakette 1 kg tütün bulunmaktadır) “İçilen Tütün” ticari isimli eşyanın gümrükte beyan edilen toplam CIF Kıymeti 3.000.-TL, perakende satış fiyatı ise paket başına 70.-TL dir. Söz konusu eşyanın nisbi ÖTV oranı %60, Asgari maktu vergi tutarı 0,10.-TL, Maktu vergi tutarı ise 0,30.-TL’dir.

Yukarıdaki verilere göre ödenmesi gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 4.200 TL
- **b)** 10.000 TL
- **c)** 10.600 TL ✓
- **d)** 10.030 TL

**VERİLER:**

- 100 paket × 1 kg = 100.000 gram içilen tütün
- CIF: 3.000 TL (dikkate alınmaz); Perakende satış fiyatı: 70 TL/paket → 7.000 TL
- Nispi ÖTV: %60; AMV: 0,10 TL/gram; Maktu Vergi: 0,30 TL (50 g birim ambalaj başına)

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV = 7.000 × %60 = 4.200 TL
2. AMV = 100.000 gram × 0,10 TL = 10.000 TL
3. 50 gramlık birim ambalaj sayısı = 100.000 / 50 = 2.000 paket → Maktu Vergi = 2.000 × 0,30 = 600 TL
4. Toplam ÖTV = max(4.200, 10.000) + 600 = 10.600 TL

**SONUÇ:** 10.600 TL (c) → Doğru şık: **C) 10.600 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 11/2-b, 11/3, 12/5 ve (III) Sayılı Liste (B) Cetveli

**Python Doğrulaması:** **TAMAM** (`s040()` = `10.600 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Hesaplama yöntemi [max(Nispi, AMV) + 50 g birim ambalaj esaslı Maktu Vergi] aynıdır; güncel oran ve maktu tutarlar değişmiştir.

---

### Soru 41

**Konu:** ÖTV (III) Sayılı Liste (A) Cetveli — Viski

**Soru Metni:**

ÖTV Kanunu III sayılı listenin (A) Cetvelinde yer alan 0,75 Litrelik 500 şişe “Viski” ticari isimli eşyanın birim fiyatı 30.- TL dir. Söz konusu eşyanın nisbi ÖTV oranı %300, Asgari maktu vergi tutarı ise 100.-TL’dir. Söz konusu viskinin hacmen alkol oranı %40 tır.

Yukarıdaki verilere göre ödenmesi gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 45.000 TL ✓
- **b)** 15.000 TL
- **c)** 20.000 TL
- **d)** 35.000 TL

**VERİLER:**

- 500 şişe × 0,75 L = 375 litre viski
- Birim fiyat: 30 TL → Toplam bedel: 15.000 TL
- Nispi ÖTV: %300; AMV: 100 TL (içerdiği saf alkolün litresi başına); Alkol oranı: %40

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV = 15.000 × %300 = 45.000 TL
2. İçerdiği saf alkol miktarı = 375 L × %40 = 150 L → AMV = 150 × 100 = 15.000 TL
3. Ödenecek ÖTV = max(45.000, 15.000) = 45.000 TL

**SONUÇ:** 45.000 TL (a) → Doğru şık: **A) 45.000 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 11/2-a ve (III) Sayılı Liste (A) Cetveli

**Python Doğrulaması:** **TAMAM** (`s041()` = `45.000 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Günümüzde yüksek alkollü içkilerde (viski vb.) nispi ÖTV oranı %0 uygulanmakta olup fiilen yalnızca içerdiği saf alkol litresi başına güncel AMV tutarı alınmaktadır; kanuni max(Nispi, AMV) ve saf alkol formülü aynıdır.

> **Not:** Kaynak çözümde '40 * 100 TL * 375 LT = 15.000' yazım hatası bulunmakta olup doğrusu 0,40 × 100 × 375 = 15.000 TL'dir.

---

## Ortak Veri Grubu: Sorular 42, 43

### Soru 42

**Konu:** TRT Bandrol Ücreti Hesabı — Müzik Seti 8527 (Grup 42-43) *(Ortak veri grubu: 42–43)*

**Soru Metni:**

8527 Tarife pozisyonunda yer alan “Müzik Seti” ticari isimli eşyanın Gümrük Kıymeti CIF 100.000.-TL olup beyannamenin tescil tarihine kadar 5.000.-TL ardiye ücreti ödenmiştir. Aşağıdaki verilere göre söz konusu eşyadan alınması gereken Bandrol Ücreti ne kadardır?

G.V. %9 KDV %18 ÖTV %10 Bandrol Ücreti %15

**Şıklar:**

- **a)** 15.000 TL
- **b)** 17.100 TL ✓
- **c)** 18.810 TL
- **d)** 15.750 TL

**VERİLER:**

- 8527 Müzik Seti CIF: 100.000 TL
- Beyanname tesciline kadar ardiye: 5.000 TL
- GV: %9, KDV: %18, ÖTV: %10, TRT Bandrol: %15

**ADIM ADIM ÇÖZÜM:**

1. GV = 100.000 × %9 = 9.000 TL
2. Bandrol Matrahı (ÖTV hariç KDV matrahı) = 100.000 + 5.000 + 9.000 = 114.000 TL
3. Bandrol Ücreti = 114.000 × %15 = 17.100 TL

**SONUÇ:** 17.100 TL (b) → Doğru şık: **B) 17.100 TL**

**DAYANAK:** 3093 sayılı TRT Gelirleri Kanunu Md. 4; 3065 sayılı KDVK Md. 21

**Python Doğrulaması:** **TAMAM** (`s042()` = `17.100 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Hesaplama sırası (GV → Bandrol → ÖTV → KDV) ve Bandrol matrahı (ÖTV hariç KDV matrahı) kuralı geçerlidir; 3093 sayılı Kanun kapsamındaki cihaz bazlı bandrol oranları CBK kararlarıyla güncellenebilmektedir.

---

### Soru 43

**Konu:** ÖTV Hesabı (Bandrol Dahil Matrah) — Müzik Seti 8527 (Grup 42-43) *(Ortak veri grubu: 42–43)*

**Soru Metni:**

Yukarıdaki soruda verilen verilere göre söz konusu eşyadan alınması gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 13.110 TL ✓
- **b)** 12.900 TL
- **c)** 13.281 TL
- **d)** 12.975 TL

**VERİLER:**

- Soru 42 verileri: CIF = 100.000 TL, Ardiye = 5.000 TL, GV = 9.000 TL, Bandrol = 17.100 TL
- ÖTV oranı: %10

**ADIM ADIM ÇÖZÜM:**

1. TRT Bandrol ücreti ithalat aşamasında alınan mali yükümlülük olduğundan ÖTV matrahına girer.
2. ÖTV Matrahı = 100.000 + 5.000 + 9.000 + 17.100 = 131.100 TL
3. ÖTV = 131.100 × %10 = 13.110 TL

**SONUÇ:** 13.110 TL (a) → Doğru şık: **A) 13.110 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 11/3; 3065 sayılı KDVK Md. 21; 3093 sayılı Kanun Md. 4

**Python Doğrulaması:** **TAMAM** (`s043()` = `13.110 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 44

**Konu:** Min-Max İlave Gümrük Vergisi (İGV) — Net Ağırlık Esası

**Soru Metni:**

5407 tarife pozisyonunda yer alan Sentetik Filament İpliklerinden Dokunmuş Mensucat cinsi eşyanın gümrük kıymeti CIF 10.000 USD, gümrük vergisi oranı %8’dir.

Ayrıca söz konusu eşya aşağıdaki tabloda gösterildiği şekilde İlave Gümrük Vergisine tabidir. Minimum İGV USD/kg Maximum İGV USD/kg İGV Oranı (%) 1,25 4,25 %20 Eşyanın Brüt Ağırlığı = 4.200 kg Eşyanın Net Ağırlığı = 4.000 kg Yukarıdaki verilere göre alınması gereken İlave Gümrük Vergisi ne kadardır?

**Şıklar:**

- **a)** 5.000 USD ✓
- **b)** 4.000 USD
- **c)** 5.250 USD
- **d)** 17.000 USD

**VERİLER:**

- 5407 Sentetik Filament Mensucat, CIF: 10.000 USD (GV %8)
- İGV: Min 1,25 USD/kg, Max 4,25 USD/kg, Nispi %20
- Brüt ağırlık: 4.200 kg; Net ağırlık: 4.000 kg

**ADIM ADIM ÇÖZÜM:**

1. Nispi İGV = 10.000 × %20 = 2.000 USD
2. Ağırlık esaslı vergide aksi belirtilmedikçe NET ağırlık (4.000 kg) esas alınır:
3. Min İGV = 4.000 × 1,25 = 5.000 USD; Max İGV = 4.000 × 4,25 = 17.000 USD
4. Nispi (2.000) < Min (5.000) olduğundan Min İGV = 5.000 USD uygulanır.

**SONUÇ:** 5.000 USD (a) → Doğru şık: **A) 5.000 USD**

**DAYANAK:** İthalat Rejimi Kararı / İGV Kararı; TGTC Giriş Hükümleri (Net ağırlık esası)

**Python Doğrulaması:** **TAMAM** (`s044()` = `5.000 USD` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 45

**Konu:** Min-Max Gümrük Vergisi — Adet Esası (9101 Saat)

**Soru Metni:**

9101 tarife pozisyonunda yer alan 1.000 adet “Saat” cinsi eşyanın gümrük kıymeti CIF 10.000 Euro’dur. Söz konusu eşya aşağıdaki tabloda gösterildiği şekilde Gümrük Vergisine tabidir.

Minimum EUR/Adet Maximum EUR/Adet GV Oranı (%) 0,3 0,8 %4,5 Eşyanın Brüt Ağırlığı = 320 kg Eşyanın Net Ağırlığı = 300 kg Yukarıdaki verilere göre söz konusu eşyadan alınması gereken gümrük vergisi tutarı ne kadardır?

**Şıklar:**

- **a)** 450 EUR ✓
- **b)** 300 EUR
- **c)** 800 EUR
- **d)** 3000 EUR

**VERİLER:**

- 9101 Saat: 1.000 adet, CIF: 10.000 EUR
- GV: Min 0,3 EUR/adet, Max 0,8 EUR/adet, Nispi %4,5
- Brüt: 320 kg, Net: 300 kg (adet bazlı vergide kullanılmaz)

**ADIM ADIM ÇÖZÜM:**

1. Nispi GV = 10.000 × %4,5 = 450 EUR
2. Min GV = 1.000 × 0,3 = 300 EUR; Max GV = 1.000 × 0,8 = 800 EUR
3. 300 ≤ 450 ≤ 800 (arada kaldığından) Nispi GV = 450 EUR uygulanır.

**SONUÇ:** 450 EUR (a) → Doğru şık: **A) 450 EUR**

**DAYANAK:** İthalat Rejimi Kararı ve TGTC Karma Vergi Kuralları

**Python Doğrulaması:** **TAMAM** (`s045()` = `450 EUR` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 46

**Konu:** Dahilde İşleme Rejimi — Telafi Edici Vergi (TEV)

**Soru Metni:**

ABC firması Çin’den satın aldığı CIF 8.000 USD kıymetindeki 1200 metre kumaşı Dahilde İşleme İzin Belgesi kapsamında Türkiye’ye ithal etmiştir. İlgili firma belge süresi içerisinde söz konusu kumaşın tamamını ve yurt içinden temin edilen diğer eşyaları kullanmak suretiyle elde ettiği 800 adet pantolonu Almanya’da yerleşik XYZ firmasına A.TR dolaşım belgesi eşliğinde ihraç etmiştir. Kumaş ve Pantolona ilişkin bilgiler aşağıda verilmiştir.

Kumaşın ithalat bey. Tescil tarih = 15.10.2021

Kumaşın ithal tarihinde döviz satış kuru = 3,50 TL

Kumaşın ithal tarihinde döviz alış kuru = 3,45 TL

Kumaşın ithal tarihindeki gümrük vergisi oranı = %12

Kumaşın ithal tarihindeki KDV oranı = %8

Pantolonların İhracat Bey. tescil tarihi 31.04.2022 İhracat Bey. tescil tarihindeki döviz satış kuru 4,00 TL İhracat Bey. Tescil Tarihindeki Döviz Alış Kuru 3,95 TL Pantolonun İhracat Bey. tescil tarihinde G.V oranı %15 Pantolonun İhr. Bey. tescil tarihinde KDV oranı %18 Kumaşın İhracat Bey. tescil tarihindeki G.V. oranı %10 Kumaşın İhracat Bey. tescil tarihinde KDV Oranı %18 Pantolonların FOB İhraç Değeri 30.000 USD Yukarıdaki verilere göre ödenmesi gereken Telafi Edici Vergi ne kadardır?

**Şıklar:**

- **a)** 3.200 TL ✓
- **b)** 18.000 TL
- **c)** 3.160 TL
- **d)** 3.840 TL

**VERİLER:**

- İthal eşyası (Çin menşeli kumaş): CIF 8.000 USD, 1.200 m (DİİB ithalat tescil: 15.10.2021)
- İhraç eşyası (Almanya'ya A.TR ile 800 pantolon): FOB 30.000 USD (İhracat tescil: 31.04.2022)
- İhracat tescil tarihindeki TCMB döviz satış kuru: 4,00 TL (alış 3,95 TL)
- Kumaşın ihracat tescil tarihindeki GV oranı: %10 (ithal tarihinde %12; pantolon GV %15)

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 194 ve 2006/12 Tebliği Md. 33 gereği TEV, işlem görmüş ürünün ihracat beyannamesinin tescil tarihindeki TCMB döviz satış kuru (4,00 TL) ve ithal eşyasının (kumaş) bu tarihteki GV oranı (%10) üzerinden hesaplanır (KDV alınmaz).
2. Kumaş TL kıymeti = 8.000 USD × 4,00 TL = 32.000 TL
3. TEV = 32.000 × %10 = 3.200 TL

**SONUÇ:** 3.200 TL (a) → Doğru şık: **A) 3.200 TL**

**DAYANAK:** 4458 sayılı GK Md. 194; İhracat 2006/12 sayılı Dahilde İşleme Rejimi Tebliği Md. 33

**Python Doğrulaması:** **TAMAM** (`s046()` = `3.200 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Not:** Soru metninde ihracat tarihi '31.04.2022' yazılmış olup hesaplamayı etkilememektedir.

---

### Soru 47

**Konu:** GK 167/5-a İkametgah Nakli Kullanılmış Otomobil — Amortismanlı Vergi Hesabı

**Soru Metni:**

Hindistan’da yaşayan Abbas Uzunköprülü isimli şahıs ikametgahını Türkiye’ye kesin olarak nakletmek istemektedir. 4458 sayılı Gümrük Kanunu’nun 167/5-a maddesinde yer alan hükümlere uygun olan kullanılmış otomobilini de bedelsiz olarak ithal etmek istemektedir.

Söz konusu araç ilgili şahıs tarafından 2014 yılında yeni (sıfır) olarak 25.000 USD bedelle satın alınmış olup söz konusu fatura gümrük idaresine ibraz edilmiştir. 2018 yılı itibariyle otomobile ilişkin ithal vergi oranları;

Gümrük Vergisi Oranı = %10

KDV = %18

ÖTV = %60

Döviz Kuru = 4 TL

Diğer kıymet ve matrah unsurları dikkate alınmaksızın yukarıdaki verilere göre 2018 yılında söz konusu aracın ithal edilmek istenmesi halinde alınması gereken ithalat vergileri tutarı ne kadardır?

**Şıklar:**

- **a)** 53.840.-TL
- **b)** 44.400.-TL ✓
- **c)** 88.800.-TL
- **d)** 107.680.-TL

**VERİLER:**

- 2014 model (sıfır fatura 25.000 USD) araç, 2018 yılında GK 167/5-a ile ithal ediliyor
- Kur: 1 USD = 4 TL; GV %10, KDV %18, ÖTV %60

**ADIM ADIM ÇÖZÜM:**

1. Model yılı kıymeti = 25.000 × 4 = 100.000 TL
2. Amortisman (2014 model yılı hariç): 2015 (%20) + 2016 (%10) + 2017 (%10) + 2018 (%10) = %50 → Kıymet = 50.000 TL
3. GK 167/5-a gereği GV muaf; ÖTV = 50.000 × %60 = 30.000 TL
4. KDV = (50.000 + 30.000) × %18 = 14.400 TL
5. Toplam vergi = 30.000 + 14.400 = 44.400 TL

**SONUÇ:** 44.400 TL (b) → Doğru şık: **B) 44.400.-TL**

**DAYANAK:** 4458 sayılı GK Md. 167/5-a; 2025/06 sayılı Genelge; KDVK Md. 16/1-b; ÖTVK Md. 7/6

**Python Doğrulaması:** **TAMAM** (`s047()` = `44.400 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Genel KDV oranı %18→%20'ye yükselmiştir (2023/7346 CBK; %20 ile KDV 16.000 TL, toplam 46.000 TL olur); ayrıca binek araç ÖTV dilimleri güncellenmiştir.

---

## Ortak Veri Grubu: Sorular 48, 49

### Soru 48

**Konu:** Anti-Damping Vergisi — Maktu (Net Ton) ve Firma Belirtilmemesi (Grup 48-49) *(Ortak veri grubu: 48–49)*

**Soru Metni:**

ABC Firması ÇİN’ den 5402.33 tarife alt pozisyonunda yer alan “Poliesterden tekstüre iplik” isimli eşya ithal etmek istemektedir. Eşyanın gümrük kıymeti 100.000 USD olup aşağıda gösterilen oranlarda ithalat vergisine tabidir.

GTIP MENŞE FIRMA ADV USD /TON – CIF % Sunflag 6.88 % TAYLAND Diğerleri 37,69% Co. Ltd 268 USD/ton ÇİN 5402.33 Diğerleri 351 USD/ton Hualon 35,97% VİETNAM Diğerleri 72,56% Gümrük Vergisi = %4 KDV = %8 Kur = 15 TL Eşyanın Brüt Ağırlığı = 22.000.-kg Eşyanın Net Ağırlığı = 20.000.-kg Yukarıdaki verilere göre söz konusu eşyadan alınması gereken Anti-Damping Vergisi ne kadardır?

**Şıklar:**

- **a)** 5.360 TL
- **b)** 105.300 TL ✓
- **c)** 80.400 TL
- **d)** 7.020 TL
- **e)** 115.830 TL

**VERİLER:**

- 5402.33 Poliesterden tekstüre iplik, Menşe: Çin, CIF: 100.000 USD
- Çin ADV oranları: Co. Ltd 268 USD/ton, Diğerleri 351 USD/ton (firma belirtilmemiş)
- Brüt ağırlık: 22.000 kg; Net ağırlık: 20.000 kg (20 ton); Kur: 15 TL

**ADIM ADIM ÇÖZÜM:**

1. Üretici firma belirtilmediği için Çin 'Diğerleri' oranı (351 USD/ton) uygulanır.
2. Maktu ADV net ağırlık (20 ton) üzerinden hesaplanır: 20 × 351 = 7.020 USD
3. TL karşılığı = 7.020 × 15 = 105.300 TL

**SONUÇ:** 105.300 TL (b) → Doğru şık: **B) 105.300 TL**

**DAYANAK:** 3577 sayılı İthalatta Haksız Rekabetin Önlenmesi Hakkında Kanun ve ilgili Tebliğ

**Python Doğrulaması:** **TAMAM** (`s048()` = `105.300 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 49

**Konu:** Toplam İthalat Vergileri Hesabı — GV + ADV + KDV (Grup 48-49) *(Ortak veri grubu: 48–49)*

**Soru Metni:**

Yukarıdaki verilere göre söz konusu eşyadan alınması gereken ithalat vergileri tutarı ne kadardır?

**Şıklar:**

- **a)** 190.588,80 TL
- **b)** 298.524 TL ✓
- **c)** 271.632 TL
- **d)** 192.381,60 TL
- **e)** 309.896,40 TL

**VERİLER:**

- Soru 48 verileri: CIF = 100.000 USD × 15 TL = 1.500.000 TL
- GV: %4, ADV: 105.300 TL, KDV: %8

**ADIM ADIM ÇÖZÜM:**

1. Gümrük Kıymeti = 100.000 × 15 = 1.500.000 TL
2. GV = 1.500.000 × %4 = 60.000 TL
3. ADV = 105.300 TL
4. KDV Matrahı = 1.500.000 + 60.000 + 105.300 = 1.665.300 TL → KDV = 1.665.300 × %8 = 133.224 TL
5. Toplam İthalat Vergileri = 60.000 + 105.300 + 133.224 = 298.524 TL

**SONUÇ:** 298.524 TL (b) → Doğru şık: **B) 298.524 TL**

**DAYANAK:** 4458 sayılı GK; 3577 sayılı Kanun; 3065 sayılı KDVK Md. 21

**Python Doğrulaması:** **TAMAM** (`s049()` = `298.524 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 10.07.2023 tarihli 7346 sayılı CBK ile %8 olan indirimli KDV oranı %10'a yükselmiştir (%10 ile KDV 166.530 TL, toplam vergiler 331.830 TL olur).

---

### Soru 50

**Konu:** ÖTV (III) Sayılı Liste (B) Cetveli — Makaron İthalatı

**Soru Metni:**

ÖTV Kanunu III sayılı listenin (B) Cetvelinde yer alan 100 paket (her bir pakette 100 adet) makaron bulunmaktadır) 4813.10 tarife alt pozisyonunda yer alan “Makaron” ticari isimli eşyanın gümrükte beyan edilen toplam CIF Kıymeti 1.000.-TL, perakende satış fiyatı ise paket başına 20.-TL dir.

Söz konusu eşyanın nisbi ÖTV oranı “0”, Asgari maktu vergi tutarı 0,05.-TL’dir. Yukarıdaki verilere göre ithalat işlemi sırasında ödenmesi gereken ÖTV tutarı ne kadardır?

**Şıklar:**

- **a)** 500 TL ✓
- **b)** 100 TL
- **c)** 5.000 TL
- **d)** Makarona ilişkin ÖTV, perakende satış sırasında doğduğundan ithalat işlemi sırasında ÖTV ödenmez.

**VERİLER:**

- 4813.10 Makaron: 100 paket × 100 adet = 10.000 adet
- CIF: 1.000 TL; Perakende satış fiyatı: 20 TL/paket (2.000 TL)
- Nispi ÖTV: 0; AMV: 0,05 TL/adet (Maktu vergi: 0)

**ADIM ADIM ÇÖZÜM:**

1. ÖTVK Md. 3/d gereği ithalatta ÖTV, gümrük yükümlülüğünün doğmasıyla birlikte ithalat aşamasında doğar.
2. Nispi ÖTV = 2.000 × %0 = 0 TL
3. AMV = 10.000 adet × 0,05 TL = 500 TL
4. Ödenecek ÖTV = max(0, 500) = 500 TL

**SONUÇ:** 500 TL (a) → Doğru şık: **A) 500 TL**

**DAYANAK:** 4760 sayılı ÖTVK Md. 3/d, 11/2-b ve (III) Sayılı Liste (B) Cetveli; ÖTV (III) Sayılı Liste Uygulama Genel Tebliği

**Python Doğrulaması:** **TAMAM** (`s050()` = `500 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** İthalatta ÖTV doğması ve adet × AMV yöntemi aynıdır; güncel AMV tutarı Yİ-ÜFE ile güncellenmektedir.

> **Not:** Kaynak çözümde maktu paket hesabı açıklamasında '10.000 Gram / 50' yazım hatası vardır (10.000 adet / 50 olmalıdır); maktu vergi 0 olduğundan sonucu etkilemez.

---

### Soru 51

**Konu:** GK 235/1-c İdari Para Cezası — Gümrüklenmiş Değer (Damga Vergisi Hariç)

**Soru Metni:**

Gümrük Müfettişlerince M.A. firmasının sonradan kontrolü sırasında ilgili firma adına Mersin Gümrük Müdürlüğünce tescilli serbest dolaşıma giriş beyannamesinde ilgili Tebliğ uyarınca CE uygunluk belgesi ile ithal edilebilecek eşyasını yanlış tarife vermek suretiyle uygunluk belgesine tabi değilmiş gibi göstermek suretiyle serbest dolaşıma soktuğu tespit edilmiştir. Gümrük Yönetmeliğinin 181. Maddesi uyarınca Mersin Gümrük Müdürlüğü ilgili kuruma bilgi vermek suretiyle yükümlüyü ilgili kuruma yönlendirmiş ve kurum tarafından yapılan denetim olumsuz sonuçlanmıştır.

Yapılan tespit ve kurum denetiminin olumsuz sonuçlanması neticesinde Gümrük Kanunu’nun 235/1-c maddesi uyarınca ilgili firmaya para cezası uygulanmıştır.

Söz konusu eşyanın kıymeti ve vergi tutarları aşağıda gösterilmiştir. CIF Kıymet = 150.000 TL Gümrük vergisi = 15.000 TL

Damga Vergisi = 100 TL

ÖTV = 16.000 TL

KDV = 24.000 TL

Yukarıdaki verilere göre firmaya uygulanması gereken para cezası tutarı ne kadardır?

**Şıklar:**

- **a)** 410.200 TL
- **b)** 410.000 TL ✓
- **c)** 110.000 TL
- **d)** 1.640.000 TL

**VERİLER:**

- CE uygunluk belgesi olmadan ithalat, kurum denetimi olumsuz → GK 235/1-c cezası
- CIF: 150.000 TL; GV: 15.000 TL; ÖTV: 16.000 TL; KDV: 24.000 TL
- Damga Vergisi: 100 TL (gümrük vergileri tanımına girmez)

**ADIM ADIM ÇÖZÜM:**

1. Damga vergisi GK Md. 3/8-9 kapsamındaki gümrük vergileri tanımında yer almadığından gümrüklenmiş değere dahil edilmez.
2. Gümrüklenmiş Değer = 150.000 + 15.000 + 16.000 + 24.000 = 205.000 TL
3. GK Md. 235/1-c cezası = Gümrüklenmiş Değerin 2 katı = 205.000 × 2 = 410.000 TL

**SONUÇ:** 410.000 TL (b) → Doğru şık: **B) 410.000 TL**

**DAYANAK:** 4458 sayılı GK Md. 3/8-9, 235/1-c; Gümrük Yönetmeliği Md. 181

**Python Doğrulaması:** **TAMAM** (`s051()` = `410.000 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 52

**Konu:** Hariçte İşleme Rejimi — İthalat Vergileri Fark Hesabı (GK Md. 141)

**Soru Metni:**

XYZ firması serbest dolaşımda bulunan “kumaş” ticari isimli eşyasını hariçte işleme rejimi kapsamında “takım elbise” yaptırmak üzere 13.08.2017 tarihinde Çin’e göndermiştir.

Takım elbiseler imali tamamlanarak Türkiye Gümrük Bölgesine sevk edilmiş 15.02.2018 tarihinde de serbest dolaşıma giriş beyannamesi tescil edilmiştir. Kumaş ve takım elbiseye ilişkin kıymet ve vergi oranları aşağıda gösterilmiştir.

Kumaşın Gümrük Kıymeti = 20.000 TL

Kumaşın Geçici ihraç tarihindeki G.V. oranı = %8 Takım elbisenin G.V. oranı = %10 Takım elbisenin Gümrük Kıymeti = 50.000 TL Her iki eşyanın KDV Oranı = %8 Takım elbisenin ithal tarihindeki kumaşın G.V. oranı = %6 Diğer matrah ve kıymet unsurları dikkate alınmaksızın yukarıdaki verilere göre takım elbisenin serbest dolaşıma girişi halinde alınması gereken ithalat vergileri tutarı ne kadardır?

**Şıklar:**

- **a)** 9.400 TL
- **b)** 6.504 TL ✓
- **c)** 8.200 TL
- **d)** 6.072 TL

**VERİLER:**

- Geçici ihraç eşyası (kumaş): Gümrük kıymeti 20.000 TL; geçici ihraç GV %8; ithal tarihindeki GV %6
- İşlem görmüş ürün (takım elbise): Gümrük kıymeti 50.000 TL; GV %10
- Her iki eşya için KDV: %8

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 141 gereği işlem görmüş ürünün vergilerinden, geçici ihracat eşyasının işlem görmüş ürünün serbest dolaşıma giriş beyannamesi tescil tarihindeki unsurlarına (%6 GV) göre hesaplanan vergileri indirilir.
2. Takım elbise: GV = 50.000 × %10 = 5.000 TL; KDV = 55.000 × %8 = 4.400 TL → Toplam = 9.400 TL
3. Kumaş (15.02.2018 oranlarıyla): GV = 20.000 × %6 = 1.200 TL; KDV = 21.200 × %8 = 1.696 TL → Toplam = 2.896 TL
4. Ödenecek Net Vergi = 9.400 − 2.896 = 6.504 TL

**SONUÇ:** 6.504 TL (b) → Doğru şık: **B) 6.504 TL**

**DAYANAK:** 4458 sayılı GK Md. 141

**Python Doğrulaması:** **TAMAM** (`s052()` = `6.504 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 10.07.2023 tarihli 7346 sayılı CBK ile tekstil/konfeksiyondaki %8 indirimli KDV oranı %10'a yükselmiştir (%10 ile net KDV 3.380 TL, toplam vergi 7.180 TL olur). GK Md. 141 kuralı değişmemiştir.

---

### Soru 53

**Konu:** Tam Muafiyet Geçici İthal Taşıt İhlali — GK 238/1-b Ceza ve Uzlaşma

**Soru Metni:**

Almanya’da yerleşik Hans Fallada isimli şahıs Almanya’da kendi adına kayıtlı taşıtını Tam muafiyet suretiyle geçici ithalat rejimi kapsamında TGB’ye getirmiştir.

Aracın Türkiye'den çıkışı sırasında, trafik polisleri tarafından yapılan kontrolde; söz konusu şahsın özel kullanıma mahsus taşıtını Alanya’ya yine turistik amaçlı gelen turistlere ticari amaçla kiraya verdiği tespit edilmiş ve yapılan işleme ait tutanak ve araç en yakın gümrük idaresine teslim edilmiştir.

Söz konusu araca ilişkin vergi oranları aşağıda gösterilmiştir.

Taşıtın Gümrük Kıymeti = 100.000.TL

Gümrük vergisi oranı = %10

ÖTV Oranı = %60

KDV = %18

Yukarıdaki verilere göre Gümrük Kanunu uyarınca söz konusu araca uygulanacak ceza ve uzlaşma başvurusu ile ilgili aşağıdakilerden hangisi doğrudur?

**Şıklar:**

- **a)** Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır ✓
- **b)** Ceza 7.450 TL – Uzlaşma 3 ay içinde sonuçlandırılır
- **c)** Ceza 26.920 TL – Uzlaşma 45 gün içinde sonuçlandırılır
- **d)** Ceza 259.600 TL – Uzlaşma 45 içinde sonuçlandırılır
- **e)** Söz konusu aracı TGB dışında yerleşik kişiler kullandığından herhangi bir cezaya hükmedilmez.

**VERİLER:**

- Tam muafiyetli geçici ithal özel kullanıma mahsus taşıt kiraya verilmiş; çıkışta tespit edilip gümrük gözetimine alınmış
- Taşıt gümrük kıymeti: 100.000 TL; GV: %10, ÖTV: %60, KDV: %18

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 238/1-b: Tam muafiyetli özel taşıt rejim ihlalinde gümrük vergileri tutarının 1/4'ü İPC verilir.
2. Geçici İthal Edilen Kara Taşıtlarına İlişkin GGT gereği taşıt gümrük gözetimine alındığı için ÖTV dahil edilmez.
3. GV = 100.000 × %10 = 10.000 TL; KDV = 110.000 × %18 = 19.800 TL → Vergiler = 29.800 TL
4. Ceza = 29.800 / 4 = 7.450 TL
5. Gümrük Uzlaşma Yönetmeliği Md. 7/8: Çıkış sırasında tespit edilen kişisel kullanıma mahsus taşıt ihlallerinde 10.000 TL sınırı uygulanmaz, uzlaşma talebi derhal sonuçlandırılır.

**SONUÇ:** Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır (a) → Doğru şık: **A) Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır**

**DAYANAK:** 4458 sayılı GK Md. 238/1-b; Geçici İthal Edilen Kara Taşıtlarına İlişkin GGT; Gümrük Uzlaşma Yönetmeliği Md. 7/8

**Python Doğrulaması:** **TAMAM** (`s053()` = `Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** GK 238/1-b (1/4 ceza) ve Uzlaşma Yönetmeliği Md. 7/8 (derhal sonuçlandırma) halen geçerlidir; ancak genel KDV oranı %18→%20 olduğundan güncel oranla vergiler 32.000 TL, 1/4 ceza 8.000 TL olur.

---

### Soru 54

**Konu:** Gümrük Kıymeti — GK Md. 27 ve 28 Unsurları

**Soru Metni:**

Aşağıdaki veriler çerçevesinde, gümrük kıymetini TL cinsinden hesaplayınız. (Döviz kuru: 1 ABD Doları = 5 TL) I. Yükümlü (A), Çin’den 1.000 USD fiyat ile FOB teslim şekline göre bir makine satın almıştır.

II. Söz konusu makine Türkiye’de bulunan (Z) Mühendislik firması tarafından 1.000 TL karşılığında dizayn edilmiş ve dizayna ilişkin çizimler Çin’e gönderilerek, üretim bu çizimlere göre yapılmıştır.

III. Eşyanın nakliye sırasında zarar görmemesi için 200 ABD Doları tutarında özel koruyucu ambalaj Yükümlü (A) tarafından yine Çin’den satın alınarak bedelsiz olarak ithal eşyasının satıcısına teslim edilmiştir.

IV. İthal eşyasının Türkiye'de çoğaltılması hakkı için 500 ABD Doları ödeme yapılmıştır. V. Eşyanın Çin’deki ihraç limanından Türkiye’ye taşınması için 250 ABD Doları nakliye gideri, 50 ABD Doları sigorta bedeli ödenmiştir.

VI. İthalattan sonra eşyanın İstanbul’dan Ankara’da bulunan tesise kadar taşınma için 1.000 TL ödenmiştir.

VII. İthalatçı bu ithalatla ilgili olarak ayrıca, 300 TL Türkiye’deki giriş limanında ardiye ücreti ödemiştir.

VIII. Gümrük işlemleri için gümrük müşavirine 700 TL ödenmiştir.

**Şıklar:**

- **a)** 7.500 ✓
- **b)** 7.800
- **c)** 8.100
- **d)** 8.500
- **e)** 10.000

**VERİLER:**

- Kur: 1 USD = 5 TL
- Dahil: FOB 1.000 USD, Çin'den alınıp bedelsiz verilen koruyucu ambalaj 200 USD, nakliye 250 USD, sigorta 50 USD
- Hariç: Türkiye'de dizayn 1.000 TL, Türkiye'de çoğaltma hakkı 500 USD, ithalat sonrası taşıma 1.000 TL, giriş limanı ardiye 300 TL, müşavirlik 700 TL

**ADIM ADIM ÇÖZÜM:**

1. GK Md. 27/1-b-iv: Türkiye'de yapılan dizayn eklenmez. GK Md. 28/1-c: Türkiye'de çoğaltma hakkı eklenmez.
2. İthalat sonrası iç taşıma, giriş limanı ardiye ve gümrük müşavirliği ücretleri yurt içi gider olduğundan eklenmez (GK Md. 28).
3. Gümrük Kıymeti = (1.000 + 200 + 250 + 50) × 5 = 1.500 × 5 = 7.500 TL

**SONUÇ:** 7.500 TL (a) → Doğru şık: **A) 7.500**

**DAYANAK:** 4458 sayılı GK Md. 24, 27/1-a-iii, 27/1-b-iv, 27/1-e, 28

**Python Doğrulaması:** **TAMAM** (`s054()` = `7.500 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 55

**Konu:** Gümrük Kıymeti — EXW, Yurt Dışı İç Nakliye, Satın Alma Komisyonu, Montaj

**Soru Metni:**

Aşağıdaki veriler çerçevesinde, gümrük kıymetini TL cinsinden hesaplayınız. (Döviz kuru: 1 ABD Doları = 5 TL)

I. Türkiye’de yerleşik (A) firması mobilya sektöründe faaliyet göstermektedir. Bu firma ABD’de yerleşik (X) firması ile yeni geliştirilmiş bir makinenin satın alınması hususunda anlaşmıştır. Eşya EXW teslim şekline göre satın alınmış olup mal bedeli 100.000.- ABD Dolarıdır.

II. Eşya ABD’de fabrikada teslim alınmış, fabrikadan limana kadar nakliye için 300 ABD Doları ödenmiştir.

III. (A) firması eşyanın Türkiye’de Mersin limanına kadar nakliyesi için 900 ABD Doları, eşyanın nakliye sigortası bedeli olarak da 100 ABD Doları ödemiştir

IV. İthalatçı (A) firması ABD’de bulunan temsilcisine kıymeti belirlenecek eşyanın satın alınmasında yurtdışında verdiği temsil hizmeti karşılığında 2.000 ABD Doları ödemiştir.

V. Eşya bedeli, mal mukabili olarak ödenmekte olup (A) firması 30.000 TL Kaynak Kullanımını Destekleme Fonu ödemiştir.

VI. Söz konusu makine demonte vaziyette Türkiye’ye getirilecek, daha sonra (X) firması teknisyenleri tarafından (A) firmasının fabrikasında montajı yapılacaktır. Montaj bedeli olarak, montajın ardından 5.000 USD ödenecektir.

VII. Eşyanın ithaline kadar boşaltma limanında antrepoda depolanması nedeniyle, beyannamenin tescil tarihine kadar 500 TL ardiye ücreti ödenmiştir, tescil tarihinden sonra eşyanın depolanması için ayrıca 500 TL daha ödenmiş

VIII. Eşyanın gümrük işlemleri ile ilgili olarak, beyanname tescilinden önce gümrük personelince yapılan fazla mesai nedeniyle 100.- TL fazla mesai ücreti ödenmiştir.

**Şıklar:**

- **a)** 506.500 ✓
- **b)** 542.600
- **c)** 546.500
- **d)** 571.500
- **e)** 572.600

**VERİLER:**

- Kur: 1 USD = 5 TL
- Dahil: EXW 100.000 USD, ABD fabrika-liman nakliye 300 USD, Mersin'e nakliye 900 USD, sigorta 100 USD
- Hariç: ABD'deki satın alma temsilcisine 2.000 USD, KKDF 30.000 TL, ithalat sonrası montaj 5.000 USD, antrepo ardiye (500+500 TL), fazla mesai 100 TL

**ADIM ADIM ÇÖZÜM:**

1. TGB giriş limanına kadar tüm nakliye (ABD içi 300 USD + deniz 900 USD) ve sigorta (100 USD) kıymete eklenir (GK Md. 27/1-e).
2. Satın alma komisyonu (2.000 USD, GK 27/1-a-i), KKDF (30.000 TL, GK 28/1-f), ithalat sonrası montaj (5.000 USD, GK 28/1-b), ardiye ve fazla mesai hariç tutulur.
3. Gümrük Kıymeti = (100.000 + 300 + 900 + 100) × 5 = 101.300 × 5 = 506.500 TL

**SONUÇ:** 506.500 TL (a) → Doğru şık: **A) 506.500**

**DAYANAK:** 4458 sayılı GK Md. 24, 27/1-a-i, 27/1-e, 28

**Python Doğrulaması:** **TAMAM** (`s055()` = `506.500 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 56

**Konu:** Gümrük Kıymeti — Bedelsiz Sağlanan Araçlar, Yurt Dışı Mühendislik, Faiz, Satış Komisyonu

**Soru Metni:**

Aşağıdaki veriler çerçevesinde, gümrük kıymetini TL cinsinden hesaplayınız. (Döviz kuru: 1 ABD Doları = 5 TL)

I. (X) firması ABD’de muhtelif araçların modifikasyonu işiyle uğraşmaktadır. Türkiye’de bulunan (A) firması, yine ABD’de bulunan (Y) firmasından, tanesi 20.000 ABD Dolarına satın aldığı 10 adet arazi aracını, modifiye edilmesi için, bedelsiz olarak (X) firmasına göndermiştir.

II. (X) firması bu araçlara, zorlu arazi koşullarında kullanılmalarını kolaylaştıran ve dayanıklılıklarını artıran modifikasyonlar yapmış, bu işlemler için (A) firmasından araç başına 1.000 ABD Doları ücret almıştır.

III. (X) firmasının yaptığı modifikasyon çalışmaları için, (A) firması, ABD’de bulunan (Z) firmasından mühendislik hizmeti almıştır. Mühendislik çalışmasına ilişkin çizimler (Z) firması tarafından, doğrudan (X) firmasına bedelsiz olarak gönderilmiştir. (A) firması bu hizmetler karşılığında (Z) firmasına 5.000 ABD Doları ödemiştir.

IV. (A) firması ithal ettiği araçları, ithalattan sonra araç kiralama hizmetleri kapsamında kullanacak olup, araç kiralama hizmetlerini sunduğu ticari isim hakkı için, ABD’de yerleşik isim hakkı sahibi (V) firmasına, yıllık 10.000 ABD Doları lisans ücreti ödemektedir.

V. (A) firması, (X) firmasına mal bedelini, araçların Türkiye’ye sevk tarihinden itibaren üç ay sonra ödeyecek olup, bu süre için aylık %1 faiz ödenecektir. Söz konusu faiz ödemesine ilişkin olarak yazılı bir anlaşma yapılmış olup, faiz oranı o tarihte geçerli bulunan cari faiz oranlarını aşmamaktadır.

VI. (A) firması ayrıca (X) firmasının işlemlere aracılık eden komisyoncusuna da 1.000 ABD Doları ödemiştir

VII. Araçların Türkiye’ye taşınmasına ilişkin toplam navlun ve sigorta gideri 5.000 ABD Doları tutmuştur.

**Şıklar:**

- **a)** 155.000
- **b)** 1.100.000
- **c)** 1.105.000 ✓
- **d)** 1.110.000
- **e)** 1.155.000

**VERİLER:**

- Kur: 1 USD = 5 TL
- Dahil: 10 araç × 20.000 USD = 200.000 USD (bedelsiz sağlanan), modifikasyon 10 × 1.000 = 10.000 USD, ABD'de mühendislik 5.000 USD, satış komisyonu 1.000 USD, navlun+sigorta 5.000 USD
- Hariç: İthalat sonrası kiralama için isim hakkı lisansı 10.000 USD, yazılı anlaşmalı cari faizi aşmayan %1/ay vade faizi

**ADIM ADIM ÇÖZÜM:**

1. Bedelsiz sağlanan araç bedeli (200.000 USD, GK 27/1-b-i), modifikasyon (10.000 USD), yurt dışı mühendislik (5.000 USD, GK 27/1-b-iv), ihracatçının satış komisyonu (1.000 USD, GK 27/1-a-i) ve navlun-sigorta (5.000 USD, GK 27/1-e) eklenir.
2. İthalat sonrası araç kiralama hizmeti için ödenen ticari isim hakkı (satış koşulu değil) ve yazılı anlaşmaya dayalı cari oranı aşmayan vade faizi (GK 28/1-ç) hariç tutulur.
3. Gümrük Kıymeti = (200.000 + 10.000 + 5.000 + 1.000 + 5.000) × 5 = 221.000 × 5 = 1.105.000 TL

**SONUÇ:** 1.105.000 TL (c) → Doğru şık: **C) 1.105.000**

**DAYANAK:** 4458 sayılı GK Md. 24, 27/1-a-i, 27/1-b-i, 27/1-b-iv, 27/1-c, 27/1-e, 28/1-ç; GY Md. 53, 56

**Python Doğrulaması:** **TAMAM** (`s056()` = `1.105.000 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

## Ortak Veri Grubu: Sorular 57, 58

### Soru 57

**Konu:** İGV hesabı ve 474 sayılı Kanun tavanı (A.TR + 3. ülke menşeli) *(Ortak veri grubu: 57–58)*

**Soru Metni:**

Türkiye’de yerleşik (A) Firması, Almanya’da yerleşik (Y) firmasından 1.000 EUR EXW bedelle valf ithalatı yapmaktadır. Ürünler Malezya menşeli olup ayrıca A.TR dolaşım Belgesi mevcuttur. 100 EUR navlun, 5 EUR sigorta bedeli ödenmiştir. Ürünlerin (Y) firmasının fabrikasından Hamburg limanına taşınması içinde 100 EUR nakliye ödemesi yapılmıştır. Eşyaların varış limanına ulaşmasından sonra beyanname tescil tarihine kadar geçen süre içinde 15.000 TL tahmil tahliye, 5000 TL+KDV acente ücreti ödemiştir.

Ürünlere ait G.V oranları aşağıda gösterildiği şekildedir. G.V (474 Sayılı Tarife cetveli hakkında kanuna göre) : %10 G.V (İthalat rejim kararına göre) : %5 İLAVE GÜMRÜK VERGİSİ : %20 KATMA DEĞER VERGİSİ : %20 Yukarıda verilen bilgilere istinaden ödenmesi gereken İGV’yi TL cinsinden hesaplayınız. (1 EUR =15 TL)

**Şıklar:**

- **a)** 3.615
- **b)** 2.711,25
- **c)** 16.575
- **d)** 1.807,5 ✓
- **e)** 4.518,75

**VERİLER:**

- Mal bedeli: 1.000 EUR EXW
- Fabrika-Hamburg limanı nakliye: 100 EUR
- Navlun: 100 EUR, Sigorta: 5 EUR
- Menşe: Malezya, Belge: A.TR (Almanya'dan)
- Yurt içi: 15.000 TL tahmil tahliye, 5.000 TL+KDV acente
- 474 s. Kanun GV: %10, İRK GV: %5, İGV: %20, KDV: %20
- Kur: 1 EUR = 15 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti (İGV matrahı) = (1.000 + 100 + 100 + 5) × 15 = 18.075 TL
2. A.TR ile gelen 3. ülke (Malezya) menşeli eşyadan İGV tahsil edilir (3351 s. Karar m. 2/2)
3. Soru dönemi 3351 s. Karar m. 2/3 tavanı: 474 (%10) × 1,50 = %15
4. İRK GV (%5) + İGV (%20) = %25 > %15 olduğundan uygulanacak İGV = %15 − %5 = %10
5. İGV = 18.075 × %10 = 1.807,50 TL

**SONUÇ:** 1.807,50 TL (d şıkkı) → Doğru şık: **D) 1.807,5**

**DAYANAK:** GK m. 27/1-e; 3351 sayılı İGV Kararı m. 2/2 ve m. 2/3 (eski metin)

**Python Doğrulaması:** **TAMAM** (`s057()` = `1.807,50 TL` → eşleşen şık: **D**, beklenen şık: **D**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 31.12.2023 tarihli 8044 sayılı CK ile değişik 3351 s. Karar m. 2/3 uyarınca tavan, 474 sayılı Kanun haddinin '50'ye kadar yükseltilmiş ya da %50 artırılmış düzeyinden daha fazla olanı'dır (%10 için %50 > %15 olduğundan tavan %50'dir). Güncel kurala göre İRK GV (%5) + İGV (%20) = %25 ≤ %50 olduğundan İGV kısıtlanmaz ve %20 (3.615 TL, a şıkkı) uygulanır.

> **Not:** A.TR nedeniyle fiilen GV tahsil edilmemesine rağmen, soru dönemi uygulamasında 3351 s. Karar m. 2/3 tavan hesabında İRK'daki GV oranı (%5) tavan (%15) içinden düşülerek İGV %10 alınmıştır.

---

### Soru 58

**Konu:** İthalatta KDV hesabı (A.TR + İGV + KDV'li/KDV'siz yurt içi gider) *(Ortak veri grubu: 57–58)*

**Soru Metni:**

Bir önceki soruda verilen bilgilere istinaden ödenmesi gereken KDV’yi TL cinsinden hesaplayınız.

**Şıklar:**

- **a)** 6.976,50 ✓
- **b)** 7.157,25
- **c)** 7.338
- **d)** 7.976,25
- **e)** 8.157,25

**VERİLER:**

- Soru 57 verileri: Gümrük kıymeti 18.075 TL, A.TR mevcut
- İGV: 1.807,50 TL (Soru 57)
- Tahmil tahliye: 15.000 TL (tescil öncesi, KDV'siz)
- Acente ücreti: 5.000 TL + KDV
- KDV oranı: %20

**ADIM ADIM ÇÖZÜM:**

1. A.TR dolaşım belgesi bulunduğundan GV = 0 TL
2. İGV = 1.807,50 TL (Soru 57)
3. Tahmil tahliye (15.000 TL) KDV matrahına eklenir; +KDV faturalı acente (5.000 TL) eklenmez
4. KDV matrahı = 18.075 + 0 + 1.807,50 + 15.000 = 34.882,50 TL
5. KDV = 34.882,50 × %20 = 6.976,50 TL

**SONUÇ:** 6.976,50 TL (a şıkkı) → Doğru şık: **A) 6.976,50**

**DAYANAK:** 3065 sayılı KDVK m. 21/a-b-c; 1/95 sayılı OKK; 3351 sayılı İGV Kararı m. 2/2-3

**Python Doğrulaması:** **TAMAM** (`s058()` = `6.976,50 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 8044 sayılı CK (31.12.2023) ile değişik 3351 s. Karar m. 2/3 uyarınca İGV tavanı %50 olduğundan İGV %20 (3.615 TL) alınır; güncel kurala göre KDV matrahı 18.075 + 3.615 + 15.000 = 36.690 TL ve KDV (%20) = 7.338 TL (c şıkkı) olur.

---

### Soru 59

**Konu:** Yatırım Teşvik Belgesi kapsamında vergi muafiyetleri (GV, İGV, KDV, KKDF, EMY)

**Soru Metni:**

Yükümlü (M) Firması, Almanya’da yerleşik (X) firmasından Çin menşeli 100.000 USD CİF bedelle makine satın almıştır. Ödeme şekli mal mukabili olup eşya ile ilgili %6 KKDF mevcuttur. Söz konusu makineye ait ithalat rejim kararında yer alan vergi oranları G.V. %6,5 – İGV %10 – EMY %30 – KDV %1 dir.

Eşya ile ilgili A.TR dolaşım belgesi mevcut değildir. Çin menşeli ürünler de ayrıca EMY mevcuttur. İthalat esnasında menşe belgesi de ibraz edilmemiştir. Firmanın bu makine ile ilgili yatırım teşvik belgesi mevcuttur. Ayrıca KDV Muafiyet yazısıda vardır.

Söz konusu firma yukarıda verilen bilgiler çerçevesinde serbest dolaşıma giriş beyannamesi açtığı zaman gümrükte ödeyeceği vergiler toplamı aşağıdakilerden hangisidir?

**Şıklar:**

- **a)** 6.500 USD
- **b)** 10.000 USD
- **c)** 16.500 USD
- **d)** 30.000 USD ✓
- **e)** 46.500 USD

**VERİLER:**

- CIF: 100.000 USD (Çin menşeli makine, Almanya'dan)
- Mal mukabili ödeme (KKDF %6); A.TR ve menşe belgesi yok
- GV %6,5, İGV %10, EMY %30, KDV %1
- Yatırım Teşvik Belgesi (YTB) ve KDV muafiyet yazısı mevcut

**ADIM ADIM ÇÖZÜM:**

1. YTB kapsamında GV muafiyeti vardır → GV = 0 USD
2. GV muafiyeti olan eşya İGV'den de muaftır (3351 s. Karar m. 4/6) → İGV = 0 USD
3. KDV muafiyet yazısı mevcuttur (KDVK m. 13/d) → KDV = 0 USD
4. YTB kapsamı ithalat KKDF'den muaftır → KKDF = 0 USD
5. EMY, YTB muafiyeti kapsamında değildir → 100.000 × %30 = 30.000 USD

**SONUÇ:** 30.000 USD (d şıkkı) → Doğru şık: **D) 30.000 USD**

**DAYANAK:** 3305 s. Karar (güncel: 2025/9903 s. CK m. 13); 3351 s. İGV Kararı m. 4/6; KDVK m. 13/d; KKDF Kararı

**Python Doğrulaması:** **TAMAM** (`s059()` = `30.000 USD` → eşleşen şık: **D**, beklenen şık: **D**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 3305 sayılı Karar, 29.05.2025 tarihli 9903 sayılı Yatırımlarda Devlet Yardımları Hakkında Karar ile yürürlükten kaldırılmıştır; ancak 9903 s. Karar (m. 13) kapsamında da GV, İGV, KDV ve KKDF muafiyeti devam etmekte, EMY muafiyeti bulunmamaktadır (sonuç 30.000 USD değişmez).

---

### Soru 60

**Konu:** YTB kapsamında GV muafiyeti sağlanmayan makine listesi (3305 Ek-8 / 9903 Ek-4)

**Soru Metni:**

Yükümlü (M.A), Rusya’da yerleşik (X) firmasından Çin menşeli 50.000 USD CİF bedelle 2 adet Forklift satın almıştır. Söz konusu eşyaya ait evraklar gümrük müşaviri M.G. tarafından incelendiğinde 10.000 usd navlun bedeli 5.000 usd sigorta bedeli ödendiği anlaşılmıştır.

Makineye ait ithalat rejim kararında yer alan vergi oranları G.V. %6,5 – İGV %20 – KDV %1’dir. Firmanın bu forklift ile ilgili yatırım teşvik belgesi mevcuttur. Ayrıca söz konusu eşya 3305 sayılı yatırımlarda devlet yardımları hakkında kararın ek-8 sayılı listesinde yer almaktadır. Firmanın KDV istisna yazısı da mevcuttur.

Söz konusu firma yukarıda verilen bilgiler çerçevesinde eşya ile ilgili serbest dolaşıma giriş beyannamesi açtığı zaman gümrükte ödeyeceği vergiler toplamı aşağıdakilerden hangisidir?

**Şıklar:**

- **a)** Yatırım teşvik belgesi kapsamında yapılan ithalat olduğu için vergiler toplamı sıfırdır.
- **b)** 6.500 USD
- **c)** 10.000 USD
- **d)** 13.250 USD ✓
- **e)** 13.882.50 USD

**VERİLER:**

- CIF: 50.000 USD (2 adet forklift, Çin menşeli, Rusya'dan)
- Navlun 10.000 USD, Sigorta 5.000 USD (CIF bedele dahildir)
- GV %6,5, İGV %20, KDV %1
- YTB ve KDV istisna yazısı mevcut; eşya 3305 s. Karar Ek-8 listesinde

**ADIM ADIM ÇÖZÜM:**

1. Teslim şekli CIF olduğundan navlun ve sigorta 50.000 USD'ye ayrıca eklenmez
2. 3305 s. Karar Ek-8 listesinde yer alan eşyaya GV muafiyeti uygulanmaz; dolayısıyla İGV muafiyeti de yoktur
3. KDV istisna yazısı bulunduğundan KDV istisnası geçerlidir → KDV = 0
4. GV = 50.000 × %6,5 = 3.250 USD; İGV = 50.000 × %20 = 10.000 USD
5. Toplam vergi = 3.250 + 10.000 = 13.250 USD

**SONUÇ:** 13.250 USD (d şıkkı) → Doğru şık: **D) 13.250 USD**

**DAYANAK:** 3305 s. Karar m. 9 ve Ek-8 (güncel: 2025/9903 s. CK m. 13/2 ve Ek-4); 3351 s. Karar m. 4/6; KDVK m. 13/d

**Python Doğrulaması:** **TAMAM** (`s060()` = `13.250 USD` → eşleşen şık: **D**, beklenen şık: **D**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** 29.05.2025 tarihli 9903 sayılı CK ile 3305 sayılı Karar yürürlükten kalkmış, GV muafiyeti sağlanmayan makine-teçhizat listesi Ek-8 yerine 9903 s. Karar Ek-4 (m. 13/2) olmuştur. Kural ve hesap sonucu (13.250 USD) değişmez.

---

### Soru 61

**Konu:** İşlenmiş tarım ürünlerinde tarım payı (EMY) hesabı (T2, Net kg)

**Soru Metni:**

Yükümlü (T) firması, Almanya’dan ithal ettiği alman menşeli CİF 11.000 EUR değerinde MISIR CİPSİ muhteviyatı eşyalarının ithalatını yapmak istemektedir. Eşyaya tekabül

eden tarım payı kodu: 7010’dur.

7010 kodu (T1 EUR/100 Kg = 5,50 – T2 EUR/100 Kg = 4,50)

Net: 5.500 Kg / Brüt: 5.600 kg’dır (1 EUR= 15 TL)

Yukarıdaki bilgiler eşliğinde Gümrük beyannamesinde tarım payı olarak ödenecek ek mali yükümlülük nedir?

**Şıklar:**

- **a)** 3.712,50 TL ✓
- **b)** 4545,50 TL
- **c)** 4620 TL
- **d)** 4537,50 TL
- **e)** 3.780 TL

**VERİLER:**

- Almanya'dan Alman menşeli mısır cipsi, CIF 11.000 EUR
- Tarım payı kodu: 7010 (T1 = 5,50 EUR/100 kg; T2 = 4,50 EUR/100 kg)
- Net: 5.500 kg, Brüt: 5.600 kg; 1 EUR = 15 TL

**ADIM ADIM ÇÖZÜM:**

1. AB (Almanya) kaynaklı eşyada T2 maktu tarım payı (4,50 EUR/100 kg) uygulanır
2. Brüt ağırlığa atıf olmadığından net ağırlık (5.500 kg) esas alınır
3. 100 kg birimi = 5.500 / 100 = 55
4. Tarım payı = 55 × 4,50 EUR = 247,50 EUR
5. TL karşılığı = 247,50 × 15 = 3.712,50 TL

**SONUÇ:** 3.712,50 TL (a şıkkı) → Doğru şık: **A) 3.712,50 TL**

**DAYANAK:** 3350 s. İthalat Rejimi Kararı m. 4/4 ve Ek III Sayılı Liste Tarım Payı Tablosu

**Python Doğrulaması:** **TAMAM** (`s061()` = `3.712,50 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 62

**Konu:** STA kapsamı dışında GV tahsili ve anti-dampingde menşe esası

**Soru Metni:**

Yükümlü B firması Güney Kore’den Menşe şahadetnamesi ile 20.000 USD’lik Çin menşeli plastik ham madde ithal etmek istemektedir. İthal eşyasına ilişkin vergi oranları aşağıda gösterildiği şekildedir. Söz konusu eşya için ödenmesi gereken vergiler toplamı ne kadardır?

G.V. oranı %4 GÜNEY KORE menşeli plastik ham maddeler için %6 anti damping mevcuttur

**Şıklar:**

- **a)** Gümrük vergisi ödenmeyecektir.
- **b)** 800 USD ✓
- **c)** 1.200 USD
- **d)** 2.000 USD
- **e)** 2.400 USD

**VERİLER:**

- Güney Kore'den Menşe Şahadetnamesi ile Çin menşeli plastik hammadde: 20.000 USD
- GV: %4
- Güney Kore menşeli plastik hammaddeler için %6 anti-damping mevcut

**ADIM ADIM ÇÖZÜM:**

1. Eşya Çin menşeli olduğundan TR-Güney Kore STA tercihli tarifesi uygulanmaz → GV %4 alınır
2. Anti-damping yalnızca Güney Kore menşeli eşyaya uygulandığından Çin menşeli eşyaya uygulanmaz
3. GV = 20.000 × %4 = 800 USD

**SONUÇ:** 800 USD (b şıkkı) → Doğru şık: **B) 800 USD**

**DAYANAK:** İthalat Rejimi Kararı; TR-Güney Kore STA Menşe Protokolü; 3577 sayılı Kanun

**Python Doğrulaması:** **TAMAM** (`s062()` = `800 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 63

**Konu:** DİİB kapsamında Telafi Edici Vergi (TEV) ve kendiliğinden bildirimde ceza (GK 234/5)

**Soru Metni:**

ABC firması Çin’den satın aldığı CIF 1.000 USD kıymetindeki 800 metre kumaşı Dahilde İşleme İzin Belgesi kapsamında Türkiye’ye ithal etmiştir. İlgili firma belge süresi içerisinde söz konusu kumaşın tamamını kullanmak suretiyle elde ettiği 600 adet pantolonu Almanya’da yerleşik XYZ firmasına A.TR dolaşım belgesi eşliğinde ihraç etmiştir.

Gümrük müşaviri (M.A.) sonradan yapmış olduğu kontrolde beyanname ile ilgili TEV ödenmediğini tespit etmiş ve Gümrük idaresine kendini ihbar ederek Kanunun 234/3.

Fıkrasından yararlanmak istemiştir. Kumaş ve Pantolona ilişkin bilgiler aşağıda verilmiştir. Verilen bilgiler doğrultusunda söz konusu firmanın ödemesi gereken TEV ve buna bağlı para cezasının toplam miktarı aşağıdaki hangi şıkta doğru olarak verilmiştir? (Gecikme zammı göz ardı edilmiştir.) Kumaşın ithalat bey. Tescil tarih = 18.12.2021 Kumaşın ithal tarihinde döviz satış kuru = 8,50 TL Kumaşın ithal tarihinde döviz alış kuru = 8,00 TL Kumaşın ithal tarihindeki gümrük vergisi oranı = %12 Kumaşın ithal tarihindeki KDV oranı = %8 Pantolonların İhracat Bey. Tescil tarihi = 31.06.2022 İhracat Bey. Tescil tarihindeki döviz satış kuru = 15,00 TL İhracat Bey. Tescil Tarihindeki Döviz Alış Kuru = 14,00 TL Pantolonun İhracat Bey. Tescil tarihinde G.V oranı = %15 Pantolonun İhr. Bey. Tescil tarihinde KDV oranı = %18 Kumaşın İhracat Bey. Tescil tarihindeki G.V. oranı = %10 Kumaşın İhracat Bey. Tescil tarihinde KDV Oranı = %18 Pantolonların FOB İhraç Değeri = 40.000 TL

**Şıklar:**

- **a)** 4.500 TL
- **b)** 5.850 TL
- **c)** 1.500 TL ✓
- **d)** 1950 TL
- **e)** 1.875 TL

**VERİLER:**

- İthal kumaş (Çin, DİİB): CIF 1.000 USD; ithal tarihi (18.12.2021) satış kuru 8,50 TL, GV %12, KDV %8
- İhracat (Almanya, A.TR, 600 pantolon): tescil 31.06.2022, satış kuru 15,00 TL, alış kuru 14,00 TL
- İhracat beyannamesi tescil tarihinde kumaşın GV oranı: %10, KDV: %18
- İdare tespit etmeden önce yükümlü kendiliğinden bildirmiş (gecikme zammı hariç)

**ADIM ADIM ÇÖZÜM:**

1. TEV, ithal girdinin ihracat beyannamesi tescil tarihindeki GV oranı (%10) ve TCMB döviz satış kuru (15 TL) ile hesaplanır
2. TEV matrahı = 1.000 USD × 15 TL = 15.000 TL; TEV = 15.000 × %10 = 1.500 TL (KDV alınmaz)
3. GK m. 234/5 uyarınca TEV'in idarenin tespitinden önce kendiliğinden bildirilmesi halinde cezaya hükmedilmez (ceza = 0 TL; 234/3 uygulanmaz)
4. Toplam (gecikme zammı hariç) = 1.500 TL

**SONUÇ:** 1.500 TL (c şıkkı) → Doğru şık: **C) 1.500 TL**

**DAYANAK:** GK m. 194/1-4, m. 30, m. 234/5; DİR Tebliği (2006/12) m. 33

**Python Doğrulaması:** **TAMAM** (`s063()` = `1.500 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Not:** Soru metninde ihracat beyannamesi tescil tarihi sehven '31.06.2022' yazılmıştır; hesaplamayı etkilemez.

---

### Soru 64

**Konu:** TR-İngiltere STA menşe şartı ve gözetim kıymeti üzerinden GV + İGV

**Soru Metni:**

K Firmasının İngiltere’den ithal ettiği Hollanda menşeli CİF 50.000 USD, Net 74.000 Kg, Brüt 75.000 kg sanayi ürünü eşyası için serbest dolaşıma giriş beyannamesi düzenlenmiştir. Söz konusu ürünler için Menşe beyanı beyanname ekinde sunulmuştur. Ayrıca ürün gözetim belgesine tabi olup BRÜT KG/ 1 USD olarak belirlenmiştir. Söz konusu ürüne ait vergi oranları G.V. %10, İGV %20’dir.

Eşya için ödenmesi gereken toplam vergi tutarı ne kadardır?

**Şıklar:**

- **a)** 5.000 USD
- **b)** 7.500 USD
- **c)** 10.000 USD
- **d)** 15.000 USD
- **e)** 22.500 USD ✓

**VERİLER:**

- İngiltere'den ithal edilen Hollanda menşeli sanayi ürünü (serbest dolaşıma giriş)
- CIF: 50.000 USD, Net: 74.000 kg, Brüt: 75.000 kg; Menşe beyanı sunulmuş
- Gözetim birim kıymeti: Brüt kg / 1 USD
- GV: %10, İGV: %20

**ADIM ADIM ÇÖZÜM:**

1. Eşya İngiltere değil Hollanda menşeli olduğundan TR-BK STA kapsamında GV/İGV muafiyeti uygulanmaz
2. Serbest dolaşıma giriş rejiminde gözetim kıymeti uygulanır: 75.000 kg × 1 USD = 75.000 USD (> 50.000 USD CIF)
3. GV = 75.000 × %10 = 7.500 USD
4. İGV = 75.000 × %20 = 15.000 USD
5. Toplam vergi = 7.500 + 15.000 = 22.500 USD

**SONUÇ:** 22.500 USD (e şıkkı) → Doğru şık: **E) 22.500 USD**

**DAYANAK:** TR-BK STA Menşe Protokolü; İthalatta Gözetim Mevzuatı; 3350 s. İRK; 3351 s. İGV Kararı

**Python Doğrulaması:** **TAMAM** (`s064()` = `22.500 USD` → eşleşen şık: **E**, beklenen şık: **E**)

> **Not:** Kaynak çözümde 'ticaret politikası önlemlerinin ekonomik etkili rejimlerde uygulanmaması' ifadesi sehven yazılmıştır; olayda serbest dolaşıma giriş rejimi söz konusu olduğundan gözetim kıymeti (75.000 USD) uygulanmaktadır.

---

### Soru 65

**Konu:** Çevre Katkı Payı — Plastik Atık (%1 CIF)

**Soru Metni:**

A firması Avrupa’dan A.TR dolaşım Belgesi ile FOB 20.000 USD, 18.000 kgm Net, 20.000 kgm Brüt, PLASTİK ATIK ithal etmek istemektedir. Söz konusu eşya için 7.000 USD navlun, 3.000 USD sigorta ücreti ödenmiştir. Ayrıca eşyaların ihraç limanında geç yüklenmesinden kaynaklı olarak 10.000 USD yurt dışı demuraj ödenmiştir. Söz konusu eşya için ödenmesi gereken Çevre Katkı Payı ne kadardır? (G.V.%10, KDV %18, İGV %25)

**Şıklar:**

- **a)** 100 USD
- **b)** 150 USD
- **c)** 200 USD
- **d)** 300 USD ✓
- **e)** 400 USD

**VERİLER:**

- Avrupa'dan A.TR ile plastik atık: FOB 20.000 USD, Navlun 7.000 USD, Sigorta 3.000 USD
- Yurt dışı demuraj: 10.000 USD
- GV %10, KDV %18, İGV %25

**ADIM ADIM ÇÖZÜM:**

1. CIF bedel = FOB (20.000) + Navlun (7.000) + Sigorta (3.000) = 30.000 USD (yurt dışı demuraj CIF'e girmez)
2. 2872 s. Çevre Kanunu m. 18 uyarınca kontrole tabi yakıt ve atıklarda ÇKP = CIF × %1
3. ÇKP = 30.000 × %1 = 300 USD

**SONUÇ:** 300 USD (d şıkkı) → Doğru şık: **D) 300 USD**

**DAYANAK:** 2872 sayılı Çevre Kanunu m. 18

**Python Doğrulaması:** **TAMAM** (`s065()` = `300 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 66

**Konu:** Çevre Katkı Payı — Metal Hurda (binde 5 CIF)

**Soru Metni:**

A firması Avrupa’dan A.TR dolaşım Belgesi ile FOB 20.000 USD, 18.000 kgm Net, 20.000 kgm Brüt, METAL HURDA ithal etmek istemektedir. Söz konusu eşya için 7.000 USD navlun, 3.000 USD sigorta ücreti ödenmiştir. Ayrıca eşyaların ihraç limanında geç yüklenmesinden kaynaklı olarak 10.000 USD yurt dışı demuraj ödenmiştir. Söz konusu eşya için ödenmesi gereken Çevre Katkı Payı ne kadardır? (G.V.%10, KDV %18, İGV %25)

**Şıklar:**

- **a)** 100 USD
- **b)** 150 USD ✓
- **c)** 200 USD
- **d)** 300 USD
- **e)** 400 USD

**VERİLER:**

- Avrupa'dan A.TR ile metal hurda: FOB 20.000 USD, Navlun 7.000 USD, Sigorta 3.000 USD
- Yurt dışı demuraj: 10.000 USD
- GV %10, KDV %18, İGV %25

**ADIM ADIM ÇÖZÜM:**

1. CIF bedel = FOB (20.000) + Navlun (7.000) + Sigorta (3.000) = 30.000 USD
2. 2872 s. Çevre Kanunu m. 18 uyarınca kontrole tabi hurdalarda ÇKP = CIF × ‰5 (%0,5)
3. ÇKP = 30.000 × 0,005 = 150 USD

**SONUÇ:** 150 USD (b şıkkı) → Doğru şık: **B) 150 USD**

**DAYANAK:** 2872 sayılı Çevre Kanunu m. 18

**Python Doğrulaması:** **TAMAM** (`s066()` = `150 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 67

**Konu:** İthalatta KDV matrahı (KDVK m. 21/c)

**Soru Metni:**

Yükümlü (C) 10.000 USD CIF kıymet ile bir tekstil makinesi satın almıştır. Bu ithalatla ilgili olarak beyannamenin tescil tarihinden önce 1.000 TL gümrük idaresine fazla mesai ödemesi yapılmış, 5.000 TL + KDV acente ödemesi yapılmış ayrıca 1.000 TL Gümrük Müşaviri hizmet bedeli ödenmiştir.

İthalattan sonra alınan depolama faturasında ise 2.500 TL bedel yer almakta olup bunun 1.250 TL’lik kısmı beyannamenin tescil tarihine kadarki süreyle ilgilidir. (1 USD = 5 TL) Mevcut verilere göre KDV matrahı nedir? (KDV %18)

**Şıklar:**

- **a)** 9.405 TL
- **b)** 10.710 TL
- **c)** 52.250 TL ✓
- **d)** 57.250 TL
- **e)** 59.500 TL

**VERİLER:**

- CIF: 10.000 USD (1 USD = 5 TL → 50.000 TL)
- Tescil öncesi fazla mesai: 1.000 TL
- Acente ödemesi: 5.000 TL + KDV
- Gümrük müşaviri hizmet bedeli: 1.000 TL
- Depolama faturası: 2.500 TL (1.250 TL'si tescil tarihine kadar)
- KDV: %18

**ADIM ADIM ÇÖZÜM:**

1. CIF kıymet = 10.000 × 5 = 50.000 TL
2. Tescil öncesi fazla mesai (1.000 TL) ve tescile kadar depolama (1.250 TL) KDV matrahına eklenir
3. KDV'li acente ücreti (5.000 TL), gümrük müşaviri bedeli (1.000 TL) ve tescil sonrası depolama (1.250 TL) hariçtir
4. KDV matrahı = 50.000 + 1.000 + 1.250 = 52.250 TL

**SONUÇ:** 52.250 TL (c şıkkı) → Doğru şık: **C) 52.250 TL**

**DAYANAK:** 3065 sayılı KDVK m. 21/a-c

**Python Doğrulaması:** **TAMAM** (`s067()` = `52.250 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 68

**Konu:** Nihai kullanım izninde peşin ödenen vergi (KDV)

**Soru Metni:**

Türkiye’de yerleşik (A) firması CİF 48.000 USD tutarında, 0801.11 pozisyonunda yer alan kurutulmuş Hindistan cevizi ithalatı yapmak istemektedir. Söz konusu eşya %30 G.V., %20 İ.G.V., %8 KDV’ye tabidir. Ancak eşyanın nihai kullanım kapsamında ithalatı yapıldığında ve ön görülen amaçlar doğrultusunda kullanımında gümrük vergi oranlarının sıfıra

(0) indiği bilinmektedir. Bu itibarla yükümlü (A) firması Mersin gümrük müdürlüğüne nihai kullanım izni başvurusunda bulunmuş ve nihai kullanım izni alarak 4000 rejim kodlu serbest dolaşıma giriş beyannamesini tescil edilmiştir. Beyanname tescil tarihine kadar 20.000 TL ardiye ücreti mevcuttur. Yukarıda verilen bilgiler doğrultusunda peşin ödenmesi gereken gümrük vergileri toplamı ne kadardır? (1 USD =10 TL)

**Şıklar:**

- **a)** Sıfır (0) TL
- **b)** 19.200 TL
- **c)** 40.000 TL ✓
- **d)** 47.680 TL
- **e)** 154.400 TL

**VERİLER:**

- CIF: 48.000 USD kurutulmuş Hindistan cevizi (0801.11), 1 USD = 10 TL → 480.000 TL
- Normal oranlar: GV %30, İGV %20, KDV %8; nihai kullanımda GV %0
- Tescil tarihine kadar ardiye: 20.000 TL

**ADIM ADIM ÇÖZÜM:**

1. Nihai kullanım izniyle GV %0'a indiğinden İGV de uygulanmaz (3351 s. Karar m. 4/4); fark GV, İGV ve bunlara bağlı KDV teminata bağlanır
2. Peşin KDV matrahı = CIF (480.000) + Ardiye (20.000) = 500.000 TL
3. Peşin ödenecek KDV = 500.000 × %8 = 40.000 TL

**SONUÇ:** 40.000 TL (c şıkkı) → Doğru şık: **C) 40.000 TL**

**DAYANAK:** GK m. 16; 3351 s. İGV Kararı m. 4/4; GY m. 207-210; KDVK m. 21

**Python Doğrulaması:** **TAMAM** (`s068()` = `40.000 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Sorudaki %8 KDV oranı eski indirimli orandır: 13.02.2022 tarihli 5189 s. CK ile 08. fasıl (kurutulmuş Hindistan cevizi dahil) temel gıda maddelerinde KDV %1'e indirilmiş, ayrıca 07.07.2023 tarihli 7346 s. CK ile genel indirimli %8 dilimi %10'a çıkarılmıştır. Güncel %1 oranla peşin KDV 5.000 TL (%10 dilimle 50.000 TL) olur.

---

### Soru 69

**Konu:** Yazılım yüklü bilgi taşıyıcısının ihracat gümrük kıymeti (GY m. 54)

**Soru Metni:**

İhracatçı (A) firması, yurt dışına CD üzerine kaydedilmiş durumda, bilgisayarlarda kullanılmak üzere gönderilecek yazılım ihracatı yapmaktadır. Eşyanın faturasında, taşıyıcı ortamın kıymeti olarak 10 ABD Doları, yazılım kıymeti olarak ise 1.000 ABD Doları şeklinde iki kalem bulunmaktadır. Söz konusu eşyaya ilişkin Gümrük Vergisi oranı %10; KDV oranı %18’dir.

Bu verilere göre beyan edilmesi gereken gümrük kıymeti aşağıdakilerden hangisidir.

**Şıklar:**

- **a)** 10 USD ✓
- **b)** 11 USD
- **c)** 1010 USD
- **d)** 1011 USD
- **e)** 182.98 USD

**VERİLER:**

- CD üzerine kayıtlı bilgisayar yazılımı ihracatı
- Faturada ayrı gösterilen kıymetler: Taşıyıcı ortam (CD) 10 USD, Yazılım 1.000 USD
- GV %10, KDV %18

**ADIM ADIM ÇÖZÜM:**

1. GY m. 54 uyarınca bilgisayarlarda kullanılan veri/komut yüklü bilgi taşıyıcılarında veri/komut bedeli faturada ayrı gösterilmişse kıymete dahil edilmez
2. Yalnızca taşıyıcı ortamın kıymeti beyan edilir = 10 USD

**SONUÇ:** 10 USD (a şıkkı) → Doğru şık: **A) 10 USD**

**DAYANAK:** Gümrük Yönetmeliği m. 54/1; GK m. 1

**Python Doğrulaması:** **TAMAM** (`s069()` = `10 USD` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 70

**Konu:** Sinematografik film kayıtlı CD'nin gümrük kıymeti (GY m. 54/2-b)

**Soru Metni:**

Mersin’de ’da yerleşik (A) firması Türkiye’de ithalini yaparak gösterime sunacağı Sarı zeybek adlı film için Almanya’da yerleşik B firmasıyla anlaşma yapmıştır.

Yapılan satış sözleşmesine göre A firması, Film için 50.000 TL, filmin kayıtlı CD si için 100 TL ödeme yapmış ve yapılan bu ödemeler satış faturasında ayrı gösterilmiştir. Söz konusu eşyaya ilişkin Gümrük Vergisi oranı %10; KDV oranı %18’dir.

Eşyanın teslim şekli CIF olup, Eşyanın gümrük vergisine esas kıymeti aşağıdakilerden hangisidir?

**Şıklar:**

- **a)** 50.000 TL
- **b)** 50 100 TL ✓
- **c)** 100 TL
- **d)** 49.900 TL
- **e)** 110 TL

**VERİLER:**

- CIF teslim sinematografik film ithalatı
- Faturada ayrı gösterilen bedeller: Film 50.000 TL, CD 100 TL
- GV %10, KDV %18

**ADIM ADIM ÇÖZÜM:**

1. GY m. 54/2-b uyarınca 'veri veya komutlar' deyimi ses, sinematografik veya video kayıtlarını kapsamaz
2. Dolayısıyla film bedeli de taşıyıcı ortam kıymetine eklenir
3. Gümrük kıymeti = 50.000 + 100 = 50.100 TL

**SONUÇ:** 50.100 TL (b şıkkı) → Doğru şık: **B) 50 100 TL**

**DAYANAK:** Gümrük Yönetmeliği m. 54/2-b

**Python Doğrulaması:** **TAMAM** (`s070()` = `50.100 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 71

**Konu:** Gümrük Kontrolü Altında İşleme (9100→4091) — ithal kıymeti + işleme maliyeti yöntemi

**Soru Metni:**

Türkiye’de yerleşik çanta üreticisi, Çin’den satın aldığı 100.000 TL kıymetindeki DERİ cinsi eşyayı gümrük kontrolu altında işleme rejimi (9100) kapsamında Türkiye’ye ithal etmiştir. İlgili firma izin süresi içerisinde söz konusu derinin tamamını ve yurt içinden temin edilen 10.000 TL KDV dahil KULP ve 5.000 TL FERMUARI kullanmak suretiyle ürettiği çantaları Türkiye’de serbest dolaşıma (4091) sokmak istemektedir.

Ayrıca firma söz konusu çantaların kadınlara yönelik olanların dizaynını Roma’da bir modacıya yaptırmış ve 10.000 TL ödemiş, erkeklere yönelik olanların dizaynı ise Mersin’de bulunan bir modacıya 8.000 TL’ye yaptırılmıştır.

Söz konusu firma eşyaların serbest dolaşıma girişinde "İthal eşyasının kıymeti ile işleme maliyetinin toplamı" yöntemini tercih etmiştir. Aşağıda verilen bilgiler neticesinde eşyanın gümrük kıymeti aşağıdakilerden hangisidir?

FOB : 100.000 TL

NAVLUN : 10.000 TL

SİGORTA : 3.000 TL

Y. DIŞI DEMURAJ : 7.000 TL

SATIN ALMA KOMİSYONU : 7.000 TL

**Şıklar:**

- **a)** 120.000 TL
- **b)** 125.000 TL
- **c)** 130.000 TL
- **d)** 135.000 TL
- **e)** 160.000 TL ✓

**VERİLER:**

- İthal deri: FOB 100.000 TL, Navlun 10.000 TL, Sigorta 3.000 TL, Y.dışı demuraj 7.000 TL, Satın alma komisyonu 7.000 TL
- Yurt içi girdiler: Kulp 10.000 TL (KDV dahil), Fermuar 5.000 TL
- Dizayn giderleri: Roma 10.000 TL, Mersin 8.000 TL
- Tercih edilen yöntem: İthal eşyasının kıymeti ile işleme maliyetinin toplamı

**ADIM ADIM ÇÖZÜM:**

1. GK m. 31, GY m. 375/1-ç ve GGT (GKAİ) Seri No: 3 m. 4/A-2 gereği tüm yurt dışı ve yurt içi girdi/işleme maliyetleri toplanır
2. Gümrük kıymeti = 100.000 + 10.000 + 3.000 + 7.000 + 7.000 + 10.000 + 5.000 + 10.000 + 8.000 = 160.000 TL

**SONUÇ:** 160.000 TL (e şıkkı) → Doğru şık: **E) 160.000 TL**

**DAYANAK:** GK m. 31; GY m. 375/1-ç; GGT (Gümrük Kontrolü Altında İşleme) Seri No: 3 m. 4/A-2

**Python Doğrulaması:** **TAMAM** (`s071()` = `160.000 TL` → eşleşen şık: **E**, beklenen şık: **E**)

> **Not:** GGT Seri No: 3 m. 4/A-2 kapsamında satın alma komisyonu ve KDV dahil yurt içi kulp dahil tüm maliyetler gümrük vergisine esas kıymete dahil edilmiştir (KDV matrahı aşamasında KDV'si ödenmiş yurt içi girdiler YMM raporu ile düşülebilir).

---

### Soru 72

**Konu:** Kısmi muafiyet suretiyle geçici ithalat (%3/ay) — gözetim ve dampinge karşı vergi

**Soru Metni:**

ABC Firması Çin’den ithal edeceği CİF 20.000 USD, Net 25.000 Kg, Brüt 26.000 kg, 8427.10.10.00.00 GTİP ’li Forklift cinsi eşyasını kısmi muafiyet uygulanmak suretiyle 01/01/2022 tarihinde geçici ithalat rejimine tabi tutmak istemektedir. Bu çerçeve gümrük idaresine müracaat etmiş ve kendisine 6 aylık geçici ithalat izni verilmiştir.

Söz konusu eşya gözetim belgesine tabi olup GK 2-$/Kg olarak belirlenmiştir. Ayrıca eşya için %20 oranında dampinge karşı vergi mevcuttur. Eşya için geçerli ithalat vergileri aşağıda yer almaktadır.

G.V. %10, İGV %20, KDV ise %1’dir. (1 USD- 10 TL) Söz konusu eşya için rejim altında kaldığı süre boyunca ödenmesi gereken gümrük vergileri tutarı ne kadardır?

**Şıklar:**

- **a)** 3.996 TL
- **b)** 7.725 TL
- **c)** 46.350 TL ✓
- **d)** 211.150 TL
- **e)** 257.500 TL

**VERİLER:**

- Çin'den forklift (8427.10.10.00.00): CIF 20.000 USD, Net 25.000 kg, Brüt 26.000 kg
- 6 aylık kısmi muafiyetli geçici ithalat izni
- Gözetim kıymeti: 2 USD/kg; Dampinge karşı vergi (ADV) %20
- GV %10, İGV %20, KDV %1; 1 USD = 10 TL

**ADIM ADIM ÇÖZÜM:**

1. GK m. 133/1 uyarınca serbest dolaşıma girseydi alınacak vergilerin her ay için %3'ü hesaplanır
2. Gözetim kıymeti (net 25.000 kg × 2 USD) = 50.000 USD × 10 TL = 500.000 TL (> CIF 200.000 TL)
3. GV = 50.000 TL; İGV = 100.000 TL; ADV = 100.000 TL; KDV = (500.000 + 250.000) × %1 = 7.500 TL
4. Toplam vergi = 50.000 + 100.000 + 100.000 + 7.500 = 257.500 TL
5. Aylık %3 = 257.500 × %3 = 7.725 TL; 6 aylık toplam = 7.725 × 6 = 46.350 TL

**SONUÇ:** 46.350 TL (c şıkkı) → Doğru şık: **C) 46.350 TL**

**DAYANAK:** GK m. 133/1; KDVK m. 21

**Python Doğrulaması:** **TAMAM** (`s072()` = `46.350 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Not:** Soruda gözetim 'GK 2-$/Kg' olarak verilmiş ve kaynak çözüm net ağırlık (25.000 kg) esas almıştır (brüt 26.000 kg ile 48.204 TL çıkar, şıklarda yoktur). Kaynak çözümde '128.750 * %3 = 7,725 TL' yazım hatası vardır; doğru ifade 257.500 × %3 = 7.725 TL'dir.

---

### Soru 73

**Konu:** GK m. 75 lehe vergi oranı (tarımsal mali yük istisnası) + kıymet unsurları

**Soru Metni:**

01.01.2022 tarihinde Türkiye’de yerleşik (A) firması, Çin’de bulunan (X) firmasından 0802.12.90.00.00 GTİP’ li Badem cinsi eşyayı satın almak için (X) firmasının komisyoncusu ile irtibata geçmiş ve eşyaların en geç 01.04.2022 tarihinde Türkiye’de olması koşuluyla Net 25.000 Kg, Brüt 26.000 kg olmak üzere anlaşma sağlamıştır.

Ayrıca satış sözleşmesinde eşyaların belirlenen tarihten sonra teslim edilmesi halinde satın alma fiyatının %10’u kadar bir sözleşme cezası (Temerrüt faizi) uygulanacağı ön görülmüştür. (A) firması eşyaların satışını arttırmak için Amerika’da yerleşik (Z) firmasından 10.000 Usd bedelle özel ambalajlar satın alıp (X) firmasına bedelsiz olarak göndermiştir.

Eşyaların satın alımına aracılık eden komisyoncuya da ayrıca satın alma fiyatının %10’u oranında komisyon ödenmiştir. Söz konusu eşyalar sözleşmede belirlenen tarihten 1 ay sonra Türkiye’ye gelmiş ve (A) firması 01/05/2022 tarihinde serbest dolaşıma giriş beyannamesi tescil etmiştir. Bu tarih itibariyle %10 gümrük vergisi ve 800 $/ton ek mali yükümlülüğe tabi eşyasının muayene işlemleri tamamlanmış ancak vergileri henüz ödenmemiştir. 04/05/2022 tarihinden itibaren geçerli olmak üzere bu eşyaya uygulanan gümrük vergisi oranı %5 ve ek mali yükümlülük 500 $/ton olarak değiştirilmiştir.

Diğer vergiler dikkate alınmamak kaydıyla ve sadece bu verilere göre henüz gümrük vergisini ve ek mali yükümlülüğü ödememiş olan yükümlünün gümrükte ödemesi gereken vergiler toplamı aşağıdakilerden hangisidir?

Fob 50.000 USD, Navlun 8.000 USD, Sigorta 2.000 USD’dir.

**Şıklar:**

- **a)** 16.350 USD
- **b)** 23.500 USD
- **c)** 23.750 USD ✓
- **d)** 27.000 USD
- **e)** 27.500 USD

**VERİLER:**

- Çin'den badem (0802.12.90.00.00): Net 25.000 kg (25 ton), Brüt 26.000 kg
- FOB 50.000 USD, Navlun 8.000 USD, Sigorta 2.000 USD
- Satıcı komisyoncusuna %10 satış komisyonu (5.000 USD); ABD'den bedelsiz özel ambalaj (10.000 USD)
- Geç teslim %10 sözleşme cezası (temerrüt faizi)
- Tescil (01.05.2022): GV %10, EMY 800 USD/ton; vergi ödenmeden (04.05.2022) GV %5, EMY 500 USD/ton

**ADIM ADIM ÇÖZÜM:**

1. Satış komisyonu (5.000 USD) ve özel ambalaj (10.000 USD) kıymete eklenir; geç teslim cezası indirilmez
2. Gümrük kıymeti = 50.000 + 8.000 + 2.000 + 10.000 + 5.000 = 75.000 USD
3. GK m. 75/1 gereği tarımsal mali yükler hariç lehe oran uygulanır: GV %5, EMY tescil tarihindeki 800 USD/ton
4. GV = 75.000 × %5 = 3.750 USD; EMY = 25 ton × 800 USD = 20.000 USD
5. Toplam vergi = 3.750 + 20.000 = 23.750 USD

**SONUÇ:** 23.750 USD (c şıkkı) → Doğru şık: **C) 23.750 USD**

**DAYANAK:** GK m. 75/1, m. 27/1-a

**Python Doğrulaması:** **TAMAM** (`s073()` = `23.750 USD` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 74

**Konu:** Gümrüklenmiş değer hesabı (yurt dışı demuraj ve kültür fonu ayrımı)

**Soru Metni:**

Eşyaya ve vergi oranlarına ilişkin bilgiler aşağıdaki şekildedir:

Fatura bedeli : 100.000 TL

Navlun : 10.000 TL

Sigorta ücreti : 3.000 TL

Yurt dışı demuraj : 2.000 TL

Gümrük Vergisi : %10

KDV : %1

ÖTV : %20

Kültür Fonu : %5

Söz konusu eşyanın gümrüklenmiş değeri hangisidir?

**Şıklar:**

- **a)** 152.537 TL ✓
- **b)** 154.537 TL
- **c)** 152.480 TL
- **d)** 152.516 TL
- **e)** 160.237 TL

**VERİLER:**

- Fatura: 100.000 TL, Navlun: 10.000 TL, Sigorta: 3.000 TL, Yurt dışı demuraj: 2.000 TL
- GV: %10, Kültür Fonu: %5, ÖTV: %20, KDV: %1

**ADIM ADIM ÇÖZÜM:**

1. CIF = 100.000 + 10.000 + 3.000 = 113.000 TL; GVM = CIF + 2.000 (y.dışı demuraj) = 115.000 TL
2. GV = 115.000 × %10 = 11.500 TL; Kültür Fonu = 115.000 × %5 = 5.750 TL
3. ÖTV matrahı = 115.000 + 11.500 + 5.750 = 132.250 TL → ÖTV = 132.250 × %20 = 26.450 TL
4. KDV matrahı = 132.250 + 26.450 = 158.700 TL → KDV = 158.700 × %1 = 1.587 TL
5. Gümrüklenmiş değer (GK m. 3/26) = CIF (113.000) + GV (11.500) + ÖTV (26.450) + KDV (1.587) = 152.537 TL (y.dışı demuraj ve kültür fonu hariç)

**SONUÇ:** 152.537 TL (a şıkkı) → Doğru şık: **A) 152.537 TL**

**DAYANAK:** GK m. 3/26; 2009/32 s. Genelge; 5846 s. FSEK m. 44; ÖTVK m. 11; KDVK m. 21

**Python Doğrulaması:** **TAMAM** (`s074()` = `152.537 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Not:** Kaynak çözümde KDV matrahı satırında '158.750 TL * %1 = 1.587 TL' yazım hatası vardır; doğru matrah 158.700 TL olup %1'i tam 1.587 TL'dir.

---

### Soru 75

**Konu:** Gümrük kıymeti — bedelsiz aksam/parça ve taşıması (GK m. 27/1-b)

**Soru Metni:**

Yükümlü (A), Japonya’dan FOB 500 ABD Doları birim kıymet üzerinden 100 tane televizyon satın almıştır. Eşyanın Japonya’dan Türkiye’ye taşınması için 5.000 ABD Doları navlun ve sigorta ödenmiştir. Ayrıca eşyanın üretiminde kullanılacak muhtelif aksam, Çin’de bulunan bir firmadan 4.000 ABD Doları bedelle satın alınarak Japonya’daki satıcıya bedelsiz olarak göndertilmiş, bu taşıma için de 1.000 ABD Doları ödenmiştir. Bu ithalatla ilgili olarak yükümlü (A) Türkiye’de tanıtım ve reklam kampanyası yapmaya karar vermiş ve reklam firmasına 500 ABD Doları ödemiştir.

Yukarıda yer alan verilere göre eşyanın gümrük kıymeti ABD Doları cinsinden ne kadardır?

**Şıklar:**

- **a)** 56.000
- **b)** 56.500
- **c)** 59.000
- **d)** 60.000 ✓
- **e)** 60.500

**VERİLER:**

- Japonya'dan 100 TV × FOB 500 USD = 50.000 USD
- Japonya-Türkiye navlun ve sigorta: 5.000 USD
- Çin'den satın alınıp Japonya'ya bedelsiz gönderilen aksam: 4.000 USD + taşıma: 1.000 USD
- Türkiye'de tanıtım ve reklam kampanyası: 500 USD

**ADIM ADIM ÇÖZÜM:**

1. FOB = 100 × 500 = 50.000 USD; CIF = 50.000 + 5.000 = 55.000 USD
2. Yurt dışından alınıp üreticiye bedelsiz gönderilen aksam (4.000 USD) ve taşıması (1.000 USD) kıymete eklenir
3. Türkiye'de yapılan reklam gideri (500 USD) kıymete eklenmez (GY m. 45)
4. Gümrük kıymeti = 55.000 + 4.000 + 1.000 = 60.000 USD

**SONUÇ:** 60.000 USD (d şıkkı) → Doğru şık: **D) 60.000**

**DAYANAK:** GK m. 27/1-b-i, m. 27/1-e; GY m. 43, m. 45

**Python Doğrulaması:** **TAMAM** (`s075()` = `60.000 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 76

**Konu:** Gümrük kıymetine dahil edilmeyecek giderler (çoğaltma hakkı, ithal sonrası montaj, pazarlama)

**Soru Metni:**

Türkiye’de yerleşik (A) firması Hindistan’da bulunan (X) firmasından spor malzemeleri satın almakta olup ithal eşyası için ödenecek mal bedeli FOB 500.000 ABD Dolarıdır. (A) firması, ayrıca (X) firmasına, ithal eşyasının Türkiye’de çoğaltılması hakkı için 10.000 ABD Doları royalti ve lisans ücreti ödeyecektir. Eşyanın Türkiye’ye nakliyesi için 8.000 ABD Doları nakliye ücreti ödenmiş, bu nakliye ile ilgili olarak 1.000 ABD Doları sigorta bedeli ödenmiştir. Eşyanın ithalinden sonra İzmir’de bulunan fabrikada ithal makinenin montajı için ayrıca faturalandırılacak 1.000 ABD Doları ödenecektir. (A) firması söz konusu makinelerle üretilecek ürünler için kendi adına yaptığı pazarlama faaliyetleri nedeniyle reklam firmasına 5.000 ABD Doları ödeme yapmıştır.

Yukarıda yer alan verilere göre eşyanın gümrük kıymeti ABD Doları cinsinden ne kadardır?

**Şıklar:**

- **a)** 509.000 ✓
- **b)** 510.000
- **c)** 519.000
- **d)** 520.000
- **e)** 525.000

**VERİLER:**

- Hindistan'dan FOB 500.000 USD, nakliye 8.000 USD, sigorta 1.000 USD
- Türkiye'de çoğaltma hakkı royaltisi: 10.000 USD
- İthal sonrası İzmir'de montaj (ayrı faturalandırılacak): 1.000 USD
- Kendi adına pazarlama/reklam: 5.000 USD

**ADIM ADIM ÇÖZÜM:**

1. Çoğaltma hakkı (10.000 USD), ithal sonrası ayrı faturalı montaj (1.000 USD) ve pazarlama (5.000 USD) kıymete eklenmez
2. Gümrük kıymeti = 500.000 + 8.000 + 1.000 = 509.000 USD

**SONUÇ:** 509.000 USD (a şıkkı) → Doğru şık: **A) 509.000**

**DAYANAK:** GK m. 27/1-e, m. 28/1-b, m. 28/1-d; GY m. 45, m. 56/4

**Python Doğrulaması:** **TAMAM** (`s076()` = `509.000 USD` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 77

**Konu:** Gümrük kıymeti — satış koşulu olan ticari marka ve dağıtım/tekrar satış royaltisi

**Soru Metni:**

Yükümlü (A), ABD’de bulunan (X) firmasından, ticari marka taşıyan ve bu halde ithal edilip satılan spor çantalar ithal etmektedir. Tanesi CIF 5 ABD Doları fiyattan alınan 1.000 adet çanta için, satış sözleşmesindeki satış koşullarına göre; adet başına 2 ABD Doları ticari marka kullanımı dolayısıyla lisans ücreti ve tane başına 1 ABD Doları dağıtım ve tekrar satış hakkı için lisans ücreti ödenecektir. Ayrıca ithal eşyasının çoğaltılması hakkı için de toplam 5.000 ABD Doları ödeme yapılacaktır.

Yukarıda yer alan verilere göre eşyanın gümrük kıymeti ABD Doları cinsinden ne kadardır?

**Şıklar:**

- **a)** 5.000
- **b)** 6.000
- **c)** 7.000
- **d)** 8.000 ✓
- **e)** 13.000

**VERİLER:**

- ABD'den 1.000 adet spor çanta, birim CIF 5 USD (toplam 5.000 USD)
- Satış koşulu: 2 USD/adet ticari marka lisansı + 1 USD/adet dağıtım ve tekrar satış hakkı lisansı
- Çoğaltma hakkı ödemesi: toplam 5.000 USD

**ADIM ADIM ÇÖZÜM:**

1. CIF = 1.000 × 5 = 5.000 USD
2. Ticari marka lisansı (2 USD/adet) ve satış koşulu olan dağıtım/tekrar satış lisansı (1 USD/adet) eklenir: 1.000 × 3 = 3.000 USD
3. Çoğaltma hakkı (5.000 USD) hiçbir durumda kıymete eklenmez (GK m. 28/1-d)
4. Gümrük kıymeti = 5.000 + 3.000 = 8.000 USD

**SONUÇ:** 8.000 USD (d şıkkı) → Doğru şık: **D) 8.000**

**DAYANAK:** GK m. 27/1-c, m. 28/1-d; GY m. 56/4-5

**Python Doğrulaması:** **TAMAM** (`s077()` = `8.000 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 78

**Konu:** Toplam ithalat vergileri — satın alma komisyonu, bedelsiz malzeme ve Türkiye'deki planlar

**Soru Metni:**

Yükümlü (A) firması, Çin’de bulunan (Y) firmasına elektronik eşya ürettirerek ithal etmektedir. İthal eşyasına ilişkin faturada toplam satış fiyatı CIF 90.000 ABD Doları olarak kayıtlıdır. İthal eşyasının üretimi için gerekli 5.000 ABD Doları (Dâhili vergiler ayrıca ödenmiştir) değerindeki planlar Türkiye’de satın alınarak, Çin’deki üretici firma (Y)’ye gönderilmiştir. Yine bu eşya üretimi için gerekli elektronik malzeme tedariki için yine Çin’de bulunan ve ithalatçı (A) firmasına Çin’de temsil hizmeti veren (X) komisyoncusundan1.000 ABD Doları karşılığında hizmet alınmıştır. Bu suretle satın alınan 10.000 ABD Doları kıymetinde üretim malzemesi Çin’deki tedarikçiden alınarak üretici (Y) firmasına bedelsiz olarak gönderilmiştir. Gümrük Müşavirine ithalat işlemleri nedeniyle katma değer vergisi dahil 1.000 TL ücret ödenmiştir.

Eşyaya ilişkin Gümrük Vergisi oranı %10, KDV oranı %10, ÖTV oranı %%20’dir. (Hesaplamada 1 ABD Doları=10 TL alınacaktır.) Yukarıda yer alan verilere göre ithalat sırasında ödenmesi gereken vergilerin toplamı ne kadardır?

**Şıklar:**

- **a)** 420.000 TL
- **b)** 452.000 TL
- **c)** 455.200 TL ✓
- **d)** 466.200 TL
- **e)** 471.200 TL

**VERİLER:**

- Çin'den elektronik eşya: CIF 90.000 USD
- Türkiye'de alınan planlar (dahili vergisi ödenmiş): 5.000 USD
- Çin'de temsilciye ödenen satın alma komisyonu: 1.000 USD
- Çin'den tedarik edilip üreticiye bedelsiz gönderilen malzeme: 10.000 USD
- Gümrük müşaviri: 1.000 TL (KDV dahil); GV %10, ÖTV %20, KDV %10; 1 USD = 10 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti = 90.000 (CIF) + 10.000 (Çin'den bedelsiz malzeme) = 100.000 USD
2. GV = 100.000 × %10 = 10.000 USD
3. Satın alma komisyonu (1.000 USD) GVM'ye girmez ama vergilendirilmemiş gider olarak ÖTV ve KDV matrahına girer; Türkiye'deki planlar (dahili vergili) ve KDV'li müşavir ücreti girmez
4. ÖTV matrahı = 100.000 + 10.000 + 1.000 = 111.000 USD → ÖTV (%20) = 22.200 USD
5. KDV matrahı = 111.000 + 22.200 = 133.200 USD → KDV (%10) = 13.320 USD
6. Toplam vergi = (10.000 + 22.200 + 13.320) × 10 = 455.200 TL

**SONUÇ:** 455.200 TL (c şıkkı) → Doğru şık: **C) 455.200 TL**

**DAYANAK:** GK m. 27/1-b-i, 27/1-b-iv, 28/1-e; ÖTVK m. 11/3; KDVK m. 21/a-b-c

**Python Doğrulaması:** **TAMAM** (`s078()` = `455.200 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 79

**Konu:** GK m. 234/1-b ve 234/3 — kendiliğinden bildirimde KDV para cezası

**Soru Metni:**

Yükümlü (A), yaptığı ithalatla ilgili olarak muhasebe kayıtları ve ithalat dosyaları üzerinden yaptığı inceleme sonucunda, 2021 yılında serbest dolaşıma giriş rejimi hükümleri çerçevesinde yaptığı bir ithalat ile ilgili olarak, gümrük kıymetini sehven yanlış beyan ettiğini, gümrük vergisinden muaf olan bu eşya nedeniyle 10.000 TL noksan KDV ödendiğini tespit etmiş, durumu ilgili gümrük idaresine, gümrük idaresince bir tespit yapılmadan bildirmiştir.

Yukarıda yer alan verilere göre konu ile ilgili olarak uygulanacak KDV ceza miktarı ne kadardır?

**Şıklar:**

- **a)** 1.000 TL
- **b)** 3.000 TL ✓
- **c)** 4.500 TL
- **d)** 241/1 uygulanır.
- **e)** 30.000 TL

**VERİLER:**

- 2021 yılı SDG beyannamesinde kıymet sehven eksik beyan edilmiş
- GV'den muaf eşyada noksan KDV: 10.000 TL
- İdare tespit etmeden önce yükümlü kendiliğinden bildirmiş

**ADIM ADIM ÇÖZÜM:**

1. GK m. 234/1-b uyarınca kıymet noksanlığı cezası = 10.000 × 3 = 30.000 TL
2. GK m. 234/3 uyarınca idarenin tespitinden önce kendiliğinden bildirimde ceza %10 nispetinde uygulanır
3. Uygulanacak ceza = 30.000 × %10 = 3.000 TL

**SONUÇ:** 3.000 TL (b şıkkı) → Doğru şık: **B) 3.000 TL**

**DAYANAK:** GK m. 234/1-b, m. 234/3; 3065 sayılı KDVK m. 51

**Python Doğrulaması:** **TAMAM** (`s079()` = `3.000 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 80

**Konu:** Gümrük kıymeti — 3. ülkedeki patent sahibine royalti vs montaj ve üretim planı

**Soru Metni:**

Yükümlü (A), ABD’de bulunan (X) satıcısından 10 adet demonte vaziyette makine satın almıştır. Makineler ithalattan sonra birleştirilecektir. Satış fiyatı toplam CIF 750 ABD Dolarıdır. Satıcı, ithalatçıdan üçüncü bir ülkede bulunan patent sahibine royalti ödenmesini talep etmiştir. Royalti tutarı adet başına 10 ABD Dolarıdır. İthalattan sonra eşyanın montajı için ithalatçının tesislerine gelip montajın nasıl yapılacağını gösterecek teknisyene de toplam 500 ABD Doları ödenecektir.

Ayrıca, söz konusu makinelerin Türkiye’de üretilmesi için gerekli plan ve tasarımlar için patent sahibine 1.000 ABD Doları royalti ödenecektir.

Yukarıda yer alan verilere göre eşyanın gümrük kıymeti ABD Doları cinsinden ne kadardır?

**Şıklar:**

- **a)** 750
- **b)** 850 ✓
- **c)** 1.350
- **d)** 1.750
- **e)** 2.350

**VERİLER:**

- ABD'den 10 adet demonte makine, toplam CIF 750 USD
- Satıcının talebiyle 3. ülkedeki patent sahibine royalti: 10 USD/adet
- İthal sonrası montaj teknisyeni: 500 USD
- Makinelerin Türkiye'de üretilmesi için plan/tasarım royaltisi: 1.000 USD

**ADIM ADIM ÇÖZÜM:**

1. Satıcının talebiyle ödenen patent royaltisi satış koşulu olduğundan eklenir: 10 × 10 = 100 USD
2. İthal sonrası montaj (500 USD) ve Türkiye'de üretim/çoğaltma plan royaltisi (1.000 USD) eklenmez
3. Gümrük kıymeti = 750 + 100 = 850 USD

**SONUÇ:** 850 USD (b şıkkı) → Doğru şık: **B) 850**

**DAYANAK:** GK m. 27/1-c, m. 28/1-b, m. 28/1-d; GY m. 56

**Python Doğrulaması:** **TAMAM** (`s080()` = `850 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 81

**Konu:** Bedelsiz/eski model araç ithali — KDV ve diplomatik indirim + amortisman

**Soru Metni:**

Yükümlü (A), yurt dışında atanmış olduğu görevden dönen diplomatik statüyü haiz diplomatik pasaport sahibi bir kamu görevlisidir. Yükümlü (A) yurt dışından satın aldığı aracını ithal etmek istemekte olup, ilgili mevzuatın öngördüğü koşulları sağladığı anlaşılmaktadır. Yükümlü (A)’ya yurt dışında araç satışı sırasında %10 diplomatik indirim uygulandığı belgelerin tetkikinden anlaşılmıştır.

Almanya’da aracın satın alındığı yıl %10 KDV dâhil satış fiyatı 55.000 Euro’dur. Belgelerine göre taşıt kıymeti, diplomatik indirim ve KDV tutarı faturada ayrı ayrı belirtilmektedir. İthale konu araç 2020 model olup, aynı yıl satın alınmıştır, ithalat ise 2022 yılında yapılmaktadır.

Gümrük vergileri hesaplanmasına esas alınacak kıymet Euro cinsinden ne kadardır? (Hesaplamada, navlun ve sigorta ihmal edilecektir.)

**Şıklar:**

- **a)** 27.000
- **b)** 31.500 ✓
- **c)** 32.400
- **d)** 35.000
- **e)** 36.000

**VERİLER:**

- Diplomatik pasaportlu kamu görevlisi, 2020 model araç (2020'de alınıp 2022'de ithal)
- %10 KDV dahil fiyat: 55.000 EUR; %10 diplomatik indirim (tüm unsurlar faturada ayrı)
- Navlun ve sigorta ihmal

**ADIM ADIM ÇÖZÜM:**

1. KDV hariç fiyat = 55.000 / 1,10 = 50.000 EUR
2. %10 diplomatik indirim sonrası alış fiyatı = 50.000 × 0,90 = 45.000 EUR
3. Amortisman (model yılı 2020 hariç): 2021 (%20) + 2022 (%10) = %30 → 45.000 × %30 = 13.500 EUR
4. Vergilere esas kıymet = 45.000 − 13.500 = 31.500 EUR

**SONUÇ:** 31.500 EUR (b şıkkı) → Doğru şık: **B) 31.500**

**DAYANAK:** GK m. 24; 2009/15481 s. Karar; 2025/06 sayılı Genelge (ilk yıl %20, sonraki yıllar %10, 6 yaşa kadar)

**Python Doğrulaması:** **TAMAM** (`s081()` = `31.500 EUR` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 82

**Konu:** Sigara ÖTV hesabı (ÖTVK III-B: nispi, asgari maktu ve maktu vergi)

**Soru Metni:**

İthalatçı (A) tarafından, 24.02 tarife pozisyonunda yer alan, CIF kıymeti 8.000 TL, nihai tüketiciye perakende satış fiyatı 30 TL olan, 1.000 paket sigara ithal edilmektedir, her bir pakette 20 adet sigara bulunmaktadır. Gümrük vergisi oranı %50, nispi ÖTV oranı %60, asgari maktu vergi 0,80 TL, ÖTV maktu vergi tutarı ise 0,90 TL'dir.

Yukarıdaki veriler çerçevesinde söz konusu eşyaya ilişkin ödenecek olan toplam ÖTV tutarı kaç TL’dir?

**Şıklar:**

- **a)** 7.200 TL
- **b)** 16.000 TL
- **c)** 16.900 TL
- **d)** 18.000 TL
- **e)** 18.900 TL ✓

**VERİLER:**

- 24.02 GTİP: 1.000 paket × 20 adet = 20.000 adet sigara, CIF 8.000 TL
- Perakende satış fiyatı: 30 TL/paket (toplam 30.000 TL)
- GV %50, Nispi ÖTV %60, Asgari Maktu 0,80 TL/adet, Maktu 0,90 TL/paket

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV (perakende satış fiyatı üzerinden) = (1.000 × 30) × %60 = 18.000 TL
2. Asgari Maktu ÖTV = 20.000 adet × 0,80 TL = 16.000 TL
3. max(Nispi, AMV) = max(18.000, 16.000) = 18.000 TL
4. Maktu ÖTV = 1.000 paket × 0,90 TL = 900 TL
5. Toplam ÖTV = 18.000 + 900 = 18.900 TL

**SONUÇ:** 18.900 TL (e şıkkı) → Doğru şık: **E) 18.900 TL**

**DAYANAK:** 4760 sayılı ÖTVK m. 11/2-b, m. 12 (III sayılı liste B cetveli)

**Python Doğrulaması:** **TAMAM** (`s082()` = `18.900 TL` → eşleşen şık: **E**, beklenen şık: **E**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Hesaplama yöntemi [maktu + max(nispi, asgari maktu)] güncel mevzuatta aynen geçerlidir; sorudaki nispi (%60), asgari maktu (0,80 TL) ve maktu (0,90 TL) değerleri dönem tutarları olup 6 aylık dönemlerde güncellenmektedir.

---

### Soru 83

**Konu:** Viski ÖTV hesabı (ÖTVK III-A: nispi vs saf alkol litresi başına asgari maktu)

**Soru Metni:**

İthale konu, ÖTV Kanunu eki III sayılı listenin (A) cetvelinde yer alan 22.08 tarife pozisyonlu %40 alkol içeren, CIF değeri 10 ABD Doları olan, 0,75 litrelik bir şişe viskinin ÖTV tutarı, bu veriler çerçevesinde kaç TL’dir?

(ÖTV Kanunu III sayılı listede vergi oranı %50 Asgari Maktu

Vergi Tutarı 600 TL/litre) (1 ABD Doları = 10 TL alınacaktır,

ÖTV dışındaki vergiler hesaplamada dikkate alınmayacaktır)

**Şıklar:**

- **a)** 50 TL
- **b)** 180 TL ✓
- **c)** 230 TL
- **d)** 240 TL
- **e)** 450 TL

**VERİLER:**

- 22.08 GTİP viski: %40 alkol, 0,75 L (1 şişe), CIF 10 USD (1 USD = 10 TL → 100 TL)
- Nispi ÖTV: %50, Asgari Maktu: 600 TL/litre (saf alkol litresi başına)
- Diğer vergiler ihmal

**ADIM ADIM ÇÖZÜM:**

1. Nispi ÖTV = 100 TL × %50 = 50 TL
2. Asgari Maktu ÖTV = 0,75 L × %40 × 600 TL/L = 180 TL
3. Asgari maktudan az olmamak üzere nispi vergi uygulanır → max(50, 180) = 180 TL

**SONUÇ:** 180 TL (b şıkkı) → Doğru şık: **B) 180 TL**

**DAYANAK:** 4760 sayılı ÖTVK m. 11-12; ÖTV (III) Sayılı Liste Uygulama Genel Tebliği (III/B/1.4)

**Python Doğrulaması:** **TAMAM** (`s083()` = `180 TL` → eşleşen şık: **B**, beklenen şık: **B**)

> **Güncel kural farkı (`GUNCEL_KURAL_FARKI`):** Güncel uygulamada 22.08 yüksek alkollü içkilerde nispi ÖTV oranı %0 olup doğrudan saf alkol litresi üzerinden AMV uygulanır (sorudaki verilerle de AMV daha yüksek olduğundan sonuç 180 TL değişmez; AMV tutarı 6 aylık dönemlerde güncellenmektedir).

> **Not:** Kaynak çözümde CIF satırı sehven '10 TL' ve '%50' oranı 'G.V.' olarak yazılmıştır; AMV hesabı (180 TL) doğrudur.

---

### Soru 84

**Konu:** Saat ithalatında Min-Max maktu sınırlı nispi GV + İGV

**Soru Metni:**

İthalatçı (A) tarafından, 91.02 tarife pozisyonunda yer alan saat cinsi eşya ithal edilmektedir. Eşyanın toplam kıymeti 5.000 adet saat için, tanesi 2 EURO üzerinden toplam 10.000 Euro’dur. İthalat Rejimi Kararında söz konusu eşyanın “Gümrük Vergisi Oranı (%)”, “4,5 MIN 0,3 EUR Adet MAX 0,8 EUR Adet” şeklinde belirtilmiştir. Eşya ayrıca %10 İlave Gümrük Vergisine tabidir.

Yukarıdaki veriler çerçevesinde eşya için ödenecek toplam gümrük vergisi ve ilave gümrük vergisi tutarı EURO cinsinden ne kadardır?

**Şıklar:**

- **a)** 1.000
- **b)** 1.450
- **c)** 2.500 ✓
- **d)** 5.000
- **e)** 6.500

**VERİLER:**

- 91.02 GTİP saat: 5.000 adet × 2 EUR = 10.000 EUR
- GV: %4,5 MIN 0,3 EUR/Adet MAX 0,8 EUR/Adet
- İGV: %10

**ADIM ADIM ÇÖZÜM:**

1. Nispi GV = 10.000 × %4,5 = 450 EUR
2. Minimum maktu GV = 5.000 × 0,3 = 1.500 EUR; Maximum maktu GV = 5.000 × 0,8 = 4.000 EUR
3. Nispi (450) < Min (1.500) olduğundan uygulanacak GV = 1.500 EUR
4. İGV = 10.000 × %10 = 1.000 EUR
5. Toplam GV + İGV = 1.500 + 1.000 = 2.500 EUR

**SONUÇ:** 2.500 EUR (c şıkkı) → Doğru şık: **C) 2.500**

**DAYANAK:** 3350 s. İthalat Rejimi Kararı Ek II Sayılı Liste; 3351 s. İGV Kararı

**Python Doğrulaması:** **TAMAM** (`s084()` = `2.500 EUR` → eşleşen şık: **C**, beklenen şık: **C**)

---

## Ortak Veri Grubu: Sorular 85, 86

### Soru 85

**Konu:** Gümrük kıymeti (EXW, GK 27/28 unsurları) *(Ortak veri grubu: 85–86)*

**Soru Metni:**

85 ve 86. soruları aşağıdaki verilere göre cevaplayınız.

I. Türkiye’de yerleşik (A) firması ABD’de yerleşik (X) firmasından sınai makine ithal etmek için anlaşmıştır. Eşya bedeli 80.000 ABD Dolarıdır.

II. Bu tutar içerisinde, faturasında ayrıca gösterilen ve alıcı lehine bilahare düzeltme yapılan 1.000 ABD Doları ihraç ülkesi dahili vergileri de bulunmaktadır.

III. (A) firması bu tutara ilave olarak, (X) firmasının Çin’den ham madde alımı nedeniyle borçlandığı (Y) firmasına olan 20.000 ABD Doları borcunu ödemeyi üstlenmiş ve ödemeyi yapmıştır.

IV. Teslim şekli EXW olup, eşya ABD’de fabrikada teslim alınmış, fabrikadan limana kadar nakliye için 500 ABD Doları ödenmiştir.

V. (A) firması eşyanın Türkiye’de İzmir limanına kadar nakliyesi için 900 ABD Doları, eşyanın nakliye sigortası bedeli olarak da 100 ABD Doları ödemiştir.

VI. Bu işlem ile ilgili olarak 3.000 ABD Doları satış komisyonu ödenmiştir.

VII. İhraç limanındaki gecikme nedeniyle 500 ABD Doları demuraj gideri ödenmiştir.

VIII. (X) firmasınca, söz konusu makinenin kullanımına ilişkin satış sözleşmesinde yer alan koşullar çerçevesinde alınan eğitim nedeniyle 1.000 ABD Doları ödenmiştir.

IX. Söz konusu makine demonte vaziyette Türkiye’ye getirilecek, ithalattan sonra (X) firması teknisyenleri tarafından (A) firmasının fabrikasında montajı yapılacaktır. Montaj bedeli 5.000 ABD Dolarıdır.

X. Makinede kullanılan kumanda paneli (A) firması tarafından 1.500 ABD Doları bedelle Japonya’dan satın alınarak bedelsiz olarak (X) firmasına göndertilmiştir.

XI. İthal konusu eşyanın, Türkiye’deki boşaltma limanında gemiden gecikmeli indirilmesi nedeniyle 500 ABD Doları demuraj gideri ödenmiştir.

XII. Eşyanın ithaline kadar boşaltma limanında antrepoda depolanması nedeniyle, beyannamenin tescil tarihine kadar 500 TL ardiye ücreti ödenmiştir, tescil tarihinden sonra eşyanın depolanması için ise ayrıca 500 TL daha ödenmiştir.

XIII. Eşyanın gümrük işlemleri ile ilgili olarak, beyanname tescilinden önce gümrük personelince yapılan fazla mesai nedeniyle 500 TL fazla mesai ücreti ödenmiştir.

XIV. İthalat işlemleri nedeniyle gümrük müşavirine 1.000 TL ödenmiştir.

XV. Eşyanın boşaltma limanından Ankara’da bulunan fabrikasına kadar nakliyesi için 5.000 TL ödenmiştir Yukarıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymeti kaç TL’dir? (Döviz kuru: 1 Dolar = 1 TL)

**Şıklar:**

- **a)** 105.500 TL
- **b)** 106.000 TL
- **c)** 106.500 TL ✓
- **d)** 108.500 TL
- **e)** 111.500 TL

**VERİLER:**

- EXW eşya bedeli: 80.000 USD (içinde ayrı gösterilen ve alıcı lehine düşülen 1.000 USD ihraç ülkesi dahili vergisi var)
- Satıcının üçüncü kişiye (Y) borcunun üstlenilmesi: 20.000 USD
- ABD fabrika-liman ara nakliye: 500 USD; İzmir limanına navlun: 900 USD; sigorta: 100 USD
- Satış komisyonu: 3.000 USD; ihraç limanı demuraj: 500 USD
- Sözleşme koşulu eğitim gideri: 1.000 USD; Japonya'dan bedelsiz sağlanan kumanda paneli: 1.500 USD
- İthalattan sonra montaj: 5.000 USD; TR boşaltma limanı demuraj: 500 USD
- Antrepo ardiyesi: tescil öncesi 500 TL + tescil sonrası 500 TL; tescil öncesi fazla mesai: 500 TL
- Gümrük müşaviri: 1.000 TL; boşaltma limanı-Ankara nakliye: 5.000 TL; Kur: 1 USD = 1 TL

**ADIM ADIM ÇÖZÜM:**

1. İhraç ülkesi dahili vergisi faturada ayrı gösterilip alıcı lehine düşüldüğünden net eşya bedeli = 80.000 - 1.000 = 79.000 USD (GY 45/1-b).
2. Satıcı borcunun ödenmesi (+20.000), yurt dışı ara nakliye (+500), navlun+sigorta (+1.000), satış komisyonu (+3.000), ihraç limanı demurajı (+500), satış koşulu eğitim (+1.000) ve Japonya'dan sağlanan kumanda paneli (+1.500) kıymete eklenir.
3. İthalattan sonra montaj (5.000), Türkiye'de demuraj (500), ardiye (500+500), fazla mesai (500), müşavirlik (1.000) ve yurt içi nakliye (5.000) GK 28 gereği kıymete dahil edilmez.
4. Gümrük kıymeti = 79.000 + 20.000 + 500 + 1.000 + 3.000 + 500 + 1.000 + 1.500 = 106.500 TL.

**SONUÇ:** 106.500 TL (C) → Doğru şık: **C) 106.500 TL**

**DAYANAK:** 4458 s. GK m.24/3-a, m.27/1-a-b-e, m.28; GY m.45/1-b; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s085()` = `106.500 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 86

**Konu:** İthalatta KDV matrahı (KDVK 21) *(Ortak veri grubu: 85–86)*

**Soru Metni:**

Yukarıdaki veriler çerçevesinde ithalatta KDV matrahı kaç TL’dir? (Diğer vergiler ihmal edilmiştir)

**Şıklar:**

- **a)** 107.000 TL
- **b)** 107.500 TL
- **c)** 107.700 TL
- **d)** 108.000 TL ✓
- **e)** 110.000 TL

**VERİLER:**

- Soru 85 gümrük kıymeti: 106.500 TL (diğer vergiler ihmal)
- Türkiye'de boşaltma limanı demurajı: 500 USD (= 500 TL)
- Beyanname tescil tarihine kadar ardiye: 500 TL (tescil sonrası 500 TL hariç)
- Beyanname tescil öncesi fazla mesai ücreti: 500 TL
- Gümrük müşaviri (1.000 TL), yurt içi nakliye (5.000 TL) ve ithalat sonrası montaj (5.000 USD) hariç

**ADIM ADIM ÇÖZÜM:**

1. KDVK m.21/a uyarınca gümrük kıymeti = 106.500 TL.
2. KDVK m.21/c uyarınca beyanname tescil tarihine kadar yapılan ve vergilendirilmeyen giderler eklenir: TR demuraj (+500), tescil öncesi ardiye (+500), tescil öncesi fazla mesai (+500).
3. Gümrük müşavirliği (KDV'li hizmet), yurt içi nakliye (tescil sonrası/KDV'li), tescil sonrası ardiye ve ithalattan sonra montaj KDV matrahına girmez.
4. KDV matrahı = 106.500 + 500 + 500 + 500 = 108.000 TL.

**SONUÇ:** 108.000 TL (D) → Doğru şık: **D) 108.000 TL**

**DAYANAK:** 3065 s. KDVK m.21/a-c; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s086()` = `108.000 TL` → eşleşen şık: **D**, beklenen şık: **D**)

---

## Ortak Veri Grubu: Sorular 87, 88

### Soru 87

**Konu:** Gümrük kıymeti (EXW, ara nakliye, bağımsız test, antrepo) *(Ortak veri grubu: 87–88)*

**Soru Metni:**

Yükümlü (M.A), Çin’de bulunan satıcı (X)’ten toplam 500.000 Dolara 5 adet tıbbi cihaz satın almıştır. Teslim şekli EXW olup, cihazlar (X) firmasının Çin’deki fabrikasından teslim alınmıştır.

Cihazların fabrikadan ihraç limanı olan şangay limanındaki antrepoya kadar taşınması için 2.000 Dolar ödenmiştir. Cihazlar teslim alınmadan önce (X) firması ile yapılan sözleşmeden bağımsız olarak (Y) firmasına test ücreti olarak 1.000 Dolar ödemiştir.

Eşyaların Çin’den İskenderun limanına kadar nakliyesi ile ilgili olarak 5.000 Dolar navlun ve sigorta ödenmiştir. İskenderun limanında eşyaların gümrükleme işlemleri bitirilip Konya’daki tesislere sevkine kadar kaldığı antrepoda kalış ücreti olarak 2.000 Dolar ödenmiştir. Bu tutarın 500 Dolar beyannamenin tescil tarihinden sonraki süreye ilişkindir. İskenderun limanından Konya’daki tesislere kadarki nakliye için de 5.000 TL ödenmiştir.

Bu işleme ilişkin Gümrük kıymeti ne kadardır? (1 $ = 10 TL)

**Şıklar:**

- **a)** 5.070.000 ✓
- **b)** 5.080.000
- **c)** 5.085.000
- **d)** 5.100.000
- **e)** 5.105.000

**VERİLER:**

- 5 adet tıbbi cihaz toplam EXW bedeli: 500.000 USD
- Fabrikadan Şanghay limanı antreposuna ara nakliye: 2.000 USD
- Satış sözleşmesinden bağımsız olarak (Y) firmasına ödenen test ücreti: 1.000 USD
- Çin-İskenderun navlun ve sigorta: 5.000 USD
- İskenderun antrepo kalış ücreti: 2.000 USD (500 USD tescil sonrası)
- İskenderun-Konya yurt içi nakliye: 5.000 TL; Kur: 1 USD = 10 TL

**ADIM ADIM ÇÖZÜM:**

1. EXW bedel (500.000 USD) + yurt dışı ara nakliye (2.000 USD) + Çin-İskenderun navlun ve sigorta (5.000 USD) = 507.000 USD (GK 27/1-e).
2. Satış sözleşmesinden bağımsız alıcı hesabına yapılan test ücreti (1.000 USD), antrepo ardiyesi (2.000 USD) ve yurt içi nakliye (5.000 TL) gümrük kıymetine dahil edilmez.
3. TL karşılığı = 507.000 × 10 = 5.070.000 TL.

**SONUÇ:** 5.070.000 TL (A) → Doğru şık: **A) 5.070.000**

**DAYANAK:** 4458 s. GK m.24, m.27/1-e, m.28, m.30

**Python Doğrulaması:** **TAMAM** (`s087()` = `5.070.000 TL` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 88

**Konu:** İthalatta KDV matrahı (bağımsız test ve tescil öncesi antrepo) *(Ortak veri grubu: 87–88)*

**Soru Metni:**

Bir önceki sorudaki veriler çerçevesinde ithalatta KDV matrahı kaç TL’dir?

**Şıklar:**

- **a)** 5.070.000
- **b)** 5.080.000
- **c)** 5.085.000
- **d)** 5.095.000 ✓
- **e)** 5.150.000

**VERİLER:**

- Soru 87 gümrük kıymeti: 507.000 USD (= 5.070.000 TL)
- Sözleşmeden bağımsız test ücreti (tescil öncesi): 1.000 USD (= 10.000 TL)
- İskenderun antrepo kalış ücreti: toplam 2.000 USD; tescil sonrası 500 USD -> tescil öncesi 1.500 USD (= 15.000 TL)
- İskenderun-Konya yurt içi nakliye (tescil sonrası): 5.000 TL; Kur: 1 USD = 10 TL

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti = 507.000 USD = 5.070.000 TL.
2. Tescil öncesi yapılan ve vergilendirilmeyen bağımsız test ücreti (+1.000 USD = +10.000 TL) ve tescil öncesi antrepo ardiyesi (+1.500 USD = +15.000 TL) KDVK 21/c gereği KDV matrahına eklenir.
3. Tescil sonrası antrepo ücreti (500 USD) ve yurt içi nakliye (5.000 TL) KDV matrahına dahil edilmez.
4. KDV matrahı = (507.000 + 1.000 + 1.500) × 10 = 509.500 × 10 = 5.095.000 TL.

**SONUÇ:** 5.095.000 TL (D) → Doğru şık: **D) 5.095.000**

**DAYANAK:** 3065 s. KDVK m.21/a-c

**Python Doğrulaması:** **TAMAM** (`s088()` = `5.095.000 TL` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 89

**Konu:** Kendi kendini taşıyan deniz taşıtının gümrük kıymeti

**Soru Metni:**

Has Gemicilik şirketi 5.000.000 Dolar bedelle Güney Kore’den satın aldığı Dökme yük gemisini ithal etmektedir. Güney Kore’de teslim alındıktan sonra Türkiye’ye sürülerek, kendi kendini taşımak suretiyle getirilen geminin, yolculuk öncesinde uzun yola hazırlık için bakım ve servis hizmeti 10.000 Dolara yaptırılmış, Güney Kore’den Türkiye’ye getirilmesi için 100.000 Dolar akaryakıt masrafı yapılmış, liman hizmeti olarak 1.000 dolar, personel gideri olarak 30.000 Dolar ödenmiştir.

Bu ithalat işlemi ile ilgili olarak gümrük kıymeti Dolar olarak ne kadardır?

**Şıklar:**

- **a)** 5.000.000
- **b)** 5.100.000
- **c)** 5.130.000
- **d)** 5.131.000 ✓
- **e)** 5.141.000

**VERİLER:**

- Dökme yük gemisi alış bedeli (Güney Kore): 5.000.000 USD
- Yolculuk öncesi bakım ve servis hizmeti: 10.000 USD
- Güney Kore-Türkiye akaryakıt masrafı: 100.000 USD
- Liman hizmeti: 1.000 USD; personel gideri: 30.000 USD

**ADIM ADIM ÇÖZÜM:**

1. 2008/24 sayılı Genelge uyarınca kendi kendini taşımak suretiyle gelen hava ve deniz taşıtlarının Türkiye'deki giriş limanına kadar sarf ettikleri akaryakıt, o sefere mahsus yer/liman hizmetleri ve personel giderleri nakliye gideri olarak kıymete eklenir.
2. Yolculuk öncesi bakım ve servis gideri (10.000 USD) bu kapsama girmediğinden kıymete dahil edilmez.
3. Gümrük kıymeti = 5.000.000 + 100.000 + 1.000 + 30.000 = 5.131.000 USD.

**SONUÇ:** 5.131.000 USD (D) → Doğru şık: **D) 5.131.000**

**DAYANAK:** 4458 s. GK m.27/1-e; 2008/24 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s089()` = `5.131.000 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 90

**Konu:** Serbest bölgeden ithalatta gümrük kıymeti ve depolama gideri

**Soru Metni:**

(M.A) firması, Tayvan'dan 10.000 Dolara EXW teslim şekline göre satın aldığı elektronik aksamı, 3.000 Dolar navlun ve sigorta gideri yaparak Mersin Serbest Bölgesine getirmiş, burada bir ay muhafaza ettikten sonra da ithalatçı (B) firmasına satmıştır.

Satış faturasında eşyanın satış fiyatı 15.500 Dolar olarak belirtilmiş, bu fiyatın içinde 1.000 Dolar tutarında eşyanın serbest bölgede depolama masrafının bulunduğu gösterilmiştir. (M.A) firması, bu eşyaların satın alınması ile ilgili olarak Tayvan’daki komisyoncuya ayrıca, 500 Dolar ödemiştir. (B) firmasınca yapılacak ithalat işlemine ilişkin gümrük kıymeti Dolar olarak ne kadardır?

**Şıklar:**

- **a)** 13.500
- **b)** 14.500 ✓
- **c)** 15.000
- **d)** 15.500
- **e)** 16.000

**VERİLER:**

- (M.A) firmasının Tayvan'dan alış maliyeti: 10.000 USD EXW + 3.000 USD navlun/sigorta + 500 USD komisyoncu
- (M.A)'nın Mersin Serbest Bölgesinden ithalatçı (B)'ye satış faturası: 15.500 USD
- Satış faturasında ayrı gösterilen serbest bölge depolama masrafı: 1.000 USD

**ADIM ADIM ÇÖZÜM:**

1. (B) firmasının ithalatında Türkiye'ye ihraç amaçlı son satış olan serbest bölge satış fiyatı (15.500 USD) satış bedeli yöntemine esas alınır; (M.A)'nın önceki alış maliyetleri esas alınmaz.
2. GK m.161/1 uyarınca serbest bölgede kalış süreleri içinde depolanma ve muhafaza masrafları fiilen ödenen fiyattan ayrı gösterildiği için gümrük kıymetine dahil edilmez ve fiyattan düşülür.
3. Gümrük kıymeti = 15.500 - 1.000 = 14.500 USD.

**SONUÇ:** 14.500 USD (B) → Doğru şık: **B) 14.500**

**DAYANAK:** 4458 s. GK m.24, m.161/1

**Python Doğrulaması:** **TAMAM** (`s090()` = `14.500 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 91

**Konu:** Gözetim kıymetinde vergiler dahil toplam ödeme

**Soru Metni:**

Yükümlü (M.A), ABD’den CIF 95 Dolar birim kıymetli ithal eşyasından 10 adet satın almış, bu tutar üzerinden ödemeyi gerçekleştirmiştir. Söz konusu eşyanın, gümrük kıymeti CIF 100 Dolar/adet altında olanları ithalatta gözetim uygulamasına tabidir.

Firma, gözetim uygulamasını da dikkate alarak, gümrük kıymetini tanesi 100 Dolar/adet üzerinden 1.000 Dolar olarak beyan etmiş, işlemler de firma beyanına göre tekemmül ettirilmiştir.

Söz konusu eşya % 10 Gümrük Vergisine ve %20 KDV’ye tabidir. Yukarıda yer alan verilere göre bu ithalatla ilgili olarak firmanın yaptığı vergiler dâhil ödemeler toplamı ne kadardır?

1 $ = 1 TL)

**Şıklar:**

- **a)** 1.250 TL
- **b)** 1.254 TL
- **c)** 1.270 TL ✓
- **d)** 1.300 TL
- **e)** 1.320 TL

**VERİLER:**

- Miktar: 10 adet; gerçek CIF birim kıymet: 95 USD (toplam fiili ödeme 950 USD)
- Gözetim birim kıymeti: 100 USD (beyan edilen gümrük kıymeti 1.000 USD)
- Gümrük Vergisi: %10; KDV: %20; Kur: 1 USD = 1 TL

**ADIM ADIM ÇÖZÜM:**

1. Vergiler gözetim kıymeti (1.000 TL) üzerinden hesaplanır.
2. Gümrük Vergisi = 1.000 × %10 = 100 TL.
3. KDV matrahı = 1.000 + 100 = 1.100 TL -> KDV = 1.100 × %20 = 220 TL.
4. Firmanın fiilen ödediği eşya bedeli (950 TL) + GV (100 TL) + KDV (220 TL) = 1.270 TL.

**SONUÇ:** 1.270 TL (C) → Doğru şık: **C) 1.270 TL**

**DAYANAK:** İthalatta Gözetim Uygulanması Hakkında Mevzuat; 3065 s. KDVK m.21

**Python Doğrulaması:** **TAMAM** (`s091()` = `1.270 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Not:** 7846 sayılı CB Kararı gereği gözetim farkı (50 TL + 5 TL GV) üzerinden ödenen 11 TL KDV indirilemez ancak firmanın nakden ödediği toplam tutar (1.270 TL) değişmez.

---

### Soru 92

**Konu:** Gümrük kıymeti (alıcı destekleri, yurt içi yazılım, reklam, montaj, test)

**Soru Metni:**

Yükümlü (M.A) firması Çin’de yerleşik (Z) firmasından tekstil makineleri ithal etmektedir. Bu ithalata ilişkin veriler aşağıdaki gibidir:

I) Siparişin alınmasının ardından üretici firma, üretim için gereken malzemelerin tedariki için Çin’de bulunan tedarikçilerden 30.000 Dolar tutarında üretim için gerekli girdi satın almıştır. Bu tutarın yarısını (M.A) firması (Z) firmasına ödemiştir.

II) Tekstil makinaları elektronik aksam içermekte olup, üretim için gereken kontrol panelleri, (M.A) firması tarafından 10.000 Dolara Tayvan’daki satıcıdan satın alınarak üretici firma (Z)’ye bedelsiz olarak teslim edilmiştir.

III) Makinelerde kullanılacak bilgi işlem altyapısı için gerekli yazılım Türkiye’de bulunan (B) yazılım firmasından 10.000 Dolara tedarik edilerek ücretsiz olarak üretici firma (Z)’ye gönderilmiştir.

IV) Ayrıca, makinelerin uzaktan kontrolüne olanak sağlayacak yazılım ve bağlantı aletleri, Hindistan’da bulunan (X) teknoloji firmasından alınarak üretici (Z)’nin tesislerine gönderilmiştir. Teknik donanım için 7.000 Dolar, bu sistemin çalışması için gereken yazılım için de 8.000 Dolar ödenecektir.

Üretici firma ile yapılan anlaşmaya göre, teknik donanım bedeli ithalatçı (M.A) firması, yazılım bedeli ise üretici (Z) firması tarafından karşılanmıştır.

V) (Z) firması tarafından üretimi tamamlanan 100 adet tekstil makinesi, toplam 5.000.000 Dolar bedelle CIF İstanbul teslim şekline göre fatura edilmiş, bu tutarın tamamı faturanın ulaşmasının hemen arkasından (Z) firmasına gönderilmiştir.

VI) Söz konusu makinelerin Türkiye’de satışı için yapılan tanıtım ve reklam kampanyası için bir ABD firması ile anlaşılmış ve 10.000 Dolar ödenmiştir.

VII) Makinelerin Türkiye’ye ithalinin ardından montajlarının tamamlanıp satışa hazır hale getirilmesi için (Z) firmasından alınan hizmet karşılığında 5.000 Dolar ödenmiştir.

VIII) İthalatçı firma, ithalatı tamamlanan makineleri bağımsız bir test firması tarafından test edilmesi için Türkiye’de bulunan (C) teknik firması ile anlaşmış, makinelerin sözleşme koşullarına uygunluğunun testi karşılığında 1.000 Dolar ödenmiştir.

Bu verilere göre söz konusu işleme ilişkin gümrük kıymeti Dolar olarak ne kadardır?

**Şıklar:**

- **a)** 5.032.000 ✓
- **b)** 5.033.000
- **c)** 5.037.000
- **d)** 5.042.000
- **e)** 5.047.000

**VERİLER:**

- 100 adet tekstil makinesi CIF İstanbul fatura bedeli: 5.000.000 USD
- Üreticinin aldığı 30.000 USD girdinin alıcı tarafından üreticiye ödenen yarısı: 15.000 USD
- Tayvan'dan alınıp üreticiye bedelsiz verilen kontrol panelleri: 10.000 USD
- Türkiye'den tedarik edilip ücretsiz gönderilen yazılım: 10.000 USD
- Hindistan'dan teknik donanım (alıcı ödedi): 7.000 USD; yazılım (üretici ödedi): 8.000 USD
- Türkiye satış reklam/tanıtım: 10.000 USD; ithalat sonrası montaj: 5.000 USD; ithalat sonrası bağımsız test: 1.000 USD

**ADIM ADIM ÇÖZÜM:**

1. Esas CIF bedel = 5.000.000 USD.
2. Alıcının ayrıca üreticiye ödediği girdi payı (+15.000), Tayvan'dan bedelsiz sağlanan kontrol panelleri (+10.000) ve Hindistan'dan alıcı tarafından karşılanan teknik donanım (+7.000) GK 24/3-a ve GK 27/1-b-i gereği kıymete eklenir.
3. Türkiye'de tedarik edilen yazılım (10.000, GK 27/1-b-iv), üretici tarafından karşılanan yazılım (8.000, CIF fiyata dahil), Türkiye'deki reklam (10.000), ithalat sonrası montaj (5.000, GK 28/1-b) ve ithalat sonrası bağımsız test (1.000) kıymete eklenmez.
4. Gümrük kıymeti = 5.000.000 + 15.000 + 10.000 + 7.000 = 5.032.000 USD.

**SONUÇ:** 5.032.000 USD (A) → Doğru şık: **A) 5.032.000**

**DAYANAK:** 4458 s. GK m.24/3-a, m.27/1-b, m.28/1-b

**Python Doğrulaması:** **TAMAM** (`s092()` = `5.032.000 USD` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 93

**Konu:** Motorlu araç distribütörü ithalatında ödenecek vergiler (ÖTV II sayılı liste)

**Soru Metni:**

Motorlu araç ticareti ile uğraşan (X) firması, merkezi yurt dışında bulunan (Y) markasının Türkiye distribütörüdür. (X) firması, yurt içinde satmak üzere, 1 adet 87.03 tarife pozisyonlu (Y) marka araç ithali yapacaktır. Aracın gümrük kıymeti 50.000 Dolardır. Bu tarife pozisyonunda Gümrük Vergisi oranı %10, İlave Gümrük Vergisi oranı %10, ÖTV oranı %15 ve KDV oranı %20’dir.

Bu verilere göre, söz konusu aracın ithalinde ödenecek gümrük vergileri toplamı kaç Türk Lirasıdır? (1 $ = 1 TL)

**Şıklar:**

- **a)** 16.000
- **b)** 19.000
- **c)** 22.000 ✓
- **d)** 27.500
- **e)** 32.800

**VERİLER:**

- Motorlu araç ticareti yapan distribütör, satmak üzere 1 adet 87.03 araç ithal ediyor
- Gümrük kıymeti: 50.000 USD; Kur: 1 USD = 1 TL
- GV: %10; İGV: %10; ÖTV: %15; KDV: %20

**ADIM ADIM ÇÖZÜM:**

1. 4760 s. ÖTVK m.1/1-b ve m.2/1-b uyarınca motorlu araç ticareti yapanların satmak amacıyla kayıt ve tescile tabi 87.03 aracı ithal etmeleri 'ilk iktisap' sayılmaz; ithalatta ÖTV alınmaz (ÖTV = 0 TL).
2. GV = 50.000 × %10 = 5.000 TL.
3. İGV = 50.000 × %10 = 5.000 TL.
4. KDV matrahı = 50.000 + 5.000 + 5.000 = 60.000 TL -> KDV = 60.000 × %20 = 12.000 TL.
5. Toplam ödenecek vergiler = 5.000 + 5.000 + 12.000 = 22.000 TL.

**SONUÇ:** 22.000 TL (C) → Doğru şık: **C) 22.000**

**DAYANAK:** 4760 s. ÖTVK m.1/1-b, m.2/1-b; 3065 s. KDVK m.21

**Python Doğrulaması:** **TAMAM** (`s093()` = `22.000 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 94

**Konu:** Gümrük kıymeti (finansman faizi ve önceki yıl özel indirimi)

**Soru Metni:**

İthalatçı (M.A) firması yurt dışından yapacağı ithalat nedeniyle, satıcı firma tarafından kredilendirilecektir. İthal eşyasının toplam satış bedeli 100.000 Dolardır. Ancak firmanın 3 ay gecikmeli ödemesi nedeniyle, satıcı firmanın bulunduğu İngiltere’deki cari faiz oranı olan yıllık %6 üzerinden faiz ödenmesi hususunda anlaşma düzenlenerek imza altına alınmış, faiz tutarı faturada belirtilmiştir. Bu durumda toplam fatura tutarı 101.500 Dolar olarak hesaplanmıştır. Satıcı firma, önceki yılki satışları nedeniyle ithalatçı firmanın hak kazandığı 10.000 Doların özel indirim olarak bu eşya satışına ilişkin ödenecek tutardan düşüleceğini bildirmiştir.

Bu bilgilere göre, işleme ilişkin gümrük kıymeti Dolar olarak ne kadardır?

**Şıklar:**

- **a)** 90.000
- **b)** 91.500
- **c)** 100.000 ✓
- **d)** 101.500
- **e)** 110.000

**VERİLER:**

- Eşyanın toplam satış bedeli: 100.000 USD
- 3 ay gecikmeli ödeme için yazılı anlaşmayla İngiltere cari faiz oranı (%6/yıl) üzerinden ayrı gösterilen faiz: 1.500 USD (toplam fatura 101.500 USD)
- Önceki yılki satışlara istinaden tanınan özel indirim: 10.000 USD

**ADIM ADIM ÇÖZÜM:**

1. GK m.28/1-c ve GY m.51/1-c uyarınca yazılı finansman anlaşmasına dayanan, fiyattan ayrı gösterilen ve finansman ülkesi cari faiz oranını aşmayan 1.500 USD faiz kıymete dahil edilmez.
2. Önceki yıl satışlarına dayalı 10.000 USD'lik özel indirim, bu sevkiyata özgü mutat iskonto olmadığından gümrük kıymetinden düşülemez (GY m.45).
3. Gümrük kıymeti = 100.000 USD.

**SONUÇ:** 100.000 USD (C) → Doğru şık: **C) 100.000**

**DAYANAK:** 4458 s. GK m.28/1-c; GY m.45, m.51/1-c

**Python Doğrulaması:** **TAMAM** (`s094()` = `100.000 USD` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 95

**Konu:** Gümrük kıymeti (yeniden satış net kârından satıcıya hasıla payı)

**Soru Metni:**

Türkiye’de yerleşik (M.A) firması Kanada’da yerleşik (X) firmasından tarım ürünü ithal ederek, Ankara’daki tesislerinde perakende satışa uygun şekilde paketleme yaptıktan sonra iç piyasada satmaktadır. Satış sözleşmesine göre, ithalatçı, ithal eşyasının yeniden satışından elde ettiği net karın %25’ini satıcı (X) firmasına gönderecektir.

Sözleşmeye göre, net karın tespitinde, tekrar satış fiyatından, bu işlemle ilgili tüm giderler düşülecektir. İthal eşya için ithalatta ödenen tutar FOB 10.000 Dolar, yurt dışı navlun ve sigorta gideri 1.000 Dolar, Yurt içi taşıma giderleri 200 TL, yeniden satış için elleçleme giderleri 500 TL, ambalajlama giderleri 500 TL, tekrar satış fiyatı ise 15.000 TL’dir. (Hesaplamada vergiler ihmal edilmiştir).

Bu verilere göre, satış bedeli yöntemine göre eşyanın nihai toplam gümrük kıymeti kaç TL olacaktır? (1 $ = 1 TL)

**Şıklar:**

- **a)** 10.700
- **b)** 11.000
- **c)** 11.700 ✓
- **d)** 12.900
- **e)** 15.250

**VERİLER:**

- FOB bedel: 10.000 USD; yurt dışı navlun ve sigorta: 1.000 USD (Kur: 1 USD = 1 TL)
- Yurt içi taşıma: 200 TL; yeniden satış elleçleme: 500 TL; ambalajlama: 500 TL
- Tekrar satış fiyatı: 15.000 TL (vergiler ihmal)
- Sözleşme gereği tüm giderler düşüldükten sonra net kârın %25'i satıcıya ödenecek

**ADIM ADIM ÇÖZÜM:**

1. Başlangıç CIF bedeli = 10.000 + 1.000 = 11.000 TL.
2. İşlemle ilgili toplam giderler = 10.000 + 1.000 + 200 + 500 + 500 = 12.200 TL.
3. Net kâr = 15.000 - 12.200 = 2.800 TL.
4. Satıcıya aktarılacak hasıla payı = 2.800 × %25 = 700 TL (GK m.27/1-d gereği kıymete eklenir).
5. Nihai gümrük kıymeti = 11.000 + 700 = 11.700 TL.

**SONUÇ:** 11.700 TL (C) → Doğru şık: **C) 11.700**

**DAYANAK:** 4458 s. GK m.27/1-d, m.27/1-e

**Python Doğrulaması:** **TAMAM** (`s095()` = `11.700 TL` → eşleşen şık: **C**, beklenen şık: **C**)

---

## Ortak Veri Grubu: Sorular 96, 97

### Soru 96

**Konu:** Gümrük kıymeti (EXW, ihracat kotası, özel ambalaj, marka lisansı) *(Ortak veri grubu: 96–97)*

**Soru Metni:**

I) Türkiye’de yerleşik (M.A) firması Hindistan’da yerleşik (X) firmasından ticari marka taşıyan spor kıyafetleri satın almak üzere anlaşmıştır. 50.000 adet kıyafet için tanesi 10 Dolar üzerinden ödeme yapılacaktır. Eşyalar üretici firmanın Hindistan’da bulunan fabrikasında teslim alınacaktır.

II) Eşyaların satıcının fabrikasından, ithalatçının Ankara’da bulunan deposuna kadar taşınması işi için bir nakliye firması ile anlaşılmıştır. Firma, Hindistan'daki fabrikadan ihraç limanına kadar nakliye için 500 Dolar, Hindistan ihraç Limanı- İstanbul deniz taşımacılığı için 5.000 Dolar (sigorta dahil), İstanbul-Ankara kara taşıması için de 2.500 TL ücret almaktadır.

III) İthalatçı firma, sevkiyattan önce, Hindistan’da bulunan bir özel şirket ile eşyaların istenilen vasıflarda olup olmadığının kontrolü için anlaşmış, 1.000 Dolar ücret karşılığında bu firma, sevkiyata konu ürünleri mahallinde analize ve incelemeye tabi tutmuş ve ürünlerin satış sözleşmesindeki koşullara uygun olduğunu tespit etmiştir.

IV) Söz konusu ürünlerin ihracatı kotaya tabi olup, adet başına 1 dolar tutarındaki ihracat kotası ücreti satış sözleşmesindeki koşullara göre ithalatçı tarafından ödenmiştir.

V) Kıyafetlerin her biri özel ambalajı içinde sunulmakta olup, adet başına 1 Dolar tutarındaki bu ambalaj bedelleri ayrıca fatura edilmektedir.

VI) Ticari markalı kıyafetler ile ilgili olarak, satış sözleşmesi hükümleri uyarınca, hak sahibi ABD’de yerleşik (Y) firmasına adet başına 0,50 Dolar lisans ücreti ödenmesi gerekmekte olup, bu ödeme (A) firması tarafından gerçekleştirilmiştir.

VII) İthalat ile ilgili olarak Gümrük Laboratuvarında yapılan tahliller nedeniyle, Gümrük Yönetmeliği’nin 24 nolu ekinde yer alan tarifeye göre 2.000 TL tahlil ücreti ödenmiştir.

VIII) Beyannamenin tescilinden önce ithal eşyasının tahliyesi için ödenen ücret 1.000 TL tutarındadır.

IX) Eşyanın ithalatın yapılacağı gümrük idaresine sevki işlemleri ile ilgili olarak, serbest dolaşıma giriş beyannamesinin tescilinden önce 3.000 TL memur yolluğu ödemesi yapılmıştır.

Yukarıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymetini hesaplayınız. (1 $ = 1 TL)

**Şıklar:**

- **a)** 580.500 TL
- **b)** 605.500 TL
- **c)** 630.500 TL ✓
- **d)** 631.000 TL
- **e)** 631.500 TL

**VERİLER:**

- 50.000 adet spor kıyafeti × 10 USD (EXW Hindistan) = 500.000 USD
- Fabrika-ihraç limanı nakliye: 500 USD; Hindistan-İstanbul deniz taşıması (sigorta dahil): 5.000 USD; İstanbul-Ankara taşıma: 2.500 TL
- Sevkiyat öncesi Hindistan'da özel şirkete ödenen analiz/inceleme ücreti: 1.000 USD
- İhracat kotası ücreti (satış koşulu): 50.000 × 1 USD = 50.000 USD
- Özel ambalaj (ayrıca fatura edilen): 50.000 × 1 USD = 50.000 USD
- Marka lisans ücreti (satış sözleşmesi gereği ABD'deki Y'ye): 50.000 × 0,50 USD = 25.000 USD
- Gümrük Laboratuvarı tahlil: 2.000 TL; tescil öncesi tahliye: 1.000 TL; tescil öncesi memur yolluğu: 3.000 TL; Kur: 1 USD = 1 TL

**ADIM ADIM ÇÖZÜM:**

1. Eşya bedeli (500.000) + yurt dışı ara nakliye (500) + deniz taşıması/sigorta (5.000) + satış koşulu ihracat kotası (50.000) + özel ambalaj (50.000) + marka lisansı (25.000) kıymete dahildir.
2. Alıcının kendi hesabına yaptırdığı sevkiyat öncesi analiz/inceleme (1.000), İstanbul-Ankara taşıma (2.500), tahlil ücreti (2.000), tescil öncesi tahliye (1.000) ve memur yolluğu (3.000) kıymete girmez.
3. Gümrük kıymeti = 500.000 + 500 + 5.000 + 50.000 + 50.000 + 25.000 = 630.500 TL.

**SONUÇ:** 630.500 TL (C) → Doğru şık: **C) 630.500 TL**

**DAYANAK:** 4458 s. GK m.24/3-a, m.27/1-a-c-e, m.28

**Python Doğrulaması:** **TAMAM** (`s096()` = `630.500 TL` → eşleşen şık: **C**, beklenen şık: **C**)

> **Not:** Kaynak çözümde 1.000 USD'lik mahallinde analiz/inceleme ücreti 'satın alma komisyonu' şeklinde adlandırılmışsa da hukuki nitelikçe alıcı hesabına yapılan kalite kontrol/inceleme gideridir; her iki durumda da GK'ye girmez, KDV matrahına girer.

---

### Soru 97

**Konu:** İthalatta KDV matrahı (tescil öncesi analiz, tahliye, memur yolluğu) *(Ortak veri grubu: 96–97)*

**Soru Metni:**

Bir önceki soruda yer alan veriler dikkate alındığında ithalatta KDV matrahı ne kadardır? (diğer vergiler ihmal edilmiştir)

**Şıklar:**

- **a)** 584.500 TL
- **b)** 610.500 TL
- **c)** 631.500 TL
- **d)** 635.500 TL ✓
- **e)** 636.500 TL

**VERİLER:**

- Soru 96 gümrük kıymeti: 630.500 TL (diğer vergiler ihmal)
- Sevkiyat öncesi analiz/inceleme ücreti: 1.000 USD (= 1.000 TL)
- Beyanname tescil öncesi tahliye ücreti: 1.000 TL
- Beyanname tescil öncesi memur yolluğu: 3.000 TL
- Gümrük Laboratuvarı tahlil (2.000 TL, tescil sonrası) ve İstanbul-Ankara nakliye (2.500 TL) hariç

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti = 630.500 TL (KDVK 21/a).
2. Beyanname tesciline kadar yapılan ve vergilendirilmeyen giderler eklenir (KDVK 21/c): sevkiyat öncesi analiz (+1.000), tescil öncesi tahliye (+1.000), tescil öncesi memur yolluğu (+3.000).
3. Tescil sonrası yapılan Gümrük Laboratuvarı tahlil ücreti (2.000 TL) ve İstanbul-Ankara nakliye (2.500 TL) KDV matrahına dahil edilmez.
4. KDV matrahı = 630.500 + 1.000 + 1.000 + 3.000 = 635.500 TL.

**SONUÇ:** 635.500 TL (D) → Doğru şık: **D) 635.500 TL**

**DAYANAK:** 3065 s. KDVK m.21/a-c

**Python Doğrulaması:** **TAMAM** (`s097()` = `635.500 TL` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 98

**Konu:** Aynı eşyanın satış bedeli yöntemi — miktar düzeltmesi

**Soru Metni:**

(M.A) ithalatçısının yaptığı, tanesi 50 Dolardan beyan edilen 300 adet mutfak cihazı ithalatında eşya kıymeti satış bedeli yöntemine göre belirlenememiştir.

Gümrük idaresince yakın tarihli, aynı ticari düzeyde ithalat yapan (B) firmasının 200 adetlik aynı eşya ithalatında birim kıymetin 70 Dolar olduğu anlaşılmıştır.

Gümrük idaresince aynı eşyanın satıcısının geçerli fiyat listesi

temin edilmiş olup, buna göre satıcı: 1-100 adet satışlarda 80

Dolar, 101-200 adet satışta 70 Dolar, 201 adet ve üstü satışlarda 65 Dolar fiyatından satış yapmaktadır. Bu durumda, yukarıdaki verilere göre, ithale konu söz konusu eşyanın toplam gümrük kıymeti Dolar olarak ne kadardır?

**Şıklar:**

- **a)** 13.000
- **b)** 15.000
- **c)** 19.500 ✓
- **d)** 21.000
- **e)** 24.000

**VERİLER:**

- İthal edilen miktar: 300 adet (beyan: 50 USD/adet, satış bedeli yöntemi uygulanamıyor)
- Emsal ithalat (B firması): aynı ticari düzeyde 200 adet için 70 USD/adet
- Satıcının geçerli fiyat listesi: 1-100 adet -> 80 USD; 101-200 adet -> 70 USD; 201+ adet -> 65 USD

**ADIM ADIM ÇÖZÜM:**

1. GK m.25/2-a ve GY m.46 uyarınca aynı eşyanın satış bedeli yönteminde farklı miktarlar için nesnel ve kanıtlanabilir verilere (satıcının geçerli fiyat listesine) göre düzeltme yapılır.
2. 300 adet ithalat '201 adet ve üstü' dilimine girdiğinden birim kıymet 65 USD olarak belirlenir.
3. Toplam gümrük kıymeti = 300 × 65 = 19.500 USD.

**SONUÇ:** 19.500 USD (C) → Doğru şık: **C) 19.500**

**DAYANAK:** 4458 s. GK m.25/2-a; GY m.46

**Python Doğrulaması:** **TAMAM** (`s098()` = `19.500 USD` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 99

**Konu:** Kullanılmış araç ithalatında amortisman indirimi (fatura yılı > model yılı + 1)

**Soru Metni:**

Yükümlü (M.A) Gümrük Kanunu’nun 167’nci maddesi hükümleri çerçevesinde yurda kesin dönüş yapması nedeniyle bir adet kullanılmış araç ithal etmektedir. 2023 yılında yapılacak ithalata konu araç 2020 yılında kullanılmış olarak satın alınmış olup, söz konusu araç 2018 modeldir.

Aracın 2020 yılında kullanılmış olarak satın alınmasına ilişkin faturada kıymeti 10.000 Dolar olarak kayıtlıdır. Bu verilere göre, söz konusu araç ithalatında eşya kıymeti Dolar olarak ne kadar olacaktır?

**Şıklar:**

- **a)** 4.000
- **b)** 5.000
- **c)** 6.000
- **d)** 7.000 ✓
- **e)** 8.000

**VERİLER:**

- GK m.167 yurda kesin dönüş kapsamında 1 adet kullanılmış araç
- Model yılı: 2018; kullanılmış satın alma (fatura) yılı: 2020; ithalat yılı: 2023
- 2020 tarihli fatura kıymeti: 10.000 USD

**ADIM ADIM ÇÖZÜM:**

1. Model yılı (2018) ile fatura yılı (2020) arasında 1 yıldan fazla fark bulunduğundan araç kullanılmış olarak satın alınmıştır; ilk yıl %20 indirimi uygulanmaz.
2. 2025/06 sayılı Genelge ve 15.02.2013/03051 sayılı tasarruflu yazı uyarınca fatura yılı (2020) için amortisman yapılmaz; takip eden her yıl (6 yaş dahil) için %10 amortisman düşülür (aracın yaşı 2023 - 2018 = 5 ≤ 6).
3. Amortisman: 2021 (%10) + 2022 (%10) + 2023 (%10) = toplam %30 -> 10.000 × %30 = 3.000 USD.
4. Gümrük kıymeti = 10.000 - 3.000 = 7.000 USD.

**SONUÇ:** 7.000 USD (D) → Doğru şık: **D) 7.000**

**DAYANAK:** 4458 s. GK m.167; 2025/06 sayılı Genelge; 15.02.2013/03051 sayılı Tasarruflu Yazı

**Python Doğrulaması:** **TAMAM** (`s099()` = `7.000 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 100

**Konu:** GK 234/1-b ve 234/3 (başka gümrükte tespit sonrası kendiliğinden bildirim)

**Soru Metni:**

(X) Gümrük Müdürlüğünce yapılan bir inceleme sonucunda, Yükümlü (M.A) firmasının yaptığı bir ithalatta, düşük kıymet beyanı nedeniyle 25.000 TL eksik gümrük vergileri ödendiği anlaşılmış, bu tespitle ilgili vergi ve ceza uygulaması yönüyle gerekli işlemler başlatılmıştır. (X) Gümrük Müdürlüğünden ithal edilen eşya, aynı ticari işlem kapsamında Japonya’dan satın alınan eşyanın yarısını teşkil etmekte olup, sevkiyatın diğer yarısının işlemleri (Y) gümrük müdürlüğünden gerçekleştirilmiştir.

Bunun üzerine, (A) yükümlüsünce, aynı tutardaki noksan kıymet beyanı ve buna tekabül eden vergiler ile ilgili olarak, (Y) Gümrük Müdürlüğüne başvuruda bulunularak, noksan alınan vergilerin tahsili ve para cezaları ile ilgili olarak da Gümrük Kanunu’nun 234/3 maddesinin uygulanması talep edilmiştir.

Bu durumda, kıymet noksanlığı ile ilgili olarak uygulanacak ceza tutarı ne kadardır?

**Şıklar:**

- **a)** 7.500 TL
- **b)** 11.250 TL
- **c)** 12.500 TL
- **d)** 25.000 TL
- **e)** 75.000 TL ✓

**VERİLER:**

- (X) Gümrük Müdürlüğünde düşük kıymet beyanı nedeniyle 25.000 TL eksik vergi tespit edilmiş
- Aynı ticari işlem kapsamındaki diğer yarı sevkiyat (Y) Gümrük Müdürlüğünden ithal edilmiş (25.000 TL eksik vergi)
- Yükümlü, (X)'teki tespit üzerine (Y)'ye başvurarak GK m.234/3 talep etmiş

**ADIM ADIM ÇÖZÜM:**

1. GGM'nin 22.09.2014/2888552 sayılı yazısı gereğince başka gümrük idarelerinde son 6 ay içinde aynı konudaki aykırılığa ilişkin tespit yapılmışsa GK m.234/3 (kendiliğinden bildirim indirimi) uygulanmaz.
2. Bu nedenle (Y) Gümrük Müdürlüğü, GK m.234/1-b uyarınca vergi farkının 3 katı para cezası uygular.
3. Ceza tutarı = 25.000 × 3 = 75.000 TL.

**SONUÇ:** 75.000 TL (E) → Doğru şık: **E) 75.000 TL**

**DAYANAK:** 4458 s. GK m.234/1-b, m.234/3; GGM 22.09.2014/2888552 sayılı Yazı

**Python Doğrulaması:** **TAMAM** (`s100()` = `75.000 TL` → eşleşen şık: **E**, beklenen şık: **E**)

> **Not:** Şıklardaki 7.500 TL güncel GK 234/3 oranına (%10), 11.250 TL ise 7190 s.K. öncesi eski orana (%15) karşılık gelen çeldiricilerdir; 234/3 hiç uygulanmadığından doğru cevap 75.000 TL'dir.

---

### Soru 101

**Konu:** Uzlaşılan idari para cezasında peşin ödeme indirimi

**Soru Metni:**

Yükümlü, kendisine tatbik edilen idari para cezaları ile ilgili olarak Gümrük Uzlaşma Yönetmeliği hükümleri çerçevesinde uzlaşma talebinde bulunmuş, yapılan uzlaşma görüşmesi sonucunda 60.000 TL idari para cezası ödenmesi konusunda uzlaşmaya varılmıştır. Yükümlü ayrıca uzlaşılan tutar üzerinden, Kabahatler Kanunu hükümleri çerçevesinde peşin ödeme indirim yapılmasını talep etmiştir.

Söz konusu uzlaşılan tutarlar ile ilgili olarak ödenecek tutar ne kadardır?

**Şıklar:**

- **a)** 6.000 TL
- **b)** 18.000 TL
- **c)** 40.000 TL
- **d)** 45.000 TL
- **e)** 60.000 TL ✓

**VERİLER:**

- Uzlaşma sonucunda üzerinde uzlaşılan idari para cezası: 60.000 TL
- Yükümlü 5326 s. Kabahatler Kanunu uyarınca peşin ödeme indirimi (%25) talep ediyor

**ADIM ADIM ÇÖZÜM:**

1. 4458 s. GK m.244/6 ve Gümrük Uzlaşma Yönetmeliği m.23/1 uyarınca üzerinde uzlaşılan cezalar hakkında 5326 sayılı Kabahatler Kanunu uyarınca ayrıca peşin ödeme indiriminden yararlanılamaz.
2. Ödenecek tutar uzlaşılan tutarın tamamı olan 60.000 TL'dir.

**SONUÇ:** 60.000 TL (E) → Doğru şık: **E) 60.000 TL**

**DAYANAK:** 4458 s. GK m.244/6; Gümrük Uzlaşma Yönetmeliği m.23/1

**Python Doğrulaması:** **TAMAM** (`s101()` = `60.000 TL` → eşleşen şık: **E**, beklenen şık: **E**)

---

## Ortak Veri Grubu: Sorular 102, 103

> 102 ve 103 numaralı soruları aşağıdaki verilere göre cevaplayınız. Türkiye’de yerleşik (A) firması Çin’de yerleşik (X) firmasından ticari marka taşıyan el çantaları satın almaktadır. 1.000 adet el çantası için tanesi 50 ABD Doları üzerinden anlaşılmıştır.
> Eşyalar üretici firmanın Çin’de bulunan fabrikasında teslim alınacaktır. Eşyaların satıcının Çin’de bulunan fabrikasından, ithalatçının Ankara’da bulunan deposuna kadar taşınması işi için bir nakliye firması ile anlaşılmıştır. Firma, Çin’de bulunan fabrikadan ihraç limanına kadar nakliye için 250 ABD Doları, Çin İhraç Limanı - Mersin Limanı deniz taşımacılığı için sigorta dahil 500 ABD Doları, Mersin - Ankara kara taşıması için de 250 TL ücret almaktadır.
> İthal eşyasının Türkiye’ye kadar nakliyesi ile ilgili olarak ihraç ülkesi limanındaki gecikme için 500 ABD Doları, Türkiye’deki giriş limanına gelişten sonraki gecikme için ise 600 ABD Doları demuraj ödenmiştir.
> Satıcı firma adına çalışan komisyoncuya 500 ABD Doları komisyon ödemesi yapılmıştır. Söz konusu ürünler tüketiciye özel kılıf içinde takdim edilmekte olup, bu kılıflar (A) firması tarafından Çin’de bulunan (Y) firmasından temin edilerek (X) firmasına bedelsiz olarak gönderilmiştir. Bu kılıflar için (Y) firmasına adet başına 2 ABD Doları ödenmiştir.
> Ticari marka altında pazarlanan el çantaları ile ilgili olarak, satış sözleşmesi hükümleri uyarınca, hak sahibi ABD’de yerleşik (Z) firmasına adet başına 1 ABD Doları lisans ücreti ödenmesi gerekmekte olup ödeme (A) firması tarafından gerçekleştirilmiştir.
> İthalat ile ilgili olarak Gümrük Laboratuvarında yapılan tahliller nedeniyle, Gümrük Yönetmeliğinin 24 nolu ekinde yer alan tarifeye göre 3.000 TL tahlil ücreti ödenmiştir.
> Beyannamenin tescilinden önce ithal eşyasının tahliyesi için ödenen ücret 1.000 TL tutarındadır. İthal eşyasının ardiye gideri olarak 3.000 TL ödenmiş olup bunun 1.000 TL’lik kısmı serbest dolaşıma giriş beyannamesinin tescil tarihinden önce, 2.000 TL’si ise sonraki döneme ilişik bulunmaktadır.
> Döviz kuru: 1 ABD Doları = 1 TL

### Soru 102

**Konu:** Gümrük kıymeti (EXW, demuraj, satış komisyonu, özel kılıf, lisans) *(Ortak veri grubu: 102–103)*

**Soru Metni:**

Yukarıdaki veriler çerçevesinde, ticari işleme ilişkin gümrük kıymeti kaç TL’dir?

**Şıklar:**

- **a)** 51.000
- **b)** 58.250
- **c)** 54.000
- **d)** 54.750 ✓
- **e)** 55.000

**VERİLER:**

- 1.000 adet el çantası × 50 USD (EXW Çin) = 50.000 USD
- Fabrika-ihraç limanı nakliye: 250 USD; Çin-Mersin deniz taşıması (sigorta dahil): 500 USD; Mersin-Ankara taşıma: 250 TL
- İhraç limanı demurajı: 500 USD; Türkiye giriş limanı demurajı: 600 USD
- Satıcı adına çalışan komisyoncuya satış komisyonu: 500 USD
- (Y)'den alınıp bedelsiz gönderilen özel kılıf: 1.000 × 2 USD = 2.000 USD
- Marka lisans ücreti (satış sözleşmesi gereği ABD'deki Z'ye): 1.000 × 1 USD = 1.000 USD
- Laboratuvar tahlil: 3.000 TL; tescil öncesi tahliye: 1.000 TL; ardiye: tescil öncesi 1.000 TL + tescil sonrası 2.000 TL; Kur: 1 USD = 1 TL

**ADIM ADIM ÇÖZÜM:**

1. Eşya bedeli (50.000) + yurt dışı ara nakliye (250) + deniz taşıması/sigorta (500) + ihraç limanı demurajı (500) + satış komisyonu (500) + özel kılıf (2.000) + lisans ücreti (1.000) kıymete eklenir.
2. Mersin-Ankara nakliye (250), Türkiye giriş limanı demurajı (600), laboratuvar tahlili (3.000), tahliye (1.000) ve ardiye (1.000 + 2.000) gümrük kıymetine dahil edilmez.
3. Gümrük kıymeti = 50.000 + 250 + 500 + 500 + 500 + 2.000 + 1.000 = 54.750 TL.

**SONUÇ:** 54.750 TL (D) → Doğru şık: **D) 54.750**

**DAYANAK:** 4458 s. GK m.24, m.27/1-a-b-c-e, m.28; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s102()` = `54.750 TL` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 103

**Konu:** İthalatta KDV matrahı (TR demuraj, tescil öncesi tahliye ve ardiye) *(Ortak veri grubu: 102–103)*

**Soru Metni:**

Yukarıda yer alan veriler dikkate alındığında (diğer vergiler ihmal edilmiştir) ithalatta KDV matrahı kaç TL’dir?

**Şıklar:**

- **a)** 57.350 ✓
- **b)** 52.750
- **c)** 59.100
- **d)** 61.000
- **e)** 61.850

**VERİLER:**

- Soru 102 gümrük kıymeti: 54.750 TL (diğer vergiler ihmal)
- Türkiye giriş limanı demurajı: 600 USD (= 600 TL)
- Beyanname tescil öncesi tahliye ücreti: 1.000 TL
- Beyanname tescil öncesi ardiye ücreti: 1.000 TL (tescil sonrası 2.000 TL hariç)
- Mersin-Ankara taşıma (250 TL) ve laboratuvar tahlil ücreti (3.000 TL, tescil sonrası) hariç

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti = 54.750 TL (KDVK 21/a).
2. KDVK m.21/c ve 2009/32 Genelgesi gereği TR demurajı (+600), tescil öncesi tahliye (+1.000) ve tescil öncesi ardiye (+1.000) KDV matrahına eklenir.
3. Tescil sonrası ardiye (2.000 TL), yurt içi taşıma (250 TL) ve beyanname tescili sonrası yapılan tahlil ücreti (3.000 TL) KDV matrahına dahil edilmez.
4. KDV matrahı = 54.750 + 600 + 1.000 + 1.000 = 57.350 TL.

**SONUÇ:** 57.350 TL (A) → Doğru şık: **A) 57.350**

**DAYANAK:** 3065 s. KDVK m.21/a-c; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s103()` = `57.350 TL` → eşleşen şık: **A**, beklenen şık: **A**)

> **Not:** Kaynak çözümün son satırında 'GÜMRÜK KIYMETİ:' ifadesi yazım hatası olarak yer almaktadır; hesaplanan tutar (57.350 TL) KDV matrahıdır.

---

### Soru 104

**Konu:** İlişkili kişiden ithalatta yurt dışı transferler (dolaylı ödeme, temettü)

**Soru Metni:**

Yapılan sonradan kontrol çalışmaları sırasında, Türkiye’de bulunan (A) firmasının, ABD’de yerleşik ilişkili (X) firmasından yaptığı bir torna makinesi ithalatı ile ilgili olarak, (A) firmasınca yurt dışına yapılan transferler incelenmiştir.

Bu kapsamda (X) firmasına, CIF ithalat faturasına ilişkin olarak 1.000 ABD Doları transfer edildiği, ayrıca ithalatçının söz konusu eşya ithali nedeniyle satıcının üçüncü kişilere olan borcu için 500 ABD Doları transfer ettiği tespit edilmiştir.

Satıcıdan yapılan diğer eşya ithalatları nedeniyle yapılan transferlerin 2.000 ABD Doları olduğu, temettü ödemesi olarak 1.000 ABD Doları ödendiği anlaşılmıştır.

Eşya kıymetinin satış bedeli yöntemine göre tespit edilebileceği, ilişkinin fiyatı etkilemediği belirlenmiştir. Bu veriler çerçevesinde gümrük kıymeti kaç ABD Doları’dır?

**Şıklar:**

- **a)** 1.000
- **b)** 1.500 ✓
- **c)** 2.500
- **d)** 3.500
- **e)** 4.500

**VERİLER:**

- CIF ithalat faturası için (X) firmasına transfer: 1.000 USD
- Söz konusu eşya ithali nedeniyle satıcının üçüncü kişilere borcu için transfer: 500 USD
- Satıcıdan yapılan diğer eşya ithalatları için transfer: 2.000 USD
- Temettü ödemesi: 1.000 USD; ilişkinin fiyatı etkilemediği belirlenmiş

**ADIM ADIM ÇÖZÜM:**

1. CIF fatura bedeli (1.000 USD) ve bu eşyanın ithali nedeniyle satıcı yararına üçüncü kişiye yapılan borç ödemesi (500 USD, GK 24/3-a) gümrük kıymetine dahildir.
2. Diğer eşya ithalatlarına ilişkin transferler (2.000 USD) kıymeti belirlenecek eşya ile ilgili olmadığından, temettü ödemesi (1.000 USD) ise ithal eşyası bedeli niteliğinde olmadığından (GY 45) kıymete eklenmez.
3. Gümrük kıymeti = 1.000 + 500 = 1.500 USD.

**SONUÇ:** 1.500 USD (B) → Doğru şık: **B) 1.500**

**DAYANAK:** 4458 s. GK m.24/1, m.24/3-a; GY m.45

**Python Doğrulaması:** **TAMAM** (`s104()` = `1.500 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 105

**Konu:** CFR teslimde gümrük kıymeti (sigorta, satın alma komisyonu, reklam)

**Soru Metni:**

Türkiye’de yerleşik ithalatçı (A) firması, Kanada’da bulunan spor ayakkabı üreticisi (X) firmasından spor ayakkabıları ithal etmektedir. Toplam 5.000 çift ayakkabı için her bir çifti 10 ABD Doları fiyatta anlaşılmıştır.

Ürünlerin teslim şekli CFR olarak belirlenmiştir. Bu işlem ile ilgili olarak 500 ABD Doları satın alma komisyonu, 100 ABD Doları nakliye sigortası ödemeleri yapılmıştır.

Ayrıca ithalatçı, ithal konusu ürünler ile ilgili olarak 1.000 ABD Doları tutarında kendi hesabına pazarlama ve reklam gideri yapmıştır. Bu veriler çerçevesinde, ticari işleme ilişkin gümrük kıymeti kaç ABD Doları’dır?

**Şıklar:**

- **a)** 50.000
- **b)** 50.100 ✓
- **c)** 50.500
- **d)** 50.600
- **e)** 51.600

**VERİLER:**

- 5.000 çift spor ayakkabı × 10 USD (CFR) = 50.000 USD
- Satın alma komisyonu: 500 USD
- Nakliye sigortası: 100 USD
- İthalatçının kendi hesabına pazarlama ve reklam gideri: 1.000 USD

**ADIM ADIM ÇÖZÜM:**

1. CFR fiyata navlun dahil, sigorta hariçtir; nakliye sigortası (+100 USD) GK 27/1-e gereği kıymete eklenir.
2. Satın alma komisyonu (500 USD, GK 27/1-a-i & GK 28/1-e) ve alıcının kendi hesabına yaptığı pazarlama/reklam giderleri (1.000 USD, GY 45) kıymete dahil edilmez.
3. Gümrük kıymeti = 50.000 + 100 = 50.100 USD.

**SONUÇ:** 50.100 USD (B) → Doğru şık: **B) 50.100**

**DAYANAK:** 4458 s. GK m.27/1-a-i, m.27/1-e, m.28/1-e; GY m.45

**Python Doğrulaması:** **TAMAM** (`s105()` = `50.100 USD` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 106

**Konu:** Bedelsiz ithalatta 6 yaşından büyük otomobilin gümrük kıymeti

**Soru Metni:**

2024 yılında yurt dışından kesin dönüş yapan Yükümlü (A), yurt dışında satın aldığı tarihten beri kullanmakta olduğu bir adet otomobili bedelsiz ithalat kapsamında yurda ithal etmek istemektedir. 2015 yılında sıfır olarak aldığı araca ilişkin 30.000 Avro tutarındaki faturayı gümrüğüne ibraz etmiştir.

Bu bilgilere göre aracın 2024 yılında ithal edilmek istenmesi halinde gümrük kıymeti kaç Avro ’dur?

**Şıklar:**

- **a)** 3.000
- **b)** 6.000 ✓
- **c)** 9.000
- **d)** 20.000
- **e)** 30.000

**VERİLER:**

- Kesin dönüş kapsamında bedelsiz ithal edilecek 2015 model (2015 sıfır alış) otomobil
- 2015 tarihli fatura bedeli: 30.000 Avro; ithalat yılı: 2024

**ADIM ADIM ÇÖZÜM:**

1. Aracın yaşı = 2024 - 2015 = 9 yaş (> 6 yaş).
2. 2025/06 sayılı Genelge uyarınca 6 yaşından daha eski modeller için model yılındaki kıymetinin %20'si gümrük vergilerine esas kıymet olarak alınır.
3. Gümrük kıymeti = 30.000 × %20 = 6.000 Avro.

**SONUÇ:** 6.000 Avro (B) → Doğru şık: **B) 6.000**

**DAYANAK:** 4458 s. GK m.167; 2025/06 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s106()` = `6.000 Avro` → eşleşen şık: **B**, beklenen şık: **B**)

> **Not:** Kaynak çözümde para birimi yazım hatasıyla 'USD' yazılmışsa da soru metni ve cevap birimi Avro'dur.

---

### Soru 107

**Konu:** Sonradan kontrolde royalti kıymet noksanlığı ve 3 yıllık zamanaşımı

**Soru Metni:**

Gümrük idaresince 2024 yılında, yükümlüsünce sunulan defter, belge ve kayıtlar üzerinden yapılan inceleme sonucunda, yükümlüsünün yurt dışında yerleşik hak sahibine aşağıdaki ödemeleri yaptığı tespit edilmiştir:

- 31/1/2024 tarihli serbest dolaşıma giriş beyannamesi kapsamı eşya ile ilgili olarak sözleşme gereğince aynı tarihte 10.000 ABD Doları ticari marka hakkı için royalti ödemesi,

- 31/1/2022 tarihli serbest dolaşıma giriş beyannamesi ile ilgili olarak aynı tarihte 8.000 ABD Doları ithal eşyasının Türkiye'de çoğaltılması hakkı için yapılan royalti ödemesi,

- 31/1/2020 tarihli serbest dolaşıma giriş beyannamesi ile ilgili olarak aynı tarihte 5.000 ABD Doları telif hakkı ödemesi,

- 31/1/2018 tarihli serbest dolaşıma giriş beyannamesi ile ilgili olarak aynı tarihte 2.000 ABD Doları patent ödemesi. Bu bilgiler çerçevesinde gümrük idaresince yükümlüsünden istenilecek vergilerin hesaplanmasına esas alınacak toplam gümrük kıymeti noksanlığı kaç ABD Doları’dır?

**Şıklar:**

- **a)** 10.000 ✓
- **b)** 17.000
- **c)** 18.000
- **d)** 23.000
- **e)** 25.000

**VERİLER:**

- İnceleme yılı: 2024
- 31/1/2024 SDGB: 10.000 USD ticari marka hakkı royaltisi (sözleşme gereği)
- 31/1/2022 SDGB: 8.000 USD ithal eşyasının Türkiye'de çoğaltılması hakkı royaltisi
- 31/1/2020 SDGB: 5.000 USD telif hakkı; 31/1/2018 SDGB: 2.000 USD patent ödemesi

**ADIM ADIM ÇÖZÜM:**

1. 31/1/2024 tarihli 10.000 USD ticari marka royaltisi GK m.27/1-c gereği kıymete dahildir ve 3 yıllık zamanaşımı süresi içindedir.
2. 31/1/2022 tarihli 8.000 USD ödeme ithal eşyasının Türkiye'de çoğaltılması hakkına ilişkin olduğundan GK m.28/1-d gereği gümrük kıymetine dahil edilmez.
3. 31/1/2020 (5.000 USD) ve 31/1/2018 (2.000 USD) tarihli beyannameler için GK m.197/2'deki 3 yıllık tahakkuk zamanaşımı 2024 yılı itibarıyla dolmuştur.
4. Toplam gümrük kıymeti noksanlığı = 10.000 USD.

**SONUÇ:** 10.000 USD (A) → Doğru şık: **A) 10.000**

**DAYANAK:** 4458 s. GK m.27/1-c, m.28/1-d, m.197/2

**Python Doğrulaması:** **TAMAM** (`s107()` = `10.000 USD` → eşleşen şık: **A**, beklenen şık: **A**)

---

### Soru 108

**Konu:** 91.02 kol saatlerinde nispi + MIN/MAX maktu gümrük vergisi

**Soru Metni:**

Saat ticareti ile iştigal eden (A) firması tarafından, Türk Gümrük Tarife Cetvelinde 91.02 tarife pozisyonunda yer alan kol saatleri ithal edilmektedir.

Toplam 200 adet saat CIF İstanbul teslim şekline göre ithal edilmekte olup, serbest dolaşıma giriş beyannamesinde yer alan birinci kalemdeki 100 adet saatin tanesi 100 Avro, ikinci kalemdeki 100 adet saatin tanesi 5 Avro üzerinden fiyatlanmıştır.

İthalat Rejimi Kararında söz konusu eşyanın gümrük vergisi oranı (%) olarak “4,5 MIN 0,3 EUR Adet MAX 0,8 EUR Adet” ifadeleri yer almaktadır.

Bu eşya için hesaplanacak gümrük vergisi miktarı kaç Avro’dur?

**Şıklar:**

- **a)** 60
- **b)** 110 ✓
- **c)** 160
- **d)** 450
- **e)** 472,5

**VERİLER:**

- 1. kalem: 100 adet kol saati × 100 Avro (CIF) = 10.000 Avro
- 2. kalem: 100 adet kol saati × 5 Avro (CIF) = 500 Avro
- GV oranı: %4,5 MIN 0,3 EUR/Adet MAX 0,8 EUR/Adet

**ADIM ADIM ÇÖZÜM:**

1. Her iki kalem için de MIN = 100 × 0,3 = 30 Avro, MAX = 100 × 0,8 = 80 Avro.
2. 1. kalem nispi GV = 10.000 × %4,5 = 450 Avro -> 450 > 80 olduğundan MAX = 80 Avro uygulanır.
3. 2. kalem nispi GV = 500 × %4,5 = 22,5 Avro -> 22,5 < 30 olduğundan MIN = 30 Avro uygulanır.
4. Toplam gümrük vergisi = 80 + 30 = 110 Avro.

**SONUÇ:** 110 Avro (B) → Doğru şık: **B) 110**

**DAYANAK:** İthalat Rejimi Kararı II Sayılı Liste (91. Fasıl nispi + min/max maktu kuralı)

**Python Doğrulaması:** **TAMAM** (`s108()` = `110 Avro` → eşleşen şık: **B**, beklenen şık: **B**)

---

### Soru 109

**Konu:** İthalatta ödenecek KDV (GV, İGV, ÖTV, KDV zinciri)

**Soru Metni:**

İthalatçı (A) firması 33.07 tarife pozisyonunda yer alan traş köpüğü ithalatı yapmaktadır. CIF 8.500 ABD Doları toplam fiyat üzerinden anlaşılmış, ayrıca ticari markalı ürün için toplam 1.000 ABD Doları royalti ödenmesi sözleşme ile kararlaştırılmıştır.

Ürünlerin pazarlanması için ithalatçı tarafından reklam amacıyla 1.000 ABD Doları harcama yapılmıştır. İthalatçı tarafından ürünlerin uzun deniz yolculuğunda zarar görmemesi için 500 ABD Doları tutarında ithal eşyası ile birlikte işlem gören koruyucu ambalaj malzemesi için ödeme yapılmış, ayrıca ithalat gümrük işlemleri için 500 ABD Doları gümrük müşavirine ödenmiştir.

Söz konusu ürünle ilgili olarak vergi oranları şu şekildedir:

Gümrük Vergisi: %10; İGV: %25, KDV: %20; ÖTV: %5

Bu veriler çerçevesinde ithalatta ödenecek KDV tutarı kaç ABD Doları’dır?

**Şıklar:**

- **a)** 2.000
- **b)** 2.700
- **c)** 2.835 ✓
- **d)** 2.970
- **e)** 3.070

**VERİLER:**

- 33.07 tıraş köpüğü CIF bedeli: 8.500 USD
- Sözleşme gereği ticari marka royaltisi: 1.000 USD; koruyucu ambalaj: 500 USD
- Kendi hesabına pazarlama/reklam: 1.000 USD; gümrük müşaviri ücreti: 500 USD
- Vergi oranları: GV %10, İGV %25, ÖTV %5, KDV %20

**ADIM ADIM ÇÖZÜM:**

1. Gümrük kıymeti = 8.500 (CIF) + 1.000 (royalti, GK 27/1-c) + 500 (koruyucu ambalaj, GK 27/1-a-iii) = 10.000 USD. Pazarlama/reklam ve gümrük müşaviri ücreti dahil edilmez.
2. GV = 10.000 × %10 = 1.000 USD; İGV = 10.000 × %25 = 2.500 USD.
3. ÖTV matrahı = 10.000 + 1.000 + 2.500 = 13.500 USD -> ÖTV = 13.500 × %5 = 675 USD.
4. KDV matrahı = 13.500 + 675 = 14.175 USD -> KDV = 14.175 × %20 = 2.835 USD.

**SONUÇ:** 2.835 USD (C) → Doğru şık: **C) 2.835**

**DAYANAK:** 4458 s. GK m.27; 4760 s. ÖTVK m.11; 3065 s. KDVK m.21

**Python Doğrulaması:** **TAMAM** (`s109()` = `2.835 USD` → eşleşen şık: **C**, beklenen şık: **C**)

> **Not:** Gerçek ÖTV IV sayılı listede 33.07 pozisyonu %20 ÖTV'ye tabi olmakla birlikte soruda hesaplama için %5 oranı varsayımsal olarak verilmiştir; soru verilerine göre çözüm yapılmıştır.

---

### Soru 110

**Konu:** Gümrük kıymeti (bedelsiz sağlanan ana eşya/donanım, satış komisyonu, navlun)

**Soru Metni:**

Kanada’da yerleşik (X) firması, kar küreme aracı ve ekipmanı üretmektedir.

- Türkiye’de bulunan (A) firması, ABD’de bulunan (Y) firmasından, tanesi 10.000 ABD Dolarına satın aldığı standart 10 adet kamyonu, kar küreme ekipmanı ve donanımı monte edilmesi için, bedelsiz olarak (X) firmasına göndertmiştir.

- (X) firması bu araçlara, karla mücadele ve kar küreme amaçlı ekipman ve donanım eklemiş, bu işlemler için (A) firmasından araç başına 1.000 ABD Doları ücret almıştır.

- (X) firmasının yaptığı ekipman ve donanım ilavesi kapsamında araçlara eklenen elektronik donanım ve yazılım, Kanada’da bulunan (Z) firmasından temin edilerek doğrudan (X) firmasına bedelsiz olarak göndertilmiştir.

- (A) firması bu elektronik donanım ve yazılım karşılığında (Z) firmasına toplam 6.000 ABD Doları ödemiştir.

- (A) firması ayrıca (X) firmasının işlemlere aracılık eden komisyoncusuna da 1.000 ABD Doları ödemiştir.

- (A) firmasınca araçların Kanada’dan Türkiye’ye taşınmasına ilişkin olarak, toplam 2.500 ABD Doları navlun ve sigorta gideri ödenmiş, ayrıca, araçları taşıyan geminin Türkiye’de bulunan ithalat limanında geç tahliyesi ile ilgili olarak da, 500 ABD Doları ödenmiştir.

Bu veriler çerçevesinde, ticari işleme ilişkin gümrük kıymeti kaç ABD Doları’dır?

**Şıklar:**

- **a)** 113.500
- **b)** 118.500
- **c)** 119.000
- **d)** 119.500 ✓
- **e)** 120.000

**VERİLER:**

- ABD'den alınıp Kanada'daki (X)'e bedelsiz gönderilen 10 standart kamyon: 10 × 10.000 = 100.000 USD
- (X)'in kar küreme ekipmanı/donanım ekleme bedeli: 10 × 1.000 = 10.000 USD
- Kanada'daki (Z)'den alınıp (X)'e bedelsiz gönderilen elektronik donanım ve yazılım: 6.000 USD
- (X)'in aracılık eden komisyoncusuna ödenen satış komisyonu: 1.000 USD
- Kanada-Türkiye navlun ve sigorta: 2.500 USD; Türkiye ithalat limanı geç tahliye: 500 USD

**ADIM ADIM ÇÖZÜM:**

1. Bedelsiz sağlanan kamyonlar (+100.000, GK 27/1-b-i), ekipman/işçilik bedeli (+10.000), yurt dışından bedelsiz sağlanan elektronik donanım ve yazılım (+6.000, GK 27/1-b), satış komisyonu (+1.000, GK 27/1-a-i) ve navlun+sigorta (+2.500, GK 27/1-e) kıymete eklenir.
2. Türkiye'deki ithalat limanında geç tahliye gideri (500 USD, varış sonrası demuraj) 2009/32 Genelgesi uyarınca gümrük kıymetine dahil edilmez.
3. Gümrük kıymeti = 100.000 + 10.000 + 6.000 + 1.000 + 2.500 = 119.500 USD.

**SONUÇ:** 119.500 USD (D) → Doğru şık: **D) 119.500**

**DAYANAK:** 4458 s. GK m.24, m.27/1-a-b-e, m.28; 2009/32 sayılı Genelge

**Python Doğrulaması:** **TAMAM** (`s110()` = `119.500 USD` → eşleşen şık: **D**, beklenen şık: **D**)

---

### Soru 111

**Konu:** Gümrük kıymeti (patent kullanım bedeli, kurulum ve bağımsız anlaşma)

**Soru Metni:**

Türkiye’de yerleşik (A) firması, Japonya’da bulunan (X) firmasından elektronik eşya üretimine yönelik sınai makine ithal edecektir. Söz konusu makineler 5 adet olup, tanesi 15.000 ABD Doları fiyat üzerinden (CIF) anlaşılmıştır.

Makinaların ithalattan sonra kurulması işini de (X) firması yapacak olup, bu hizmet karşılığında makine başına 200 ABD Doları alacaktır. Patent hakkına konu söz konusu makinalar için, bu hakkın kullanım bedeli karşılığı yıllık toplam 2.000 ABD Doları ödenecektir.

Satıcı ile yapılan bağımsız ayrı bir anlaşma ile de, satıcıdan ayrıca sağlanan tescilli üretim süreçlerine göre üretilen ürünlerin satışından ilk yıl için 1.000 ABD Doları tutarın satıcıya ödenmesi kararlaştırılmıştır.

Bu veriler çerçevesinde, ticari işleme ilişkin gümrük kıymeti kaç ABD Doları’dır?

**Şıklar:**

- **a)** 75.000
- **b)** 76.000
- **c)** 77.000 ✓
- **d)** 78.000
- **e)** 79.000

**VERİLER:**

- 5 adet sınai makine × 15.000 USD (CIF) = 75.000 USD
- İthalattan sonra kurulum hizmeti: 5 × 200 = 1.000 USD
- Makineler için patent hakkı kullanım bedeli: 2.000 USD
- Bağımsız ayrı anlaşmayla tescilli üretim süreçlerine göre üretilen ürün satışından ödeme: 1.000 USD

**ADIM ADIM ÇÖZÜM:**

1. CIF bedel (75.000 USD) + makinelerle ilgili patent kullanım bedeli (2.000 USD, GK 27/1-c) kıymete dahildir.
2. İthalattan sonra kurulum gideri (1.000 USD, GK 28/1-b) ve kıymeti belirlenecek eşyanın satış koşulu olmayan bağımsız ayrı anlaşmaya dayalı ödeme (1.000 USD, GY 56) kıymete dahil edilmez.
3. Gümrük kıymeti = 75.000 + 2.000 = 77.000 USD.

**SONUÇ:** 77.000 USD (C) → Doğru şık: **C) 77.000**

**DAYANAK:** 4458 s. GK m.27/1-c, m.28/1-b; GY m.56

**Python Doğrulaması:** **TAMAM** (`s111()` = `77.000 USD` → eşleşen şık: **C**, beklenen şık: **C**)

---

### Soru 112

**Konu:** Gözetim uygulamasında indirime konu edilebilecek KDV (7846 s. CB Kararı)

**Soru Metni:**

Yükümlü (A), kıymet kriterli gözetim uygulamasına konu eşyada, ilgili gözetim tebliğinde yer alan 100.000 TL gözetim kıymetine ulaşmak amacıyla CIF 90.000 TL fatura tutarına 10.000 TL ilave ederek 100.000 TL gümrük kıymeti beyan etmiştir. %10 Gümrük vergisine tabi olan ve başkaca ithalat vergisine tabi olmayan eşya için %20 KDV tahsil edilmiştir.

Bu işlemle ilgili olarak KDV mevzuatına göre indirime konu edilebilecek KDV tutarı ne kadardır?

**Şıklar:**

- **a)** 18.000
- **b)** 19.800 ✓
- **c)** 20.000
- **d)** 22.000
- **e)** 28.000

**VERİLER:**

- Gerçek CIF fatura bedeli: 90.000 TL
- Gözetim kıymetine ulaşmak için ilave edilen (tevsik edilemeyen) tutar: 10.000 TL (beyan: 100.000 TL)
- Gümrük Vergisi: %10; başkaca ithalat vergisi yok; KDV: %20

**ADIM ADIM ÇÖZÜM:**

1. 23/11/2023 tarihli ve 7846 sayılı CB Kararı m.1/1 uyarınca gözetim nedeniyle beyan edilen tevsik edilemeyen tutar (10.000 TL) ile bu tutardan doğan GV (1.000 TL) üzerinden ödenen KDV indirilemez.
2. Toplam ödenen KDV = (100.000 + 10.000) × %20 = 22.000 TL; indirilemeyen gözetim KDV'si = (10.000 + 1.000) × %20 = 2.200 TL.
3. İndirime konu edilebilecek KDV = 22.000 - 2.200 = 19.800 TL (eşdeğer: gerçek 90.000 + 9.000 GV = 99.000 × %20 = 19.800 TL).

**SONUÇ:** 19.800 TL (B) → Doğru şık: **B) 19.800**

**DAYANAK:** 23/11/2023 tarihli ve 7846 sayılı CB Kararı m.1/1; 3065 s. KDVK m.21, m.30

**Python Doğrulaması:** **TAMAM** (`s112()` = `19.800 TL` → eşleşen şık: **B**, beklenen şık: **B**)

---
