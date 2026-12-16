# 2027 GÜNCEL GÜMRÜK MÜŞAVİRLİĞİ (GM) DENEME SINAVI (100 SORU)

- **Sınav Formatı:** Hacettepe Üniversitesi (YBÖM) Gümrük Müşavirliği Yazılı Sınavı üslubunda **100 soru**, her soru **5 şıklı (A–E)** ve tek kesin doğru cevaplıdır.
- **Mevzuat Güncellik Tarihi:** **16 Aralık 2026** itibarıyla Resmî Gazete'de yayımlanmış tüm 2026 değişiklikleri ve **01.01.2027** yürürlüklü düzenlemeler esas alınmıştır:
  - **10.12.2026 / 33456 R.G. — GGT (Gümrük İşlemleri) Seri No: 219 (Yürürlük 01.01.2027):** GK 241 usulsüzlük cezası **1.909 TL** (2 katı **3.818 TL**, 4 katı **7.636 TL**), fazla çalışma **176 / 415 / 651 TL**, GY 500/1 geri verme-kaldırma yetki sınırları **6.046.000 TL / 60.587.000 TL**.
  - **13.12.2026 / 33459 R.G. — CB Kararı 12129:** Birada (2203.00) asgari maktu ÖTV **17,8270 TL** (%63 nispi oran sabit).
  - **04.12.2026 / 33450 R.G. — Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği değişikliği:** İleri veri analitiği (YZ/makine öğrenmesi), ikincil kontrol, Sonradan Kontrol Komisyonu ve ileri veri analitiğiyle seçilenlerde bildirim–nihai yazı arasının GK 234–235 bakımından idarece tespit sayılması.
  - **27.11.2026 / 33443 R.G. — CB Kararı 12028 & Tahsilat C-10:** Aylık gecikme zammı **%3,2**, yıllık tecil faizi **%29**.
  - **27.11.2026 / 33443 R.G. — CB Kararı 12025 & 12027:** AB-Türkiye **1/2026 sayılı YYS (AEO) Karşılıklı Tanıma Kararı**; AIIB kredilerinde (ve Nisan 2026 CBK 11205 ile ADB kredilerinde) KKDF **%0**.
  - **19.11.2026 — Genelge 2026/12:** Deniz ve hava ulaştırmacılığı muafiyetinde 2014/17 mülga, 5 yeni BİLGE kodu (`97DNZ`, `BK97A`, `BK97B`, `BK972`, `97AKS`) ve yolcu hava taşıtlarında en az **20 koltuk** şartı.
  - **18.11.2026 / 33434 R.G. — CB Kararı 11992:** Türkiye-Ukrayna STA yürürlük **01.10.2026**, ürün listelerindeki gümrük vergisi indirimleri **01.01.2027**.
  - **27.03.2026 / 120421282 Yazı (Revize PEM TEV) · 07.01.2026 / 33130 R.G. (2009/15481 md. 62: 1.500 Avro ilaç/takviye gıda, AB %30 / diğer %60 / ÖTV IV +%20) · 03.01.2026 / 33126 R.G. (ETGB ihracat 600 kg / 30.000 Avro) · 24.07.2025 / 7555 s.K. (KDVK md. 21/ç) · 22.07.2025 AYM (GK 216/1 iptal) · 22.08.2025 R.G. (GY 518: 40M/20M/10M TL & GY 527: 3M/1M/40M TL) · 29.05.2025 (2025/9903 Yatırım Teşvik) · 15.03.2025 (32 s.K. 185.000 TL) · 30.12.2025 (Asgari Ücret %20, OKSB hariç).**
- **Sayısal Doğrulama:** S51–S62 hesaplama soruları [`gm_2027_hesap_test.py`](gm_2027_hesap_test.py) ile Python 3.13 ortamında doğrulanmıştır.
- **Şık Dağılımı:** **A:** 20 · **B:** 20 · **C:** 20 · **D:** 20 · **E:** 20 (Toplam: **100**)

---

## KONU DAĞILIM TABLOSU

| # | Konu Alanı | Soru Aralığı | Soru Sayısı | Öne Çıkan 2026–2027 Güncel Hükümler |
|---:|---|---|---:|---|
| 1 | Menşe ve STA | S1–S8 | 8 | Ukrayna STA (CBK 11992), Revize PEM TEV (27.03.2026), GGT 149, GTS Form A, GY Ek-5, 2006/10895 A.TR/INF 4, 1/98 Tarım |
| 2 | Beyan-SDGR & GK-Genel | S9–S17 | 9 | 04.12.2026 Sonradan Kontrol Yön., AB 1/2026 YYS Karşılıklı Tanıma (CBK 12025), GK 3, GK 57, GY 205, GY 76/3, Çoklu Konteyner, GİKY |
| 3 | Dahilde İşleme Rejimi (DİR) | S18–S23 | 6 | GK 108–115, 2006/12 Tebliğ (eşdeğer eşya, TEV, serbest bölge 3 ay, proje süresi, ikincil ürün & 13.11.2026 kumaş kırpıntısı, md. 45) |
| 4 | Transit, TIR ve ATA | S24–S29 | 6 | GGT Transit 4 (GRN 5 yıl, ortak transitte nakit yasağı), GGT TIR 1 (04.07.2026 8 idare, aktarma, Ek-10), GY 227, ATA Karnesi |
| 5 | Antrepo ve İşleticiler | S30–S34 | 5 | GY 518 (40M/20M/10M TL), GY 525 kusurlar & yıllık tarife, GY 527 (5 antrepo %25 indirim + 40M tek antrepo tavanı), GY 550 %2 verim marjı, GY 553 |
| 6 | Muafiyetler, Posta-Kargo, Sınır Ticareti & Kumanya | S35–S41 | 7 | 2009/15481 md. 62 (06.02.2026), md. 126 ETGB (600 kg/30.000 Avro), Genelge 2026/12 (5 kod & 20 koltuk), Ek-9, 4874 Sınır Ticareti, GY 482 |
| 7 | Kaçakçılıkla Mücadele (5607) | S42–S44 | 3 | 5607 md. 3, md. 4 nitelikli haller, md. 5 etkin pişmanlık & 18.01.2024 YİKOB / Ticaret–İçişleri yetkisi |
| 8 | Kambiyo, İhracat, YGM & Uluslararası Sözleşmeler | S45–S50 | 6 | 32 s.K. (185.000 TL & kıymetli maden), TCMB 1-M/konvertibl/teyit komisyonu, 2025/9903 Yatırım Teşvik, Ek-14 Rejim Kodları, YGM & Asgari Ücret %20, CISG & 7223 |
| 9 | Vergi Hesaplama & Gümrük Kıymeti Hesap Bloğu | S51–S62 | 12 | KDVK 21/ç, GK 27–28 & GY 51/9 (%3 emsal sigorta), Royalti/kalıp, GK 234/3 (%10), 04.12.2026 ileri veri analitiği, GY 527, md. 62, ÖTV III-A bira 17,8270 TL, Min-Max, DİR 234/2, GK 241 (1.909 TL) |
| 10 | İç Vergiler (KDV, ÖTV, KKDF) & Kıymet Kuramsal | S63–S69 | 7 | 2007/13033 (%20/%1/%10), ÖTV I–IV, KVK/OECD/TFA, GY 43–55, GY 53 (26. gün), KKDF AIIB/ADB %0 & takas 1 yıl |
| 11 | Yükümlülük, Teminat, Faiz, Geri Verme & Cezalar | S70–S76 | 7 | GY 500/1 (6.046M/60.587M TL), Fazla Çalışma (176/415/651 TL), Gecikme Zammı %3,2 & Tecil Faizi %29, GK 216/1 AYM iptali, GK 197/3, GK 214, GK 244/6 |
| 12 | Geçici İthalat, İthalat Rejimi, Serbest Bölge & Mahrece İade | S77–S81 | 5 | GY 171 sözlü beyan, 3350/3351 İRK/İGV, GY 424 Gümrük Statü Belgesi, Mahrece İade (Seri No: 2), GKAİR/HİR (GK 136/a) |
| 13 | Tarife ve Sınıflandırma | S82–S100 | 19 | TGTC GYK 1–6, Fasıl 01, 16, 22, 30, 42, 49, 64, 71, 90, 97, Bölüm XV, XVI, XVII notları, Bölüm/Fasıl sıralaması |
| | **TOPLAM** | **S1–S100** | **100** | ****A:** 20 · **B:** 20 · **C:** 20 · **D:** 20 · **E:** 20** |

---

## SORULAR (S1–S100)

### 1. Menşe ve Serbest Ticaret Anlaşmaları (S1–S8)

**Soru 1.** 17/11/2026 tarihli ve 11992 sayılı Cumhurbaşkanı Kararı (R.G. 18/11/2026 – 33434) uyarınca yürürlük tarihi ilan edilen Türkiye-Ukrayna Serbest Ticaret Anlaşması kapsamında, bir Türk ithalatçısı Kasım 2026 ayında Ukrayna menşeli ve anlaşmanın ürün listesinde yer alan bir sanayi eşyasını serbest dolaşıma sokmak istemektedir.

Buna göre Türkiye-Ukrayna STA'nın yürürlük tarihi ve ürün listelerindeki gümrük vergisi indirimlerinin uygulanmaya başlayacağı tarih aşağıdakilerin hangisinde birlikte ve doğru olarak verilmiştir?

A) Yürürlük: 18 Kasım 2026 — Vergi indirimleri: 18 Kasım 2026
B) Yürürlük: 1 Ekim 2026 — Vergi indirimleri: 1 Ocak 2027
C) Yürürlük: 1 Ekim 2026 — Vergi indirimleri: 1 Ekim 2026
D) Yürürlük: 1 Ocak 2027 — Vergi indirimleri: 1 Ocak 2027
E) Yürürlük: 4 Ekim 2024 — Vergi indirimleri: 1 Ekim 2026

**Soru 2.** Ticaret Bakanlığı İhracat Genel Müdürlüğünün 27/03/2026 tarihli ve 120421282 sayılı yazısı ile açıklanan Revize Pan-Avrupa-Akdeniz (Revize PEM) Menşe Kuralları kapsamında Telafi Edici Vergi (TEV) uygulamasına ilişkin olarak aşağıdaki ifadelerden hangileri doğrudur?

I. Türkiye'den AB'ye A.TR Dolaşım Belgesi ile ihraç edilen sanayi ürünlerinde, eşyanın Türk menşei kazanıp kazanmadığına bakılmaksızın bünyesindeki üçüncü ülke menşeli girdiler için TEV doğması uygulaması devam etmektedir.
II. 01/01/2026 tarihinden sonra Türkiye-AKÇT STA kapsamı ürünlerin EUR.1 Dolaşım Belgesi ile AB'ye ihracatında, bu ürünler Armonize Sistemin 50–63 üncü fasılları dışında kaldığından TEV doğmamaktadır.
III. Mısır ile 26/02/2026 itibarıyla revize kurallar uygulanmaya başlandığından eski kurallar tamamen sona ermiş olup, Mısır'a EUR-MED Dolaşım Belgesi ile yapılan ihracatlarda artık TEV tahsilatı yapılmamaktadır.

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Soru 3.** Gümrük Genel Tebliği (Gümrük İşlemleri) (Seri No: 149) hükümlerine göre, ülkemizden yapılan ihracatta düzenlenen menşe ispat ve dolaşım belgelerinin ilgili mevzuatla belirlenen form ve niteliklere uygun olarak seri numaraları verilmek suretiyle basılması, ihtiyaca göre dağıtılması, satışı ve onayı hususlarında yetkili kuruluşlar belirlenmiştir.

I. Türkiye Odalar ve Borsalar Birliği (TOBB)
II. Türkiye Esnaf ve Sanatkârları Konfederasyonu (TESK)
III. Türkiye İhracatçılar Meclisi (TİM)
IV. Uluslararası Nakliyeciler Derneği (UND)
V. Gümrük Müşavirleri Dernekleri

Yukarıda sayılan kuruluşlardan hangileri bu yetkiye sahip DEĞİLDİR?

A) Yalnız IV
B) Yalnız V
C) II ve IV
D) IV ve V
E) II, IV ve V

**Soru 4.** Türkiye'nin Genelleştirilmiş Tercihler Sistemi (GTS) kapsamında hem tercih veren hem de faydalanan ülke konumuna ilişkin olarak, Türkiye'den gerçekleştirilen ihracatta tek taraflı tercihli tarifeden yararlanmak amacıyla Form A Menşe Belgesi düzenlenebilecek ülkeler grubu aşağıdakilerin hangisinde doğru olarak verilmiştir?

A) Japonya – Avustralya – Yeni Zelanda
B) Amerika Birleşik Devletleri – Japonya – Avustralya
C) Rusya Federasyonu – Yeni Zelanda – Japonya
D) Amerika Birleşik Devletleri – Rusya Federasyonu – Avustralya
E) Rusya Federasyonu – Amerika Birleşik Devletleri – Yeni Zelanda

**Soru 5.** Bir tekstil firması, tercihli olmayan menşe kuralları çerçevesinde Türk Gümrük Tarife Cetvelinin 56.01 tarife pozisyonunda yer alan dokumaya elverişli maddelerden vatka ve bunlardan eşyayı üçüncü bir ülkede üreterek Türkiye'ye ithal edecektir.

Gümrük Yönetmeliği'nin 34 üncü maddesi ve Ek-5 listesi uyarınca, bu eşyanın üretildiği ülke menşeli sayılabilmesi için gerçekleştirilmesi gereken zorunlu işçilik veya işlem şartı aşağıdakilerden hangisidir?

A) 56.01 tarife pozisyonu dışındaki herhangi bir menşeli olmayan girdiden imalat
B) Menşeli olmayan iplikten imalat
C) Menşeli olmayan ham dokuma kumaşın boyanması ve apre edilmesi
D) İmalatın tamamlanması ve perakende satışa hazır ambalajlanması
E) Liflerden imalat

**Soru 6.** 2006/10895 sayılı Türkiye ile Avrupa Topluluğu Arasında Oluşturulan Gümrük Birliğinin Uygulanmasına İlişkin Esaslar Hakkında Karar'ın 18 inci maddesine göre, A.TR Dolaşım Belgesinin ibraz sürelerine ilişkin aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) A.TR Dolaşım Belgesinin, ihracatçı ülke gümrük idaresince vize edildiği tarihten itibaren dört ay içinde ithalatçı ülke gümrük idaresine ibraz edilmesi gerekir.
B) 'Sonradan verilmiştir' kaydını taşıyan A.TR Dolaşım Belgesi, ihracatçı gümrük idaresinin vize tarihinden itibaren dört ay içinde ithalatçı ülke gümrük idaresine ibraz edilmek zorundadır.
C) 'İkinci nüshadır' kaydını taşıyan A.TR Dolaşım Belgesinin ibraz süresi, ikinci nüshanın düzenlendiği tarihten itibaren yeniden başlayan dört aydır.
D) Basitleştirilmiş işlem usullerine göre düzenlenen A.TR Dolaşım Belgesinin, belgede belirtilen fiili ihraç tarihinden itibaren dört ay içinde ibraz edilmesi gerekir.
E) İbraz süresinin bitiminden sonra sunulan A.TR Dolaşım Belgesi, gecikmenin olağan dışı koşullardan kaynaklanması veya eşyanın süresi içinde ilgili gümrüğe arz edilmiş olması şartıyla kabul edilebilir.

**Soru 7.** Türkiye ile AB arasında Gümrük Birliği kapsamında serbest dolaşımda bulunan ve PAAMKS'ye taraf bir ülke menşeli olan eşya, Türkiye'de işlendikten sonra yine PAAMKS'ye taraf başka bir ülkeye EUR.1 Dolaşım Belgesi eşliğinde ihraç edilmek istenmektedir. İhracatçı gümrük idaresi, kendisine sunulan tedarikçi beyanının gerçekliğinin ve içeriğindeki bilgilerin doğruluğunun teyidi amacıyla ilgili bilgi formunu talep etmiştir.

2006/10895 sayılı Karar ve Yetkilendirilmiş Gümrük Müşavirliği Tebliği uyarınca, bu kapsamda talep edilen bilgi formu ile söz konusu belgeye ilişkin YGM tespit raporunun sunulma süresi aşağıdakilerden hangisinde doğru verilmiştir?

A) INF 4 Bilgi Formu — Talep yazısı tarihinden itibaren en fazla 3 ay
B) INF 4 Bilgi Formu — Talep yazısı tarihinden itibaren en fazla 5 ay
C) INF 3 Bilgi Formu — Talep yazısı tarihinden itibaren en fazla 3 ay
D) INF 2 Bilgi Formu — Talep yazısı tarihinden itibaren en fazla 6 ay
E) INF 4 Bilgi Formu — Talep yazısı tarihinden itibaren en fazla 1 ay

**Soru 8.** Türkiye ile Avrupa Birliği arasındaki ticarette 1/95 sayılı Ortaklık Konseyi Kararı (Gümrük Birliği) ile 1/98 sayılı Ortaklık Konseyi Kararı (Tarım Ürünleri) kapsamı uygulamalar hakkında aşağıdaki ifadelerden hangileri doğrudur?

I. Türkiye'nin tarım ürünleri ticaretinde AB'nin Ortak Gümrük Tarifesini (OGT) uygulama zorunluluğu bulunmamaktadır.
II. 1/98 sayılı Karar kapsamı tarım ürünlerinin Türkiye ile AB arasındaki tercihli ticaretinde menşe ispat belgesi olarak EUR.1 Dolaşım Belgesi kullanılır.
III. 01/01/2026 tarihinden sonra 1/98 sayılı Karar kapsamındaki tarım ürünlerinin EUR.1 eşliğinde AB'ye ihracatında, Revize PEM Konvansiyonu uyarınca üçüncü ülke girdileri için TEV doğmamaktadır.

A) Yalnız I
B) I ve II
C) I ve III
D) II ve III
E) I, II ve III

### 2. Beyan, Serbest Dolaşıma Giriş ve Gümrük Kanunu Genel Hükümler (S9–S17)

**Soru 9.** 04/12/2026 tarihli ve 33450 sayılı Resmî Gazete'de yayımlanarak yürürlüğe giren Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği değişikliğine göre, ileri veri analitiği (yapay zekâ ve makine öğrenmesi teknikleri) kullanılarak sonradan kontrole seçilen bir ithalatçı firmaya denetim başlangıcı yazıyla bildirilmiştir. Firma, nihai bilgilendirme yazısı henüz tebliğ edilmeden önce eksik vergi beyan ettiğini fark ederek gümrük idaresine kendiliğinden bildirimde bulunup GK md. 234/3 kapsamındaki ceza indiriminden yararlanmak istemektedir.

Güncel Yönetmelik hükmüne göre bu durumda uygulanacak hukuki sonuç aşağıdakilerden hangisidir?

A) Denetim bildiriminin tebliğinden itibaren ilk 10 gün içinde yapılan kendiliğinden bildirimlerde ceza indirimi geçerlidir.
B) Müfettiş raporu henüz düzenlenmediği için firmanın bildirimi idareden önce yapılmış sayılır ve GK md. 234/3 uyarınca %10 ceza indirimi uygulanır.
C) Yalnızca GK md. 235 kapsamındaki fiiller tespit sayılır; GK md. 234 kapsamındaki vergi farkları için kendiliğinden bildirim hakkı devam eder.
D) İleri veri analitiğiyle seçilen işlemlerde, denetimin ilgiliye yazıyla bildirildiği tarihten nihai bilgilendirme yazısının tebliğine kadar geçen süre GK md. 234 ve 235 bakımından gümrük idaresince tespit sayıldığından kendiliğinden bildirim indirimi uygulanamaz.
E) İleri veri analitiği yalnızca ikincil kontrolde kullanıldığından sonradan kontrol sürecinde GK md. 234 ve 235 açısından tespit hükmü doğurmaz.

**Soru 10.** 04/12/2026 tarihli ve 33450 sayılı Resmî Gazete ile değiştirilen Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği hükümlerine ilişkin aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Eşyanın tesliminden sonra gümrük beyannamesi ve ilgili belgelerin Genel Müdürlük veya bölge kontrol şubelerince incelenmesi 'ikincil kontrol' olarak tanımlanmıştır.
B) Kontrol programları, Bakan Yardımcısı başkanlığında yılda en az bir kez toplanacak Sonradan Kontrol Komisyonunun olumlu görüşü ve Bakan onayıyla yürürlüğe girer.
C) Müfettişin yazıyla bildirdiği vergilendirmeye ilişkin önemli tespitlere karşı kişiler 10 gün içinde görüş bildirebilir; yazılı talep hâlinde 10 güne kadar ek süre verilebilir.
D) Bölge müdürlükleri sonradan kontrol raporundaki işlemleri en geç üç ay içinde tamamlar; zamanaşımına dört aydan az kalan tespitler için cevaplı rapor düzenlenebilir.
E) Yıllık kontrol planı, Gümrükler Genel Müdürlüğü tarafından Gümrükler Muhafaza Genel Müdürlüğünün görüşü alınarak belirlenir ve ilgililere rapora ilişkin birim görüşü süresi 3 aydır.

**Soru 11.** 27/11/2026 tarihli ve 33443 sayılı Resmî Gazete'de yayımlanan 12025 sayılı Cumhurbaşkanı Kararı ile onaylanan, AB-Türkiye Gümrük İşbirliği Komitesinin 16/07/2026 tarihli ve 1/2026 sayılı Yetkilendirilmiş Yükümlü Programlarının Karşılıklı Tanınmasına İlişkin Kararı hakkında aşağıdakilerden hangileri doğrudur?

I. Karşılıklı tanıma kapsamındaki kolaylıklar, tarafların gerekli işlemleri tamamladıklarını birbirine bildirdikleri tarihi izleyen ayın ilk gününden itibaren uygulanmaya başlar.
II. Türkiye'de yerleşik YYS sahibi firmaların karşılıklı tanıma kolaylıklarından yararlanabilmesi için YYS E-Başvuru Sistemi üzerinden sertifika bilgilerinin paylaşımına onay vermeleri zorunludur.
III. Karşılıklı tanıma statüsü, muayeneye seçilen sevkiyatların öncelikli incelenmesini ve güvenlik/emniyet risk değerlendirmesinde olumlu unsur olarak dikkate alınmayı sağlar; ancak gümrük vergisi veya kontrol muafiyeti doğurmaz.

A) Yalnız I
B) I ve II
C) I ve III
D) II ve III
E) I, II ve III

**Soru 12.** 4458 sayılı Gümrük Kanunu'nun 3 üncü maddesinde yer alan temel tanımlar dikkate alındığında aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Gümrük Saymanlık Müdürlükleri, Ticaret Bakanlığı taşra teşkilatına bağlı gümrük idareleri arasında yer alır.
B) Eşyanın bir serbest bölgeye girmesi, yeniden ihracı, imhası veya gümrüğe terk edilmesi gümrükçe onaylanmış bir işlem veya kullanımdır; ancak gümrük rejimi değildir.
C) Gümrüklenmiş değer; ithal eşyası için eşyanın CIF kıymeti ile gümrük vergileri toplamını, ihraç eşyası için FOB kıymeti ile gümrük vergileri toplamını ifade eder.
D) Asıl sorumlu deyimi, transit rejiminde rejim hak sahibini ifade eder.
E) Hukuken tüzel kişilik statüsüne sahip olmamakla birlikte yürürlükteki mevzuat uyarınca hukuki tasarruflar yapma yetkisi tanınan kişiler ortaklığı da Kanun kapsamında 'kişi' sayılır.

**Soru 13.** Bir gümrük müdürlüğü, hak sahibinin henüz herhangi bir başvurusu bulunmamasına rağmen marka hakkını ihlal ettiğine dair açık deliller bulunan ve çabuk bozulabilir nitelikte olmayan bir parti hazır giyim eşyasının gümrük işlemlerini re'sen durdurmuş ve durumu hak sahibine bildirmiştir.

4458 sayılı Gümrük Kanunu'nun 57 nci maddesi uyarınca, gümrük idaresinin re'sen durdurma süresi ile kararın hak sahibine tebliğinden itibaren hak sahibinin ihtiyati tedbir kararı getirmesi gereken olağan süre ve verilebilecek azami ek süre sırasıyla aşağıdakilerin hangisinde doğru olarak verilmiştir?

A) 3 iş günü — 3 iş günü — 5 iş günü
B) 5 iş günü — 10 iş günü — 10 iş günü
C) 10 iş günü — 10 iş günü — 15 iş günü
D) 3 iş günü — 10 iş günü — 10 iş günü
E) 3 iş günü — 10 iş günü — Ek süre verilemez

**Soru 14.** Serbest dolaşıma sokulmak istenen bir sanayi eşyası, aynı anda hem dampinge karşı vergiye hem de ülkesine göre farklı oranlarda uygulanan ilave gümrük vergisine (İGV) tabidir. İthalatçı firma eşyayı doğrudan önlem uygulanan ülke menşeli olarak beyan etmiş, ancak serbest dolaşıma giriş beyannamesi ekinde menşe şahadetnamesi ibraz etmemiştir.

Gümrük Yönetmeliği'nin 205 inci maddesinin dördüncü fıkrası uyarınca gümrük idaresince yapılması gereken işlem aşağıdakilerden hangisidir?

A) Eşya doğrudan önlem uygulanan ülke menşeli beyan edildiğinden menşe şahadetnamesi aranmaksızın beyan edilen ülkeye ait oranlar üzerinden işlem tamamlanır.
B) Aynı anda birden fazla önlem veya ülkesine göre farklı oranlar söz konusu olduğundan menşe şahadetnamesi aranır; ibraz edilmemesi hâlinde tahsil edilmesi gerekenlerden en yüksek tutarlar esas alınarak işlem yapılır.
C) Beyanname tescil edilemez ve eşya 30 gün içinde mahrecine iade edilmek üzere geçici depolama yerine alınır.
D) Menşe şahadetnamesi sonradan ibraz edilmek üzere yalnız dampinge karşı vergi teminata bağlanır, İGV tahsil edilmez.
E) Yükümlü hakkında GK md. 234/1 uyarınca vergi farkının üç katı para cezası uygulanarak beyan edilen ülke oranı esas alınır.

**Soru 15.** Gümrük Yönetmeliği'nin 76 ncı maddesi uyarınca, 4458 sayılı Kanun'un 46 ncı maddesinde belirtilen (deniz yolunda 45, diğer yollarda 20 günlük) sürelerin durması ve uzatılmasına ilişkin aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Eşyanın herhangi bir adli veya idari takibata konu olması veya dış ticaret mevzuatı gereğince uygunluk belgesi, kontrol belgesi, tahlil raporu gibi belgelerin alınması sırasında geçen süreler işlem tarihinde durdurulur.
B) Süreyi durduran sebeplerin bulunduğu gerekçesiyle düzenlenen tespit ve tahakkuk belgelerinin iptali için yapılacak başvurular, ihale ilanının yayımlandığı veya perakende satış ya da tahsis kararının alındığı tarihten itibaren değerlendirilmez.
C) Kanuni süre veya verilen ek sürenin bitiminden önce yazılı başvuru üzerine gümrük müdürlüklerince süre uzatılabilir; ancak yalnızca elli günü aşan süre uzatım taleplerinde gerekçe belirtilmesi şarttır.
D) Kayıtlı posta gönderileri (taahhütlü veya APS) veya kayıtlı kargo taşımacılığı ile yapılan süre uzatım başvurularında dilekçenin postaya veya kargoya verildiği tarih esas alınır.
E) Kayıtsız posta yoluyla veya doğrudan ilgili gümrük idaresine yapılan başvurularda dilekçenin gümrük idaresinin kaydına giriş tarihi esas alınır.

**Soru 16.** Denizyolu ile Türkiye Gümrük Bölgesine getirilen ve aynı özet beyan kapsamında çok sayıda konteynerin bir arada taşındığı bir sevkiyatta, konteynerler gümrüklü sahada açılarak boşaltma listeleri düzenlenmiştir.

Özet beyan eksiklik ve fazlalık takibatına ilişkin gümrük mevzuatı hükümlerine göre aşağıdaki ifadelerden hangisi doğrudur?

A) Boşaltma listesi ile özet beyan arasında fark çıkması hâlinde takibatın yapılabilmesi için eşyanın serbest dolaşıma giriş beyannamesinin tescil edilmiş olması şarttır.
B) Konteynerler açılarak boşaltma listesi düzenlenmiş olsa dahi eksiklik ve fazlalık takibatı mutlaka yalnız konteyner adedi ve konşimento üzerinden yürütülür.
C) Özet beyan eksiklik veya fazlalıklarının yasal süresi içinde ispat edilememesi hâlinde uygulanacak idari para cezası 4458 sayılı Kanun'un 234 üncü maddesine göre belirlenir.
D) Çok sayıda konteynerin bir arada taşındığı durumlarda, konteyner açılarak boşaltma listeleri düzenlenmişse eksiklik veya fazlalık takibatı konteynerden boşaltılan eşya bazında yapılır.
E) Konteyner mühürleri sağlam olduğu sürece boşaltma listesinde tespit edilen kap fazlalığı için hiçbir şekilde özet beyan takibatı başlatılamaz.

**Soru 17.** Gümrük İşlemlerinin Kolaylaştırılması Yönetmeliği (GİKY) kapsamında Yetkilendirilmiş Yükümlü Sertifikası (YYS) sahiplerine tanınan kolaylıklar ve başvuru esasları hakkında aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Yeşil hatta işlem görmüş gümrük beyannamesine ilişkin tahakkuk eden gümrük vergilerinin, YYS sahibinin banka hesabından elektronik ortamda veya GÜMKART aracılığıyla ödenmesi zorunludur.
B) Gümrük Yönetmeliği'nin 196/1-(a) ve (ç) bentlerinde tahlile tabi tutulacağı belirtilen eşyaya ilişkin beyannameler yeşil hatta işlem görmez.
C) YYS sahibi nakliyeci kuruluşlar ile kara, deniz ve hava yolu işletmeleri, taşıdıkları eşyanın sahibinin YYS statüsü olup olmadığına bakılmaksızın tüm yükler için azaltılmış zorunlu bilgilerden oluşan özet beyan verebilir.
D) İhracatta yerinde gümrükleme izni için aranan asgari 5 milyon FOB/ABD doları fiili ihracat tutarı hesaplanırken, dış ticaret sermaye şirketi veya grup ihracatçısı gibi aracılar vasıtasıyla yapılan ihracat tutarları dikkate alınmaz.
E) Sertifika sahibi şirketin devir veya birleşme suretiyle tüzel kişiliğinin sona ermesi durumunda, yeni kurulan ya da devralan şirketin başvurusunda en az 3 yıldır fiilen faaliyette bulunma şartı aranmaz.

### 3. Dahilde İşleme Rejimi — DİR (S18–S23)

**Soru 18.** 4458 sayılı Gümrük Kanunu'nun 108 ve 109 uncu maddeleri kapsamında dahilde işleme rejimi uygulamasında 'eşdeğer eşya' ve 'önceden ihracat' esaslarına ilişkin aşağıdaki ifadelerden hangisi doğrudur?

A) Eşdeğer eşya, işlem görmüş ürünlerin imali için ithal eşyasının yerine kullanılan serbest dolaşımda bulunan eşyadır; eşdeğer eşyadan elde edilen işlem görmüş ürünlerin ithal eşyasının serbest dolaşıma girmesinden önce TGB dışına ihracına izin verilebilir.
B) Eşdeğer eşya yalnızca antrepo rejiminde bulunan serbest dolaşımda olmayan eşyadan seçilebilir.
C) Önceden ihracat uygulamasında eşdeğer eşya kullanımına mevzuatla hiçbir şekilde yasaklama veya kısıtlama getirilemez.
D) Eşdeğer eşya kullanımında işlem görmüş ürünün ihracatından önce ithal eşyasının mutlaka Türkiye Gümrük Bölgesine fiilen girmiş olması şarttır.
E) Eşdeğer eşya, işleme faaliyetleri sonucunda asıl işlem görmüş ürünle birlikte kendiliğinden ortaya çıkan tali ürünleri ifade eder.

**Soru 19.** İhracat: 2006/12 sayılı Dahilde İşleme Rejimi Tebliği'nin 33 üncü maddesi ile 4458 sayılı Gümrük Kanunu'nun 194 üncü maddesi uyarınca Telafi Edici Vergi (TEV) uygulamasına ilişkin aşağıdaki ifadelerden hangileri doğrudur?

I. DİİB kapsamında üçüncü ülke menşeli girdi kullanılarak elde edilen sanayi ürününün A.TR Dolaşım Belgesi eşliğinde AB üyesi ülkeye ihracatında, söz konusu girdi için TEV doğar.
II. İthalatın tercihli rejim kapsamında yapıldığı menşe (kaynak) ülke ile ihracatın yapıldığı varış ülkesi aynı ise girdi ve nihai ürüne bakılmaksızın TEV tahsilatı aranmaz.
III. Elde edilmesinde üçüncü ülke menşeli eşya kullanılan ve AB üyesi ülkelere ihraç edilen her türlü harp araç, gereç, teçhizat, makine, cihaz ve sistemleri ile bunların yapım, bakım ve onarımlarında kullanılacak yedek parçalar için de TEV tahsilatı zorunludur.

A) Yalnız I
B) I ve II
C) I ve III
D) II ve III
E) I, II ve III

**Soru 20.** İhracat: 2006/12 sayılı Dahilde İşleme Rejimi Tebliği'nin 28 inci maddesinin ikinci fıkrasına göre, şartlı muafiyet sistemi çerçevesinde belge/izin süresi içerisinde serbest bölgelere gerçekleştirilen ihracatın taahhüt kapatmada kabul edilebilmesi için eşyanın en geç belge/izin süresi bitiminden itibaren 3 (üç) ay içerisinde aşağıdakilerden hangisine konu edildiğinin tevsiki şartı kapsamında YER ALMAZ?

A) Serbest bölgelerden başka bir ülkeye satışının yapılması
B) Yatırım Teşvik Belgesi veya bir başka belge/izin kapsamında Türkiye Gümrük Bölgesine ithalatının yapılması
C) Serbest bölgelerde yerleşik gemi inşa faaliyetinde bulunan firmalara gemi inşasında kullanılmak üzere teslim edilmesi
D) Serbest bölge içinde faaliyet gösteren başka bir kullanıcıya, belge süresi bitiminden sonraki 6 ay içinde devredilerek stoklarda bekletilmesi
E) Serbest bölgelerden kara, deniz ve hava taşıtlarına kumanya olarak veya gümrüksüz satış mağazalarına teslim edilmesi

**Soru 21.** Üretim süreci 18 ay süren bir komple tesis ihracatı için proje süresi kadar düzenlenen Dahilde İşleme İzin Belgesi (DİİB) sahibi bir firma, belge kapsamında gerçekleştirdiği üretim ve ihracat performansı nedeniyle ek süre talep etmek istemektedir.

İhracat: 2006/12 sayılı DİR Tebliği'nin 20, 21 ve 22 nci maddelerine göre belge süresinin son günü, DİİB ek süre müracaat süresi ve performans esasına dayalı ek süre için aranan asgari gerçekleşme oranı aşağıdakilerden hangisinde doğru olarak verilmiştir?

A) Belge tarihindeki gün — Belge süresi sonundan itibaren 2 ay — En az %20
B) Süre bitiminin rastladığı ayın son günü — Belge süresi sonundan itibaren 3 ay — En az %25
C) Süre bitiminin rastladığı ayın son günü — Belge süresi sonundan itibaren 1 ay — En az %50
D) Belge tarihindeki gün — Belge süresi sonundan itibaren 3 ay — En az %25
E) Süre bitiminin rastladığı ayın son günü — Belge süresi sonundan itibaren 2 ay — En az %30

**Soru 22.** Dahilde işleme rejimi kapsamında konfeksiyon ihracatı yapan bir işletmede, asıl işlem görmüş ürünün üretimi sırasında elde edilen ikincil işlem görmüş ürün niteliğindeki kumaş kırpıntılarının serbest dolaşıma sokulması talep edilmektedir.

4458 sayılı Gümrük Kanunu'nun 115 inci maddesi ve Ticaret Bakanlığının 13/11/2026 tarihli ve 128536369 sayılı yazısı birlikte değerlendirildiğinde aşağıdaki ifadelerden hangisi doğrudur?

A) İkincil işlem görmüş ürünlerin serbest dolaşıma sokulmasında ithalat vergileri, asıl ürünün ihraç edilen kısmı oranında ikincil ürünlerin SDGR beyannamesinin tescil tarihindeki vergi oranı ve unsurlarına göre hesaplanır; ancak izin hak sahibi GK md. 114 usulünü talep edebilir ve kumaş kırpıntıları 2020/9 gözetim kaydından muaf değildir.
B) İkincil işlem görmüş ürünlerin tamamı her koşulda sıfır gümrük vergisiyle serbest dolaşıma girer ve 2020/9 sayılı Gözetim Tebliğinden muaftır.
C) İkincil işlem görmüş ürünlerin vergilendirilmesinde izin hak sahibinin GK md. 114 usulünü talep etme hakkı bulunmamakta, yalnız SDGR tescil tarihi uygulanmaktadır.
D) DİR kapsamında oluşan kumaş kırpıntıları üretim artığı sayıldığından 13/11/2026 tarihli Bakanlık yazısıyla 2020/9 sayılı Tebliğ kapsamındaki kayda alma uygulamasından muaf tutulmuştur.
E) İkincil işlem görmüş ürünler serbest dolaşıma sokulamaz; yalnızca üçüncü ülkelere ihraç veya gümrük gözetiminde imha edilebilir.

**Soru 23.** İhracat: 2006/12 sayılı Dahilde İşleme Rejimi Tebliği'nin 45 inci maddesine (Dahilde İşleme Tedbirlerine Uyulmaması) göre, belge/izin kapsamında ithal edilen işletme malzemesi ile değişmemiş eşyanın CIF ithal tutarının, gerçekleşen FOB ihraç tutarına oranında aşılmaması gereken genel sınırlar (doğal taşlar ile kıymetli maden ve taş hariç) sırasıyla aşağıdakilerin hangisinde doğru olarak verilmiştir?

A) İşletme malzemesi %1 — Değişmemiş eşya %2
B) İşletme malzemesi %2 — Değişmemiş eşya %1
C) İşletme malzemesi %5 — Değişmemiş eşya %2
D) İşletme malzemesi %10 — Değişmemiş eşya %1
E) İşletme malzemesi %2 — Değişmemiş eşya %5

### 4. Transit, TIR ve ATA Karnesi (S24–S29)

**Soru 24.** Gümrük Genel Tebliği (Transit Rejimi) (Seri No: 4) hükümlerine göre, kapsamlı teminat, Teminat Referans Numarası (GRN) ve bireysel teminat uygulamasına ilişkin aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) GRN, teminat gümrük idaresince kabul edilen kapsamlı teminat mektubu için sistem tarafından verilen teminat referans numarasıdır ve kabul tarihinden itibaren 5 yıl geçerli olacak şekilde tanımlanır.
B) Sistemde tanımlı GRN'lerin ve sertifikaların geçerlilik süresinin uzatılması için geçerlilik süresinin dolmasından en geç 1 ay önce teminat gümrük idaresine yazılı olarak başvurulur.
C) Teminat mektubunun teminat gümrük idaresince kabulü tarihinden itibaren 6 ay geçmedikçe söz konusu teminat mektubunun iadesi talep edilemez.
D) Ortak transit rejiminde bireysel teminat olarak nakit Türk Lirası veya TCMB tarafından kabul edilen dövizlerin kullanılması serbesttir.
E) Kapsamlı teminat izin başvurusunun kabul edildiğinin bildirilmesini müteakip en geç 3 ay içinde teminat mektubunun doğrudan kefil tarafından teminat gümrük idaresine sunulması gerekir.

**Soru 25.** Ortak transit rejimi kapsamında Avrupa Birliği'ne taşınacak ve serbest dolaşımda bulunan bir sanayi eşyası için hareket gümrük idaresine NCTS üzerinden transit beyanı gönderilmiş, sistem tarafından LRN üretilmiş ve beyannamenin kabulüyle MRN verilmiştir.

Gümrük Genel Tebliği (Transit Rejimi) (Seri No: 4) md. 4 ve md. 5 hükümlerine göre bu eşyanın teminat hesaplaması ile 'teminattan vazgeçme' başvurularında yetkili teminat gümrük idaresi aşağıdakilerden hangisinde doğru olarak verilmiştir?

A) Eşya serbest dolaşımda olduğundan vergi oranı sıfır kabul edilir — Yetkili idare: Hareket Gümrük Müdürlüğü
B) Tercihli tarife ve kota uygulanarak indirimli vergi esas alınır — Yetkili idare: Gümrük ve Dış Ticaret Bölge Müdürlüğü
C) Yalnızca KDV tutarı kadar teminat hesaplanır — Yetkili idare: Varış Gümrük Müdürlüğü
D) Serbest dolaşımda olma, tercihli tarife veya kota dikkate alınmaksızın en yüksek oranlar üzerinden tam tutar hesaplanır (ortak transitte serbest dolaşımda olmayan eşya sayılır) — Yetkili idare: Gümrükler Genel Müdürlüğü
E) En yüksek oranların %50'si oranında teminat hesaplanır — Yetkili idare: Ticaret Araştırmaları ve Risk Değerlendirme Genel Müdürlüğü

**Soru 26.** Geçerlilik süresinin son gününde hareket gümrük idaresi tarafından kabul edilerek yola çıkan bir TIR taşıtı, Türkiye Gümrük Bölgesi içinde trafik kazası geçirmiş ve eşyanın aynı araçla taşınması imkânsız hâle gelmiştir. Olay yerinde eşyanın aktarılması için taşıt onay belgesi bulunan başka bir taşıt temin edilememiştir.

Gümrük Genel Tebliği (TIR İşlemleri) (Seri No: 1) md. 20 (04/07/2026 değişikliği), md. 22 ve md. 58 hükümlerine göre aşağıdakilerden hangisi doğrudur?

A) Geçerlilik süresinin bitiş tarihinde kabul edilen TIR karnesi taşıma sonlandırılıncaya kadar geçerlidir; onay belgeli taşıt temin edilemediğinden eşya muayene edilip karneye uygun çıkarsa TIR karnesi sonlandırılır ve eşya transit beyannamesiyle sevk edilir.
B) TIR karnesinin geçerlilik süresi ertesi gün dolduğundan taşıma derhal geçersiz sayılır ve eşya tasfiyeye tabi tutulur.
C) Taşıt onay belgesi olmayan araca aktarma yapılsa dahi TIR karnesi sonlandırılmaz, yeni plaka karneye yazılarak TIR rejimi altında sevke devam edilir.
D) Bir TIR taşımasında hareket ve varış gümrük idarelerinin toplam sayısı en fazla dört olabilir; bu nedenle yeni bir varış idaresi belirlenemez.
E) Kaza hâlinde eşya mutlaka hareket gümrük idaresine geri gönderilir; en yakın gümrük idaresi TIR karnesini sonlandıramaz.

**Soru 27.** 1975 tarihli TIR Sözleşmesi ve 1 Seri No.lu TIR İşlemleri Gümrük Genel Tebliği (md. 61 ve Ek-10) hükümleri dikkate alındığında aşağıdaki ifadelerden hangileri doğrudur?

I. Tağyir (denatüre) edilmiş etil alkol ile metil alkol (metanol), Ek-10 yasağı kapsamında olmadığından normal TIR karnesi (Model 1) ile taşınabilir.
II. Tağyir edilmemiş etil alkol ile tafia, miktarı ne olursa olsun normal TIR karnesi (Model 1) kapsamında taşınamaz.
III. Gürcistan, Ürdün, Rusya Federasyonu ve Birleşik Arap Emirlikleri 1975 TIR Sözleşmesine taraf ülkeler arasında yer alırken, Libya sözleşmeye taraf değildir.

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Soru 28.** Gümrük Yönetmeliği'nin 227 nci maddesinde düzenlenen 'denizyolu ile transite ilişkin özel hükümler' hakkında aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Bir Türk limanından başka bir Türk limanına transit olunacak eşyayı kural olarak yalnız Türk bandıralı gemiler nakledebilir.
B) Bir Türk limanına denizyolu ile gelen serbest dolaşımda olmayan eşyanın gemiden indirilmeksizin aynı gemi ile bir başka Türk limanına taşınması durumunda mutlaka transit beyannamesi düzenlenir.
C) Türk bandıralı geminin kazan, makine veya teknesinde ortaya çıkan bir arıza sebebiyle yoluna devam edememesi hâlinde, kurtarma amacıyla yükü yabancı bir gemiye aktarılabilir.
D) Yabancı bir limana götürmek üzere Türk limanlarından eşya alan yabancı bayraklı gemilerin kaza, makine arızası, haciz veya sefer değiştirme emri gibi engellerle yükünü bir Türk limanında başka bir gemiye nakletmesine izin verilir.
E) Serbest dolaşımda bulunan ve bulunmayan eşyayı birlikte taşıyan Türk bandıralı gemilerin sahip, kaptan veya acenteleri bu iki eşyanın karışmaması için ayrı yer/bölümlere koymak veya gümrüğün uygun göreceği tedbirleri almak zorundadır.

**Soru 29.** Gümrük Genel Tebliği (Geçici İthalat) (Seri No: 4) hükümlerine göre ATA Karnesi uygulamasına ilişkin aşağıdaki ifadelerden hangisi doğrudur?

A) ATA Karnesi, ticari taşıma araçlarının Türkiye'ye geçici ithalinde de temel gümrük beyannamesi olarak kullanılır.
B) ATA Karnesi posta trafiğinde gelen geçici ithal eşyası için de gümrük idarelerince kabul edilir.
C) ATA Karnesi kapsamında geçici ithal edilen eşyanın yurda girişi nedeniyle karne sahiplerinin pasaportlarına özel işaret konulması zorunludur.
D) ATA Karnesi kapsamı eşya giriş gümrük idaresine varışından önce elektronik olarak beyan edilebilir; Ek B1 (sergi/fuar) ve Ek B3 kapsamı eşyaya geçici ithal tarihinden itibaren 6 aydan az olmamak üzere yurtta kalma süresi verilir.
E) ATA Karnesinin temsilci bölümüne isim yazılmadığı durumlarda, vekâletnamenin yalnızca karne hamilinin imzasını taşıması yeterli olup noter, oda veya konsolosluk onayı aranmaz.

### 5. Antrepo ve İşleticiler (S30–S34)

**Soru 30.** 4 yıldır faaliyette bulunan bir anonim şirket, 29/05/2025 tarihli ve 9903 sayılı Yatırımlarda Devlet Yardımları Hakkında Cumhurbaşkanı Kararı eki Bölgesel Sınıflandırmaya göre 2. Bölge kapsamındaki bir ilde genel antrepo açmak üzere yatırım izni başvurusunda bulunacaktır.

Gümrük Yönetmeliği'nin 518 inci maddesinin (22/08/2025 R.G. ile değişik) güncel hükmüne göre, bu şirketin sahip olması gereken asgari ödenmiş sermaye tutarı ile yatırım izni bildiriminden itibaren tesisi hazır hâle getirerek başvurması gereken süre aşağıdakilerden hangisinde doğru verilmiştir?

A) 10.000.000 TL — 3 ay
B) 20.000.000 TL — 6 ay
C) 40.000.000 TL — 6 ay
D) 40.000.000 TL — 12 ay
E) 25.000.000 TL — 6 ay

**Soru 31.** Gümrük Yönetmeliği'nin 525 inci maddesi uyarınca antrepo şartlarına ilişkin kusurlar, yaptırımlar ve genel antrepo fiyat tarifesi hakkında aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Antrepoda Ek-80 kapsamındaki 'Hafif Kusur' tespitinde ilk tebligattan itibaren 3 ay, 'Orta Kusur' tespitinde ise 1 ay süre verilir ve bu süreler içinde antrepoya eşya girişine izin verilir.
B) Hafif kusur veya orta kusurun giderilmesi için verilen süreler en fazla bir kez ve verilen süre kadar uzatılabilir.
C) Antrepoda 'Ağır Kusur' tespit edilmesi hâlinde antrepoya eşya girişine izin verilmez.
D) Yetkilendirilmiş gümrük müşaviri ile tespit işlemi yaptıran antrepo işleticisi arasında tespit işlemi haricinde doğrudan veya dolaylı iş ilişkisinin tespiti hâlinde 1 ay süreyle antrepoya eşya alınmasına izin verilmez.
E) Genel antrepolarda uygulanacak yıllık fiyat tarifesinin Ocak ayı sonuna kadar (yeni başlayanlarda açma ve işletme izninin verildiği ayı takip eden ay sonuna kadar) bölge müdürlüğüne gönderilmemesi hâlinde ilgili antrepoya eşya girişine izin verilmez.

**Soru 32.** Akaryakıt ve ÖTV (I) sayılı liste eşyası depolamayan bir antrepo işleticisi, tamamı için yaygın götürü teminat vermek istediği 5 adet antreposuna ilişkin alan ve hacim bilgilerini ilgili bölge müdürlüğüne sunmuştur:
• 1. Antrepo: 42.000 m² genel antrepo
• 2. Antrepo: 5.500 m² genel antrepo
• 3. Antrepo: 6.200 m³ tank antrepo
• 4. Antrepo: 800 m² genel antrepo
• 5. Antrepo: 1.500 m³ tank antrepo

Gümrük Yönetmeliği'nin 527 nci maddesindeki güncel tutarlar ve yaygın götürü teminat indirim kuralına göre, bu işleticinin vermesi gereken toplam yaygın götürü teminat tutarı kaç TL'dir?

A) 30.000.000 TL
B) 40.000.000 TL
C) 45.000.000 TL
D) 48.000.000 TL
E) 60.000.000 TL

**Soru 33.** Akaryakıt/rafineri antreposunda yapılan yıl sonu muvazene işlemlerinde, antrepo işleticisi tarafından verimlilik oranı dikkate alınarak tutulan stok kayıtlarındaki mevcut miktar ile rafineri idaresinin yıl sonu envanter rakamları karşılaştırılmıştır.

Gümrük Yönetmeliği'nin 550 nci maddesine göre, kayden antrepo sahasında mevcut görülen miktar ile envanter miktarları arasında çıkabilecek eksik veya fazlalıkların hangi orana kadar olan kısmı 'verim marjı' olarak kabul edilir?

A) Yıllık ithal tutarının binde 5'ini (%0,5) aşmayan kısmı
B) Yıllık ithal tutarının %1'ini aşmayan kısmı
C) Yıllık ithal tutarının %2'sini aşmayan kısmı
D) Yıllık ithal tutarının %3'ünü aşmayan kısmı
E) Yıllık ithal tutarının %5'ini aşmayan kısmı

**Soru 34.** Gümrük Yönetmeliği'nin 553 üncü maddesi kapsamında antrepo ve geçici depolama yerlerine ilişkin açma ve işletme izin belgeleri ile harçların tahsiline dair aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) 492 sayılı Harçlar Kanununa bağlı (8) sayılı tarifede yazılı harçların peşin olarak ödenmesi ve harcın ödenmesini müteakip açma ve işletme izin belgesinin düzenlenmesi gerekir.
B) Her yıl tahsil edilecek bu harçlar, antrepo veya geçici depolama yerlerinin bağlı bulunduğu vergi dairesince tahsil edilir.
C) Harç ödenmeden açma ve işletme izin belgesi verilmesi hâlinde, bu belgelere ilişkin harçlardan belgeleri veren memurlar mükellef ile müteselsilen sorumludur.
D) Harcın tahsil edildiğine dair vergi dairesi makbuzunun veya yazısının ilgili tarafından 7 gün içinde gümrük müdürlüğüne ibrazı üzerine izin belgesi düzenlenir ve bizzat gümrük müdürü veya vekilince imzalanır.
E) Antrepolar ve geçici depolama yerleri kapatıldığı tarihten itibaren ilgili gümrük idaresinde açılan dosyalar 3 yıl süreyle saklanır; makbuzun 7 gün içinde ibraz edilmemesi hâlinde durum 30 gün içinde vergi dairesine bildirilir.

### 6. Muafiyetler, Posta-Hızlı Kargo, Sınır Ticareti ve Kumanya (S35–S41)

**Soru 35.** 07/01/2026 tarihli ve 33130 sayılı Resmî Gazete'de yayımlanıp 06/02/2026 tarihinde yürürlüğe giren değişiklikle yenilenen 2009/15481 sayılı Karar'ın 62 nci maddesi uyarınca, Türkiye'de yerleşik bir gerçek kişi adına hızlı kargo yoluyla ve doktor reçetesine istinaden Japonya'dan (AB dışı) ticari miktar ve mahiyet arz etmeyen, kıymeti 1.000 Avro (brüt 4 kg) olan ve ÖTV Kanunu (IV) sayılı listede yer almayan takviye edici gıda gönderilmiştir.

Aynı kişi ayrıca Almanya'dan (AB içi) doktor reçetesi olmaksızın 25 Avro değerinde kişisel cep telefonu kılıfı sipariş etmiştir. Bu iki gönderi hakkında uygulanacak güncel kural aşağıdakilerden hangisidir?

A) Takviye edici gıdaya %60 oranında tek ve maktu vergi (600 Avro) uygulanır; 25 Avro tutarındaki telefon kılıfı için ise 30 Avro genel kargo limiti kaldırıldığından md. 62/1 kapsamında tek ve maktu vergi uygulanamaz.
B) Takviye edici gıdaya %30 oranında tek ve maktu vergi (300 Avro), telefon kılıfına ise %30 oranında tek ve maktu vergi uygulanır.
C) Takviye edici gıdaya %60 + ilave %20 olmak üzere %80 tek ve maktu vergi uygulanır; telefon kılıfı 30 Avro altında olduğundan vergiden muaftır.
D) Her iki eşya da 1.500 Avro altında kaldığından AB için %30, AB dışı için %60 tek ve maktu vergi ile teslim edilir.
E) Takviye edici gıda 62 nci madde kapsamında değildir; yalnızca reçeteli ilaçlar bu maddeden yararlanabilir.

**Soru 36.** 03/01/2026 tarihli ve 33126 sayılı Resmî Gazete'de yayımlanan Posta ve Hızlı Kargo Taşımacılığı (Seri No: 5) Tebliği ile güncellenen 2009/15481 sayılı Karar'ın 126 ncı maddesi kapsamındaki Elektronik Ticaret Gümrük Beyannamesi (ETGB) ile ihracat işlemlerine ilişkin aşağıdaki ifadelerden hangisi doğrudur?

A) Operatörler tarafından ETGB kapsamında yapılabilecek ihracat gönderilerinin güncel üst sınırı brüt 300 kg ve 15.000 Avro'dur.
B) Operatörler tarafından ETGB kapsamında yapılabilecek ihracat gönderilerinin güncel üst sınırı brüt 600 kg ve 30.000 Avro'dur; taşıma aracı hareket gümrük idaresini terk ettikten sonraki 24 saat içinde beyanda düzeltme yapılabilir.
C) ETGB ile yapılan ihracatta eşya kodu alanına dörtlü tarife pozisyonunun girilmesi yeterlidir.
D) Karayolu ile hızlı kargo taşımacılığı kapsamında yurt dışına gönderilen eşyada operatör yalnızca ulusal transit rejiminde asıl sorumlu olabilir, ortak transitte olamaz.
E) Hava yolu ile hızlı kargo taşımacılığına konu eşyanın gümrük işlemleri herhangi bir iç gümrük müdürlüğünden gerçekleştirilebilir.

**Soru 37.** 2009/15481 sayılı Karar'ın 97 nci maddesi ile 19/11/2026 tarihinde duyurulan Ticaret Bakanlığı 2026/12 sayılı Genelgesi (Deniz ve Hava Ulaştırmacılığı Gümrük Muafiyeti) hakkında aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) 2026/12 sayılı Genelge ile 2014/17 sayılı Genelge ve onu değiştiren genelgeler yürürlükten kaldırılmış; BİLGE sisteminde 97DNZ, BK97A, BK97B, BK972 ve 97AKS olmak üzere beş yeni muafiyet kodu tanımlanmıştır.
B) Muafiyetle ithal edilen donatım ve işletme malzemesinin muafiyet hakkı bulunmayan kişilere satışı veya kiralanması hâlinde gümrük idaresinden izin alınmasına gerek olmayıp yalnızca KDV tahsil edilir.
C) Denizcilik firmaları yetki başvurularını Tersaneler ve Kıyı Yapıları Genel Müdürlüğüne, havacılık firmaları ise Sivil Havacılık Genel Müdürlüğüne yapar.
D) Muafiyet kapsamında yolcu taşımacılığında kullanılacak hava taşıtlarında en az 20 koltuk kapasitesi şartı aranır; yük taşımacılığında koltuk kapasitesi sınırı uygulanmaz.
E) 97DNZ koduyla ithal edilen deniz ulaşım araçlarının donatım ve işletme malzemesi için ayrıca DENTV kodu birlikte kullanılamaz.

**Soru 38.** 2009/15481 sayılı Karar'ın 58 inci maddesi ile Ek-9 Yolcu Beraberi Kişisel Eşya Listesi hükümlerine göre, yurt dışından Türkiye'ye gelen 25 yaşındaki bir yolcunun muafiyet haklarına ilişkin aşağıdaki ifadelerden hangileri doğrudur?

I. Ek-9 (A) bölümü kapsamındaki tüketim maddeleri yalnızca yolcu beraberinde getirilebilir; Ek-9 (B) bölümündeki diğer eşya ise yolcunun gelişinden 1 ay önce veya 3 ay sonra da getirilebilir.
II. Yolcunun beraberinde getirdiği 50 adet puro, alkol derecesi %22'yi geçen 1 litre alkollü içki, toplam 500 ml parfüm-kolonya ve 5 adet cilt bakım ürünü Ek-9 limitleri dahilinde muafiyetten yararlanır.
III. Yolcunun beraberinde getirdiği 2 kg çay ile 100 adet puro, 430 Avro hediyelik eşya limitinin altında kalmak şartıyla Ek-9 kapsamında vergisiz yurda sokulabilir.

A) Yalnız I
B) Yalnız II
C) I ve II
D) I ve III
E) I, II ve III

**Soru 39.** 4874 sayılı Sınır Ticaretinin Düzenlenmesine İlişkin Cumhurbaşkanı Kararı hükümlerine göre aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Sınır Ticareti Belgesi 3 yıl süreyle geçerlidir ve İl Değerlendirme Komisyonunun uygun görmesiyle Valilikçe vize edilerek birer yıllık sürelerle uzatılabilir.
B) İthalat Uygunluk Belgesinin geçerlilik süresi düzenlendiği tarihten itibaren 90 gündür ve bu süre uzatılamaz.
C) Esnaf, tacir veya mağaza kiralayan tarafından 30 gün içinde en fazla 75.000 ABD Doları karşılığı Türk Lirası değerinde eşya ithal edilebilir.
D) Sınır ticareti kapsamında yapılan ithalatta tek ve maktu vergi uygulanır; bu vergi katma değer vergisi ile özel tüketim vergisi oranları toplamı olarak hesaplanır.
E) Sınır komşusu ülkeden sevk edilmek kaydıyla üçüncü ülke menşeli sanayi ürünlerinin ve petrol ürünlerinin sınır ticareti kapsamında ithalatına izin verilir.

**Soru 40.** 4458 sayılı Gümrük Kanunu'nun 176 ncı maddesi, Gümrük Yönetmeliği'nin 482 nci maddesi ve dış sefer hükümleri çerçevesinde deniz ve hava taşıtlarında dış sefer hâli ile vergisiz yakıt/kumanya uygulamasına ilişkin aşağıdaki ifadelerden hangileri doğrudur?

I. Dış sefere çıkarken veya dış sefer hâlindeyken gemideki yükün ağırlık itibarıyla yarısından (%50'sinden) fazlasının ihraç veya transit eşyası olması şartıyla, Türk bayraklı gemilerin rotalarındaki bir Türk limanına götüreceği serbest dolaşımdaki eşyayı da taşımaları dış sefer hâlini bozmaz.
II. Yurt dışından İstanbul Havalimanı'na gelerek yükünün tamamını boşaltan bir uçağın, ihraç yükü almak üzere boş olarak (hiç iç hat yükü almadan) Adnan Menderes Havalimanı'na yaptığı sefer dış seferin devamı sayılır ve vergisiz yakıt kullanılabilir.
III. İstanbul–Ankara iç seferini tamamladıktan sonra ihraç yükü almak üzere Antalya'ya boş olarak uçan hava taşıtı dış seferin devamı sayılır ve bu uçuşta GK md. 176 kapsamında vergisiz yakıt kullanabilir.

A) Yalnız I
B) Yalnız II
C) I ve II
D) II ve III
E) I, II ve III

**Soru 41.** 2009/15481 sayılı Karar'ın 46 ila 54 üncü maddelerinde düzenlenen yerleşim yeri nakli, evlilik ve miras yoluyla intikal eden eşya muafiyetlerine ilişkin aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Yurt dışındaki milli veya milletlerarası kadrolara atanıp görevinden dönen kamu görevlileri ile Türk vatandaşlığına geçmek suretiyle yerleşim yerini Türkiye'ye nakleden kişiler için özel nakil vasıtası muafiyetinde yurt dışında en az 24 ay ikamet şartı aranmaz.
B) Yerleşim yeri naklinde özel nakil vasıtasının, Türkiye'ye son giriş tarihinden en az 6 ay önce yurt dışında adına kayıtlı olması ve kayıt yılı itibarıyla kayıt ve model yılı dâhil 3 yıldan eski olmaması gerekir.
C) Miras yoluyla intikal eden eşyada muafiyet, veraset ilamı tarihinden itibaren 24 ay içinde tek seferde veya birden fazla partide getirilen eşya için tanınır.
D) Evlilik nedeniyle muafiyetten yararlanacak eşyanın evlilik akdinden 2 ay önce veya 4 ay sonraki süreler içinde serbest dolaşıma sokulması gerekir; evlilik akdinden önce girişte teminat aranır.
E) Yerleşim yeri naklinde kullanılmış ev eşyası muafiyeti kapsamında, kişinin bir ticaret veya meslek icabı kullanacağı sabit makine ve tezgâhların tamamı da muaf olarak serbest dolaşıma sokulabilir.

### 7. Kaçakçılıkla Mücadele — 5607 s.K. (S42–S44)

**Soru 42.** 5607 sayılı Kaçakçılıkla Mücadele Kanunu'nun 3 üncü maddesi hükümleri dikkate alındığında aşağıdakilerden hangisi doğrudur?

A) Kanun'un 3 üncü maddesinin 1 ila 21 inci fıkralarında tanımlanan fiiller teşebbüs aşamasında kalmış olsa bile tamamlanmış gibi cezalandırılır; suç konusu eşyanın değerinin fahiş olması hâlinde ceza yarısından bir katına kadar artırılır.
B) Suç konusu eşyanın değerinin pek hafif olması hâlinde verilecek ceza yarısına kadar, hafif olması hâlinde ise üçte birine kadar indirilir.
C) Kaçakçılık suçunun konusunu elektronik eşya, ilaç veya canlı hayvan oluşturuyorsa md. 3/10 uyarınca ceza yarısından iki katına kadar artırılır ve 3 yıldan az olamaz.
D) Tarım ve Orman Bakanlığından yetki belgesi almadan tütün ticareti yapanlara hapis cezasının yanı sıra 20.000 güne kadar adli para cezası da verilir.
E) 5607 sayılı Kanun'un 14 üncü maddesi uyarınca kaçak eşyanın mülkiyetinin kamuya geçirilmesine gümrük idaresince karar verilir.

**Soru 43.** 5607 sayılı Kaçakçılıkla Mücadele Kanunu'nun 4 üncü maddesinde düzenlenen nitelikli hallere ilişkin aşağıdaki olay–yaptırım eşleştirmelerinden hangisi YANLIŞTIR?

A) Kaçakçılık suçunun bir örgütün faaliyeti çerçevesinde işlenmesi → Verilecek ceza iki kat artırılır.
B) Kaçak akaryakıt satışının sabit veya seyyar tank, düzenek veya ekipman kullanılarak gerçekleştirilmesi → Verilecek ceza iki kat artırılır.
C) Kaçakçılık suçunun üç veya daha fazla kişi tarafından birlikte işlenmesi → Verilecek ceza yarı oranında artırılır.
D) Kaçakçılık fiillerini önlemek, izlemek ve araştırmakla görevli kişinin suçun işlenmesine kasten göz yumması → Yalnızca görevi ihmal suçundan ceza verilir, kaçakçılık suçundan sorumlu tutulmaz.
E) Kaçakçılık suçunun konusunu oluşturan eşyanın devletin siyasi, iktisadi veya askeri güvenliğini bozacak ya da çevre veya toplum sağlığını tehdit edecek nitelikte olması → Verilecek hapis cezası on yıldan az olamaz.

**Soru 44.** 5607 sayılı Kaçakçılıkla Mücadele Kanunu'nun etkin pişmanlık (md. 5) ve kaçak akaryakıtın teslim ve tasfiyesine ilişkin (18/01/2024 yönetmelik değişikliği dâhil) güncel hükümleri hakkında aşağıdaki ifadelerden hangileri doğrudur?

I. Md. 3'teki suçlardan birine (7 nci fıkra hariç) ilişkin olarak suç konusu eşyanın gümrüklenmiş değerinin iki katı kadar parayı soruşturma evresi sona erinceye kadar Devlet Hazinesine ödeyen kişinin cezası yarı oranında indirilir.
II. İl özel idaresi bulunmayan illerde yakalanan kaçak akaryakıt, defterdarlığa değil Yatırım İzleme ve Koordinasyon Başkanlığına (YİKOB) teslim edilir ve muhafaza/nakliye masrafları ile tasfiyesi bu kurumca yürütülür.
III. Kaçak akaryakıt tasfiyesine ilişkin yönetmelik, Enerji Piyasası Düzenleme Kurumunun görüşü alınarak Ticaret Bakanlığı ve İçişleri Bakanlığı tarafından müştereken çıkarılır (Hazine ve Maliye Bakanlığı yetkili değildir).

A) Yalnız I
B) I ve II
C) I ve III
D) II ve III
E) I, II ve III

### 8. Kambiyo, İhracat, YGM ve Uluslararası Sözleşmeler (S45–S50)

**Soru 45.** Türk Parası Kıymetini Koruma Hakkında 32 sayılı Karar'ın (15/03/2025 tarihli değişiklik dâhil) güncel hükümlerine göre, Türk parasının yurt dışına çıkarılması ve işlenmemiş kıymetli madenlerin ithali hakkında aşağıdaki ifadelerden hangisi doğrudur?

A) 185.000 TL'yi aşan Türk parasının yurt dışına çıkarılması Bakanlıkça belirlenecek esaslar dâhilinde yapılır; standart ve standart dışı işlenmemiş kıymetli madenlerin genel ithali yalnızca TCMB ve kıymetli madenler aracı kuruluşlarınca yapılarak 3 iş günü içinde Borsa İstanbul A.Ş.'ye teslim edilir.
B) 25.000 TL'yi aşan Türk parasının yurt dışına çıkarılması Bakanlık esaslarına tabidir; standart dışı işlenmemiş kıymetli madenlerin Dahilde İşleme Rejimi kapsamında ithali de yalnız TCMB tarafından yapılabilir.
C) 185.000 TL'yi aşan Türk parasının yurt dışına çıkarılması tamamen yasaktır; kıymetli maden aracı kuruluşlarının DİR kapsamında ithal ettiği standart işlenmemiş altın da 3 iş günü içinde Borsa İstanbul'a teslim edilmek zorundadır.
D) 10.000 ABD Dolarını aşan efektifin yurt dışına çıkarılması Bakanlık esaslarına tabidir; işlenmemiş kıymetli madenlerin ithal ve ihracında İthalat ve İhracat Rejimi Kararları aynen uygulanır.
E) Kıymetli maden aracı kuruluşları ithal ettikleri standart işlenmemiş kıymetli madenleri 10 iş günü içinde Darphane Genel Müdürlüğüne teslim etmek zorundadır.

**Soru 46.** TCMB 1-M sayılı Genelgesi, Gümrük Yönetmeliği'nin 57 nci maddesi ve dış ticaret ödeme/komisyon uygulamaları birlikte değerlendirildiğinde aşağıdaki ifadelerden hangisi doğrudur?

A) TCMB 1-M Genelgesine göre bankalar, yetkili müesseseler ve PTT'nin döviz mevcutlarından TCMB'ye yapacakları zorunlu devir oranı %0,1'dir.
B) Yeni Zelanda Doları (NZD), TCMB tarafından alım-satım konusu yapılan konvertibl dövizler arasında yer alır.
C) İhracatçıların, alıcının ödeme yapmaması veya ödeme güçlüğüne girmesi riskinden korunmak amacıyla ihracatçı hesabına riski üstlenen bir bankaya bu hizmet karşılığı yaptığı ödemeye 'teyit komisyonu' denir.
D) Faturada yazılı yabancı paranın konvertibl olmaması hâlinde, gümrük beyannamesinin tescil tarihindeki serbest piyasa döviz alış kuru esas alınır.
E) Mal bedelinin konvertibl dövizle ödendiği serbest dövizli ticaret, takas ve kliring gibi karşılıklı ticaret (counter trade) türlerinden biridir.

**Soru 47.** 2012/3305 sayılı Kararı yürürlükten kaldıran 29/05/2025 tarihli ve 2025/9903 sayılı Yatırımlarda Devlet Yardımları Hakkında Cumhurbaşkanı Kararı'nın 13 ve 23 üncü maddeleri uyarınca gümrük vergisi muafiyeti ve kullanılmış makine/komple tesis ithalatına ilişkin aşağıdaki ifadelerden hangisi YANLIŞTIR?

A) Finansal kiralama yöntemiyle gerçekleştirilecek yatırımlar için finansal kiralama şirketi adına ayrı bir teşvik belgesi düzenlenmeksizin yatırımcının teşvik belgesi dikkate alınarak ithalat yapılır; yatırımcı ile finansal kiralama şirketi müteselsilen sorumludur.
B) Teşvik belgesi için müracaat edilmiş ancak henüz belgeye bağlanmamış yatırımlara ilişkin makine-teçhizatın teminatla ithalatında bir defada verilebilecek teminat süresi, eşyanın serbest dolaşıma giriş tarihinden itibaren 6 aydır.
C) Teminatla ithalatta 6 aylık sürede teşvik belgesi düzenlenememişse süre bitimini müteakip 3 ay içinde süre uzatımı için doğrudan Ticaret Bakanlığına başvurulur.
D) Bakanlıkça görevlendirilecek en az iki personelin tesisin bulunduğu ülkede yapacakları ekspertiz sonucu uygun görülmesi hâlinde kullanılmış komple tesisin teşvik belgesi kapsamında ithaline izin verilebilir.
E) Teşvik belgesi kapsamında serbest bölgelerden kullanılmış komple tesis ithaline izin verilir ve kullanılmış komple tesisler vergi indirimi ile faiz/kâr payı desteğinden tam olarak yararlanır.

**Soru 48.** Gümrük Yönetmeliği Ek-14 ihracat rejim kodları ile çıkış bildirimi ve çıkış özet beyanı hükümleri birlikte değerlendirildiğinde aşağıdaki ifadelerden hangisi doğrudur?

A) 1040 rejim kodu, muafiyete tabi olmadan serbest dolaşım ile eş zamanlı yurt içi kullanıma giren eşyanın kesin ihracatını; 1023 rejim kodu ise ihraç edildiği şekliyle geri gelmek üzere geçici ihraç edilen eşyanın kesin ihracatını ifade eder.
B) 1040 rejim kodu, muafiyete tabi olarak serbest dolaşıma giren eşyanın kesin ihracatını; 1023 rejim kodu ise hariçte işleme rejimi kapsamında geçici ihraç edilen eşyanın kesin ihracatını ifade eder.
C) Çıkış bildiriminin taşıtın Türkiye Gümrük Bölgesini terk etmesinden sonra verilmesi hâlinde idari yaptırım uygulanmaz; denizyolu taşımacılığında çıkış bildirimi daima eşyanın taşıta yüklenmesinden sonra verilir.
D) Çıkış özet beyanı, tescil edildiği tarihi izleyen 100 gün içinde eşyanın Türkiye Gümrük Bölgesini terk etmemesi hâlinde verilmemiş sayılır.
E) İhracat işlemleri tamamlandıktan sonra yükümlüye ihracat beyannamesinin 1 numaralı nüshası iade edilir.

**Soru 49.** Yetkilendirilmiş Gümrük Müşavirliği Tebliği ile 30/12/2025 tarihli Resmî Gazete'de yayımlanan güncel Asgari Ücret Tarifesi Tebliği (md. 5) hükümleri birlikte değerlendirildiğinde aşağıdaki ifadelerden hangisi doğrudur?

A) Onaylanmış Kişi Statü Belgesi (OKSB) sahibi firmaların ihracat işlemlerinde Asgari Ücret Tarifesindeki ücretlerde %25 oranında indirim uygulanabilir.
B) Sektörel dış ticaret şirketlerinin, dış ticaret sermaye şirketlerinin ve Yetkilendirilmiş Yükümlü Sertifikası sahibi firmaların ihracat işlemleri için Asgari Ücret Tarifesinde %20 oranında indirim uygulanabilir (OKSB kapsam dışıdır); ayrıca YGM yetki belgesi başvuruları Bakanlık kayıtlarına alınmasından itibaren en geç 60 gün içinde sonuçlandırılır.
C) YGM tarafından düzenlenen OK1 tespit raporunun sözleşme tarihinden itibaren 60 gün içinde sunulması gerekir; bu süre geçtikten sonra düzenlenen raporlar Bölge Müdürlüğü onayıyla geçerli sayılır.
D) Asgari Ücret Tarifesinde yer alan İTH-13 tavan ücreti 2026 yılı itibarıyla 44.085 TL, ANT-1 tavan ücreti ise 15.000 TL'dir.
E) YGM tarafından yapılan tespit işlemi sonucunda raporun nihai görüşünün olumlu olmasını engelleyecek eksiklikler bulunuyorsa her hâlükârda 'olumsuz tespit raporu' düzenlenir, 'şartlı tespit raporu' düzenlenemez.

**Soru 50.** Türkiye'nin de taraf olduğu Milletlerarası Mal Satımına İlişkin Sözleşmeler Hakkında Birleşmiş Milletler Antlaşması'nın (CISG) yaygın kısa adı ile 7223 sayılı Ürün Güvenliği ve Teknik Düzenlemeler Kanunu'na ilişkin temel ilkeler dikkate alındığında aşağıdaki ifadelerden hangisi doğrudur?

A) CISG 'Kyoto Protokolü' olarak bilinir; 7223 sayılı Kanun'a göre ürünlerin yalnız güvenli olması yeterli olup teknik düzenlemeye uygunluk ihtiyaridir.
B) CISG 'Viyana Satım Sözleşmesi' olarak bilinir; 7223 sayılı Kanun'a göre ürünlerin hem güvenli hem de teknik düzenlemesine uygun olması zorunludur, ithalatçının yükümlülüğü gümrük beyannamesinin tesciliyle son bulmaz ve dış ticarette uygunluk denetimi esasları Cumhurbaşkanınca belirlenir.
C) CISG 'Montreal Protokolü' olarak bilinir; 7223 sayılı Kanun kapsamında dış ticarete konu ürünlerin uygunluk denetimi usul ve esasları Ticaret Bakanınca belirlenir.
D) CISG 'Viyana Satım Sözleşmesi' olarak bilinir; ancak 7223 sayılı Kanun uyarınca ithalatçının ürün güvenliği sorumluluğu gümrük beyannamesinin tescil tarihinde sona erer.
E) CISG 'İstanbul Sözleşmesi' olarak bilinir; 7223 sayılı Kanun'da 'uygunluk değerlendirmesi' yalnızca gümrük laboratuvar tahlilini ifade eder.

---

### 9. Vergi Hesaplama ve Gümrük Kıymeti Hesap Bloğu (S51–S62)

**Soru 51.** Bir ithalatçı, 4760 sayılı Özel Tüketim Vergisi Kanununa ekli (I) sayılı listenin (B) cetvelinde yer alan ve ÖTV'si teminata bağlanmak suretiyle ithal edilen **3.000 litre** solvent cinsi eşyayı serbest dolaşıma sokmaktadır. Eşyanın gümrük kıymeti (CIF) **40.000 TL**, gümrük vergisi oranı **%10**, ÖTV maktu tutarı **12 TL/litre** ve KDV oranı **%20**'dir (başka vergi veya gider yoktur).

**3065 sayılı KDV Kanununun 21/ç maddesinin yürürlükteki güncel hükmüne göre, bu ithalatta hesaplanacak KDV tutarı ve gümrük idaresince tahsil edilecek toplam vergi tutarı aşağıdakilerden hangisinde doğru verilmiştir?**

A) 8.800 TL / 12.800 TL  
B) 16.000 TL / 56.000 TL  
C) 16.000 TL / 20.000 TL  
D) 15.200 TL / 19.200 TL  
E) 8.000 TL / 12.000 TL  

---

> **52 ve 53 üncü soruları aşağıdaki bilgilere göre cevaplayınız.**
>
> Bir ithalatçı, birim FOB bedeli **100 ABD Doları** olan **200 adet** makine aksamını serbest dolaşıma sokmak üzere ithal etmektedir (beyannamenin tescil tarihindeki TCMB döviz satış kuru: **1 ABD Doları = 10 TL**). İthalata ilişkin diğer veriler şöyledir:
> - Yurt dışı navlun bedeli: **1.500 ABD Doları**
> - Eşyaya ilişkin sigorta poliçesi ibraz edilememiş olup, yükümlü vergi kaybı bulunmaması kaydıyla GY md. 51/9 uyarınca emsal sigorta (%3) uygulanmasını yazılı olarak talep etmiştir.
> - Satıcının yurt dışındaki temsilcisine alıcı tarafından ödenen satış komisyonu: **400 ABD Doları**
> - İthalatçının yurt dışındaki kendi temsilcisine ödediği satın alma komisyonu: **500 ABD Doları**
> - Eşya için oluşan ve KDV'den istisna fatura düzenlenen toplam ardiye ücreti **8.000 TL** olup bunun **2.500 TL**'si beyannamenin tescil tarihinden sonraki döneme aittir.
> - Beyannamenin tescilinden önce Türkiye'de yaptırılan ve KDV'si yurt içinde ödenerek faturalandırılan ekspertiz gideri: **3.000 TL**
> - Beyannamenin tescilinden sonra ödenen fazla çalışma ücreti: **2.000 TL**
> - Eşyanın gümrük vergisi oranı **%8**, ek mali yükümlülüğü (EMY) **1,5 ABD Doları/adet** ve KDV oranı **%20**'dir.

**Soru 52.** Yukarıdaki bilgilere göre, 4458 sayılı Gümrük Kanunu ve Gümrük Yönetmeliği (md. 51/9) uyarınca eşyanın **gümrük kıymeti** kaç TL'dir?

A) 219.000  
B) 225.000  
C) 230.000  
D) 221.000  
E) 230.500  

---

**Soru 53.** Yukarıdaki bilgilere göre, 3065 sayılı KDV Kanununun 21 inci maddesi uyarınca bu ithalatta **KDV matrahı** kaç TL'dir?

A) 246.000  
B) 251.500  
C) 259.000  
D) 256.500  
E) 259.500  

---

**Soru 54.** Bir ithalatçı, serbest dolaşıma soktuğu eşyaya ilişkin olarak aşağıdaki ödemeleri yapmıştır (başka yurt içi gider bulunmamaktadır):
- Eşyanın CIF fatura bedeli: **300.000 TL**
- Eşyanın üretiminde kullanılmak üzere alıcı tarafından yurt dışındaki üreticiye bedelsiz sağlanan kalıbın maliyeti ve satıcıya nakliye gideri: **30.000 TL**
- İthal eşyasına ilişkin olup satış koşulu teşkil eden marka/patent lisans (royalti) ücreti: **20.000 TL**
- Eşyanın Türkiye'de çoğaltılması hakkı karşılığında ödenen lisans ücreti: **15.000 TL**
- İthalatçının Türkiye'de kendi hesabına yaptığı reklam ve pazarlama harcamaları: **25.000 TL**

Eşyaya uygulanan gümrük vergisi oranı **%10**, ilave gümrük vergisi (İGV) oranı **%10** ve KDV oranı **%20** olduğuna göre, bu eşyanın **gümrüklenmiş değeri** kaç TL'dir?

A) 432.000  
B) 475.200  
C) 525.600  
D) 540.000  
E) 504.000  

---

**Soru 55.** Bir ithalatçı, serbest dolaşıma giriş beyannamesiyle ithal ettiği eşyanın gümrük kıymetine dahil edilmesi gereken **400.000 TL** tutarındaki yurt dışı satış komisyonunu sehven beyan etmediğini fark etmiş; herhangi bir gümrük idaresince veya denetim birimince tespit yapılmadan **önce** durumu kendiliğinden gümrük idaresine bildirmiştir.

Eşyanın gümrük vergisi oranı **%5**, ilave gümrük vergisi oranı **%15** ve KDV oranı **%20** olduğuna göre, 4458 sayılı Gümrük Kanununun 234/1-b ve 234/3 üncü maddeleri uyarınca tahakkuk ettirilecek **ek vergi toplamı** ve uygulanacak **idari para cezası** aşağıdakilerden hangisinde doğru verilmiştir?

A) 176.000 TL / 52.800 TL  
B) 176.000 TL / 79.200 TL  
C) 176.000 TL / 528.000 TL  
D) 160.000 TL / 48.000 TL  
E) 176.000 TL / 17.600 TL  

---

**Soru 56.** **04.12.2026 tarihli ve 33450 sayılı Resmî Gazete** ile değişik Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği uyarınca, Ticaret Araştırmaları ve Risk Değerlendirme Genel Müdürlüğünce **ileri veri analitiği yöntemleri** kullanılarak sonradan kontrol kapsamına seçilen bir firmaya denetim başlangıç bildirimi yapılmıştır. Firma, denetim bildirimini aldıktan sonra —ancak inceleme sonuçlarına ilişkin nihai bilgilendirme yazısı henüz tebliğ edilmeden önce— bir önceki yıla ait serbest dolaşıma giriş beyannamesinde **250.000 TL** tutarındaki bir kıymet unsurunu noksan beyan ettiğini gümrük idaresine bildirmiştir.

Eşyaya uygulanan gümrük vergisi oranı **%10** ve KDV oranı **%20** (başka vergi yok) olduğuna göre, yürürlükteki güncel mevzuat uyarınca bu firmaya uygulanacak GK md. 234 **idari para cezası** kaç TL'dir?

A) 24.000  
B) 36.000  
C) 40.000  
D) 240.000  
E) 225.000  

---

**Soru 57.** Akaryakıt ve ÖTV (I) sayılı liste eşyası depolamayan bir antrepo işleticisi, işlettiği **5 adet genel antrepo** için Gümrük Yönetmeliğinin 527 nci maddesi uyarınca **yaygın götürü teminat** vermek istemektedir. Antrepoların (saha alanları hariç) alan/hacim bilgileri şöyledir:
1. Antrepo: **42.500 m²** kapalı + açık antrepo alanı
2. Antrepo: **8.200 m²** kapalı + açık antrepo alanı
3. Antrepo: **4.700 m²** kapalı + açık antrepo alanı
4. Antrepo: **13.000 m³** hacimli tank antrepo
5. Antrepo: **950 m²** kapalı antrepo alanı (ayrıca **500 m²** saha alanı bulunmaktadır)

**Gümrük Yönetmeliğinin 527/2, 527/2-ç ve 527/5 inci maddelerinin yürürlükteki güncel tutarlarına göre, bu işleticinin vereceği yaygın götürü teminat tutarı kaç TL'dir?**

A) 30.000.000  
B) 52.500.000  
C) 56.250.000  
D) 70.000.000  
E) 53.250.000  

---

**Soru 58.** **07.01.2026 tarihli ve 33130 sayılı Resmî Gazete** ile değişik (yürürlük 06.02.2026) 2009/15481 sayılı Kararın 62 nci maddesi kapsamında, Türkiye'de yerleşik bir gerçek kişiye sağlık kuruluşu raporu ve doktor reçetesine istinaden ticari miktar ve mahiyet arz etmeyen iki ayrı hızlı kargo gönderisi gelmiştir:
- **1. Gönderi:** Almanya'dan (AB) doğrudan gelen, kıymeti **600 Avro** olan reçeteli ilaç (4760 s. ÖTVK ekli IV sayılı listede yer almamaktadır).
- **2. Gönderi:** Çin'den (AB dışı) gelen, kıymeti **500 Avro** olan ve 4760 s. ÖTVK ekli **(IV) sayılı listede yer aldığı** kabul edilen raporlu ürün.

**Her iki gönderi için tahsil edilecek toplam tek ve maktu vergi tutarı kaç Avro'dur?**

A) 430  
B) 480  
C) 580  
D) 700  
E) 330  

---

**Soru 59.** Bir ithalatçı, 2203.00 tarife pozisyonunda yer alan, alkol derecesi **%5 (5°)** olan **50 cl'lik 2.000 kutu** malttan üretilen birayı serbest dolaşıma sokmaktadır. Eşyanın ÖTV matrahı (ÖTV hariç KDV matrahını oluşturan unsurlar toplamı) **120.000 TL**'dir.

**13.12.2026 tarihli ve 12129 sayılı Cumhurbaşkanı Kararı uyarınca 2203.00 pozisyonundaki birada nispi ÖTV oranı %63 ve bir litredeki her bir alkol derecesi için asgari maktu vergi tutarı 17,8270 TL olduğuna göre, bu ithalatta ödenmesi gereken ÖTV tutarı kaç TL'dir?**

A) 75.600  
B) 17.827  
C) 44.567,50  
D) 164.735  
E) 89.135  

---

**Soru 60.** Bir serbest dolaşıma giriş beyannamesinde yer alan üç kalem eşyaya ilişkin bilgiler aşağıdaki gibidir:
- **1. Kalem:** 400 adet, gümrük kıymeti **6.000 Avro**; GV **%15**, asgari **1,50 Avro/adet**, azami **1,80 Avro/adet**.
- **2. Kalem:** 500 adet, gümrük kıymeti **2.000 Avro**; GV **%10**, asgari **0,60 Avro/adet**, azami **1,00 Avro/adet**.
- **3. Kalem:** 200 adet, gümrük kıymeti **3.000 Avro**; GV **%10**, asgari **1,00 Avro/adet**, azami **2,00 Avro/adet**.

**Bu üç kalem eşya için hesaplanacak toplam gümrük vergisi kaç Avro'dur?**

A) 1.320  
B) 1.400  
C) 1.100  
D) 1.620  
E) 1.500  

---

**Soru 61.** **Dahilde İşleme Rejimi (DİR)** kapsamında Türkiye Gümrük Bölgesine getirilen **500 adet** elektronik modül için gümrük beyannamesinde birim kıymet **40 TL** olarak beyan edilmiştir. Yapılan muayene ve denetleme sonucunda eşyanın gerçek birim kıymetinin **100 TL** olduğu tespit edilmiştir. Eşyaya uygulanan gümrük vergisi oranı **%10**, maktu ek mali yükümlülük (EMY) **4 TL/adet** ve KDV oranı **%20**'dir.

**4458 sayılı Gümrük Kanununun 234 üncü maddesi uyarınca bu yükümlü hakkında uygulanacak idari para cezası kaç TL'dir?**

A) 28.800  
B) 4.800  
C) 9.600  
D) 2.880  
E) 4.500  

---

**Soru 62.** **01.01.2027 tarihinde yürürlüğe giren** Gümrük Genel Tebliği (Gümrük İşlemleri) Seri No: 219 (R.G. 10.12.2026 / 33456) hükümlerine göre, 2027 yılında gümrük idaresince tespit edilen aşağıdaki üç ayrı fiil için uygulanacak **usulsüzlük cezalarının toplamı** kaç TL'dir?
1. 5018 sayılı Kanun uyarınca genel yönetim kapsamındaki bir kamu idaresinin serbest dolaşıma giriş beyannamesinde noksan kıymet beyanında bulunması (GK md. 234/4)
2. Bir ithalatçının, vergi kaybı doğurmamasına karşın GK md. 24 uyarınca satıcıyla arasındaki ilişkiyi beyan etmemesi (GK md. 241/3-b)
3. Bir antrepo işleticisinin, antrepodaki eşyayı gümrük idaresinin izni olmaksızın elleçlemeye tabi tutması (GK md. 241/4-f)

A) 10.458  
B) 8.337  
C) 11.454  
D) 13.363  
E) 15.272  

---

### 10. İç Vergiler (KDV, ÖTV, KKDF) ve Kıymet Kuramsal (S63–S69)

**Soru 63.** Mal ve Hizmetlere Uygulanacak Katma Değer Vergisi Oranlarının Tespitine İlişkin **2007/13033 sayılı Bakanlar Kurulu Kararı** hükümleri hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Ekli listelerde yer alanlar hariç olmak üzere vergiye tabi işlemler için genel KDV oranı %20'dir.  
B) Ekli (I) sayılı listede yer alan teslim ve hizmetler için KDV oranı %1'dir.  
C) Ekli (II) sayılı listede yer alan teslim ve hizmetler için KDV oranı %10'dur.  
D) (I) sayılı listenin "B) Diğer Mal ve Hizmetler" bölümünün 9 uncu sırasında yer alan "kullanılmış" deyimi, 4760 sayılı ÖTV Kanununa göre ÖTV'ye tabi olmayan taşıtları ifade eder.  
E) (I) sayılı listenin "A) Gıda Maddeleri" bölümünde yer alan ürünlerden Özel Tüketim Vergisine tabi olanların tesliminde de her hâlükârda %1 KDV oranı uygulanır.  

---

**Soru 64.** **4760 sayılı Özel Tüketim Vergisi Kanununun** verginin konusuna (md. 1) ve diplomatik istisnaya (md. 6) ilişkin hükümleri hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Kanuna ekli (IV) sayılı listede yer alan malların, karşılıklı olmak kaydıyla yabancı devletlerin Türkiye'deki diplomatik temsilciliklerince kendi ihtiyaçları için ithali diplomatik istisna kapsamındadır.  
B) (I) sayılı listedeki malların ithalatçıları veya rafineriler dâhil imal edenler tarafından teslimi bir defaya mahsus olmak üzere ÖTV'ye tabidir.  
C) (II) sayılı listedeki mallardan kayıt ve tescile tabi olanların ilk iktisabı ÖTV'nin konusuna girer.  
D) (II) sayılı listedeki mallardan kayıt ve tescile tabi olmayanlar ile (III) ve (IV) sayılı listelerdeki malların ithalatı veya imal ya da inşa edenler tarafından teslimi ÖTV'ye tabidir.  
E) Kanuna ekli listelerdeki malların tarife numaralarında veya tanımlarında bu Kanuna ekli listeler dışında yapılacak değişiklikler ÖTV Kanununun uygulanmasında hüküm ifade etmez.  

---

**Soru 65.** 5520 sayılı Kurumlar Vergisi Kanununun 13 üncü maddesinde OECD düzenlemeleri dikkate alınarak düzenlenen **"Transfer Fiyatlandırması Yoluyla Örtülü Kazanç Dağıtımı"** hükümlerine göre, aşağıdakilerden hangisi transfer fiyatlandırması yöntemlerinden biri **değildir**?

A) Karşılaştırılabilir fiyat yöntemi  
B) Maliyet artı yöntemi  
C) İndirgeme yöntemi  
D) Yeniden satış fiyatı yöntemi  
E) Kâr bölüşüm yöntemi  

---

**Soru 66.** **Dünya Ticaret Örgütü Ticaretin Kolaylaştırılması Anlaşması (TFA)** kapsamında, **"gümrük kıymetinin tespitinde kullanılacak uygun yöntem ve kriterler"** konusunda ön karar verilmesine ilişkin hüküm aşağıdakilerden hangisidir?

A) Tarife sınıflandırması ve menşe konularında olduğu gibi, üyelerin bu konuda da ön karar vermeleri zorunludur.  
B) Anlaşmada gümrük kıymeti konusunda ön karar verilmesine dair herhangi bir düzenleme bulunmamaktadır.  
C) Gümrük kıymeti, Anlaşmada ön karar verilmemesi gereken başlıklar arasında sayılmıştır.  
D) Üyelerin bu konuda ön karar vermeleri zorunlu olmamakla birlikte, ön karar vermeleri için teşvik edilirler.  
E) Bu konuda ön karar verilmesi yalnızca ikili karşılıklılık anlaşması bulunması şartıyla mümkündür.  

---

**Soru 67.** 4458 sayılı Gümrük Kanununun 24/2 nci maddesi ve **Gümrük Yönetmeliği Ek-8 Yorum Notları** uyarınca, ilişkili kişiler arasındaki satışlarda gümrük kıymetinin belirlenmesi hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Alıcı ile satıcı arasında bir ilişkinin varlığı, satış bedelinin reddedilmesi için tek başına yeterli bir neden oluşturmaz.  
B) Alıcı ile satıcı arasında ilişki bulunan her durumda gümrük idaresince satışa ilişkin koşulların incelenmesi zorunludur.  
C) Gümrük idaresi, satış bedelini daha fazla araştırma yapmaksızın kabul edemiyorsa, ithalatçıya fiyatın ilişkiden etkilenmediğini göstermek üzere ayrıntılı ek bilgi sağlama fırsatı vermelidir.  
D) Fiyatın, söz konusu sanayide geçerli normal fiyat uygulaması ile veya satıcının ilişkisiz alıcılara uyguladığı fiyatlarla uyuşması, fiyatın ilişkiden etkilenmediğini gösterir.  
E) Beyan edilen fiyatın yalnızca eşyanın faturasında belirtilen fiyatla uyumlu olması, fiyatın ilişkiden etkilenmediğini tek başına göstermez.  

---

**Soru 68.** **Gümrük Yönetmeliğinin 53 üncü maddesi** uyarınca **istisnai kıymetle beyan** ve tamamlayıcı beyana ilişkin aşağıdaki ifadelerden hangisi **doğrudur**?

A) Gümrük beyannamesinin tescili anında beyan sahibi tarafından mevcudiyetinin bilinmesi mümkün olmayan kıymet veya KDV matrah unsurları için, en geç söz konusu unsurun muhasebe kayıtlarına intikal ettirildiği ayı takip eden ayın 26 ncı günü akşamına kadar beyanda bulunulur.  
B) İstisnai kıymetle beyana ilişkin tamamlayıcı beyanın süresi içinde verilmemesi nedeniyle zamanında ödenmeyen gümrük vergileri için herhangi bir gecikme faizi tahsil edilmez.  
C) Konsinye şekilde teslim edilen çabuk bozulabilir eşya için istisnai kıymetle beyanda bulunulması mümkün değildir.  
D) İstisnai kıymetle beyan yalnızca GK md. 25 kapsamındaki aynı veya benzer eşyanın satış bedeli yönteminin uygulandığı hâllerde talep edilebilir.  
E) Tamamlayıcı beyan süresi her durumda eşyanın serbest dolaşıma giriş beyannamesinin tescil tarihinden itibaren en geç 15 gündür.  

---

**Soru 69.** **Kaynak Kullanımını Destekleme Fonu (KKDF)** istisnaları ve 2026 yılı güncel Cumhurbaşkanı Kararları hakkında aşağıdakilerden hangisi **yanlıştır**?

A) 2004/7668 sayılı Karar uyarınca Borsa İstanbul A.Ş.'de işlem görmek üzere standart işlenmemiş kıymetli madenlerin ithalinde KKDF kesintisi yapılmaz.  
B) 27.11.2026 tarihli ve 12027 sayılı CB Kararı ile Asya Altyapı Yatırım Bankası (AIIB) ve Nisan 2026 tarihli 11205 sayılı CB Kararı ile Asya Kalkınma Bankası (ADB) kredilerinde KKDF oranı %0 olarak uygulanır.  
C) İstisnai kıymetle beyana konu eşyada, istisnai kıymete ilişkin ödeme tamamlayıcı beyanın gümrük idaresine verilmesi gereken süreden önce yapılırsa KKDF kesintisi yapılmaz.  
D) Kabul kredili, vadeli akreditif ve mal mukabili ödeme şekillerine göre yapılan vadeli ithalatta KKDF kesintisi oranı genel olarak %6'dır.  
E) Takas ödeme şekliyle yapılan ithalatta KKDF kesintisi doğmaması için takas işleminin, ilk ithalat ya da ihracat beyannamesinin tescil tarihinden itibaren 2 yıl içinde tamamlanması yeterlidir.  

---

### 11. Yükümlülük, Teminat, Faiz, Geri Verme ve Cezalar-İtiraz-Uzlaşma (S70–S76)

**Soru 70.** **01.01.2027 tarihinde yürürlüğe giren** Gümrük Genel Tebliği (Gümrük İşlemleri) Seri No: 219 (R.G. 10.12.2026 / 33456) ile güncellenen **Gümrük Yönetmeliği md. 500/1** sınırlarına göre, 2027 yılında yapılan aşağıdaki geri verme veya kaldırma başvurularını karara bağlamaya yetkili merciler sırasıyla hangileridir?

- **I.** 5.800.000 TL tutarındaki geri verme başvurusu
- **II.** 55.000.000 TL tutarındaki kaldırma başvurusu
- **III.** 62.000.000 TL tutarındaki geri verme başvurusu

A) Bölge Müdürlüğü – Bakanlık – Bakanlık  
B) Gümrük Müdürlüğü – Bakanlık – Bakanlık  
C) Gümrük Müdürlüğü – Bölge Müdürlüğü – Bakanlık  
D) Bölge Müdürlüğü – Bölge Müdürlüğü – Bakanlık  
E) Gümrük Müdürlüğü – Gümrük Müdürlüğü – Bölge Müdürlüğü  

---

**Soru 71.** **01.01.2027 tarihinde yürürlüğe giren** Gümrük Genel Tebliği (Gümrük İşlemleri) Seri No: 219 ile güncellenen **2009/15481 sayılı Karar md. 122** uyarınca, 2027 yılında uygulanacak **fazla çalışma ücretleri** (saat başı ihracat / diğer; Türk plakalı kamyon başı ihracat / diğer) aşağıdakilerden hangisinde doğru verilmiştir?

A) Saat başı ihracat 176 TL, diğer 415 TL; kamyon başı ihracat 415 TL, diğer 651 TL  
B) Saat başı ihracat 138 TL, diğer 325 TL; kamyon başı ihracat 325 TL, diğer 510 TL  
C) Saat başı ihracat 176 TL, diğer 325 TL; kamyon başı ihracat 415 TL, diğer 510 TL  
D) Saat başı ihracat 150 TL, diğer 415 TL; kamyon başı ihracat 350 TL, diğer 651 TL  
E) Saat başı ihracat 176 TL, diğer 651 TL; kamyon başı ihracat 415 TL, diğer 750 TL  

---

**Soru 72.** **27.11.2026 tarihli ve 33443 sayılı Resmî Gazete**'de yayımlanan 12028 sayılı Cumhurbaşkanı Kararı, Tahsilat Genel Tebliği (Seri: C Sıra No: 10) ve 6183 sayılı Kanun (md. 48 ve 51) hükümleri birlikte değerlendirildiğinde aşağıdakilerden hangileri **doğrudur**?

- **I.** 6183 sayılı Kanunun 51 inci maddesi uyarınca uygulanan aylık gecikme zammı oranı %3,2'dir.
- **II.** 6183 sayılı Kanunun 48 inci maddesi uyarınca uygulanan yıllık tecil faizi oranı %29'dur.
- **III.** 6183 sayılı Kanunun 51/3 üncü maddesi gereğince, gümrük idarelerince verilen idari para cezalarına gecikme zammı ve gecikme zammı oranında faiz uygulanmaz.
- **IV.** Gümrük idaresi, borçlunun yazılı talebi olmaksızın da gümrük vergilerini re'sen 36 aya kadar tecil edebilir.

A) I ve II  
B) II ve III  
C) I, III ve IV  
D) I, II ve III  
E) I, II, III ve IV  

---

**Soru 73.** 4458 sayılı Gümrük Kanununun geri verme kararlarında faiz ödenmesine ilişkin **216 ncı maddesi** hakkında aşağıdakilerden hangisi **doğrudur**?

A) Maddenin ikinci fıkrası Anayasa Mahkemesi tarafından iptal edilmiş olup, geri verme kararları için hiçbir durumda faiz ödenmez.  
B) Maddenin birinci fıkrası Anayasa Mahkemesinin 22.07.2025 tarihli (E. 2023/165, K. 2025/165) kararıyla iptal edilmiş olup; ikinci fıkra uyarınca geri verme kararının tebliğ tarihinden itibaren dört ay içerisinde idarece uygulanmaması hâlinde, ilgilinin talebi üzerine tebliğ tarihinden ödeme tarihine kadar geçen süre için kanuni faiz oranında faiz ödenir.  
C) Geri verme kararının tebliğ tarihinden itibaren üç ay içerisinde idarece uygulanmaması hâlinde, ilgilinin talebi aranmaksızın 6183 sayılı Kanuna göre gecikme zammı oranında faiz ödenir.  
D) Geri verme kararının tebliğ tarihinden itibaren dört ay içerisinde idarece uygulanmaması hâlinde, tecil faizi oranında faiz ödenir.  
E) Anayasa Mahkemesinin 22.07.2025 tarihli kararıyla 216 ncı maddenin tamamı iptal edilerek yürürlükten kaldırılmıştır.  

---

**Soru 74.** 4458 sayılı Gümrük Kanununun **197 ve 198 inci maddeleri** uyarınca gümrük vergilerinin tebliği, zamanaşımı ve ödenmesine ilişkin aşağıdakilerden hangisi **yanlıştır**?

A) Yapılan denetlemeler sonucunda hiç alınmadığı veya noksan alındığı belirlenen gümrük vergilerine ilişkin tebligat, gümrük yükümlülüğünün doğduğu tarihten itibaren üç yıl içinde yapılır.  
B) Gümrük yükümlülüğünün doğduğu olayla ilgili olarak dava açılması zamanaşımını durdurur.  
C) Hiç alınmadığı veya noksan alındığı belirlenen gümrük vergilerinin yükümlüye tebliğinden itibaren 15 gün içinde ödenmesi zorunludur; yazılı istem ve teminat şartıyla ödeme süresi 30 gün daha uzatılabilir ve uzatılan süre için tecil faizi alınır.  
D) Tebliğ edilen gümrük vergilerine karşı GK md. 242 çerçevesinde itiraz edilmesi ödeme süresini keser; ödeme süresi idarenin ya da yargı merciinin kararının tebliğ edildiği tarihten itibaren yeniden başlar.  
E) Yükümlü tarafından beyannamede gösterilen vergi tutarı ile gümrük idaresince hesaplanan vergi tutarının eşit olması hâlinde eşyanın teslimi tebliğ yerine geçmez, idarece ayrıca yazılı tahakkuk tebliği yapılması zorunludur.  

---

**Soru 75.** 4458 sayılı Gümrük Kanununun **214 üncü maddesi** ile **2009/15481 sayılı Kararın 117 ila 120 nci maddeleri** çerçevesinde, yükümlünün hile veya açık ihmalinin bulunmaması şartıyla tanınan **özel durumlarda geri verme veya kaldırma** hâlleri arasında aşağıdakilerden hangisi **yer almaz**?

A) Türkiye Gümrük Bölgesinde serbest dolaşıma girip ihraç edilen eşyanın, Kararda belirtilen nedenler dışında ticari piyasa koşulları gereği satılamamış olması  
B) Gönderen kişi tarafından eşyanın yanlış adrese gönderilmesi  
C) Sipariş verilirken yapılan hata nedeniyle eşyanın alıcısı tarafından amaçlanan kullanıma uygun bulunmaması  
D) Eşyanın, ithaline esas sözleşme hükümlerine göre teslimi gereken tarihten sonra alıcıya ulaşmış olması  
E) Taşıma aracının varış yerinde açılamaması ve dolayısıyla boşaltılmasının mümkün olmaması nedeniyle eşyanın iade edilmesi  

---

**Soru 76.** 4458 sayılı Gümrük Kanununun **242 ve 244 üncü maddeleri** uyarınca itiraz ve uzlaşma usulü hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Tebliğ edilen gümrük vergileri ve para cezalarına karşı tebliğ tarihinden itibaren 15 gün içinde bir üst makama itiraz edilebilir veya uzlaşma talebinde bulunulabilir.  
B) Uzlaşma talebinde bulunulması hâlinde itiraz veya dava açma süresi durur; uzlaşmanın vaki olmaması veya temin edilememesi hâlinde süre kaldığı yerden işlemeye başlar, sürenin bitimine beş günden az kalmışsa beş güne tamamlanır.  
C) Üzerinde uzlaşılan idari para cezalarının uzlaşma tutanağının tebliğinden itibaren 15 gün içinde ödenmesi hâlinde 5326 sayılı Kabahatler Kanununun 17 nci maddesi uyarınca %25 peşin ödeme indiriminden ayrıca yararlanılır.  
D) Uzlaşılan gümrük vergileri ve cezalar uzlaşma tutanağının tebliğinden itibaren bir ay içinde ödenir; uzlaşılan vergiler için yükümlülüğün başladığı tarihten tutanağın imzalandığı tarihe kadar 6183 sayılı Kanuna göre gecikme zammı oranında faiz uygulanır.  
E) Gümrük vergileri ve cezalarına ilişkin fiilin 5607 sayılı Kaçakçılıkla Mücadele Kanununda yer alan kaçakçılık suçları ile ilişkili olması hâlinde uzlaşma hükümleri uygulanmaz.  

---

### 12. Geçici İthalat, İthalat Rejimi, Serbest Bölge, Mahrece İade ve HİR/GKAİR (S77–S81)

**Soru 77.** **Gümrük Yönetmeliğinin 171 inci maddesinin birinci fıkrası** uyarınca, aşağıdakilerden hangisi geçici ithalat rejiminde **sözlü beyan** ile beyan edilen eşya kapsamında **değildir**?

A) Sürülerin mevsim göçü nedeniyle veya otlatma, çalıştırma ya da taşıma işlerinde kullanılmak üzere getirilen canlı hayvanlar  
B) Üzerlerinde ayniyetlerini tespite yarayacak silinmez ve çıkmaz işaretler taşıyan, gümrük bölgesi dışında yerleşik kişilere ait dolu getirilip dolu veya boş çıkarılacak ambalajlar  
C) Bir organ nakli için bekleyen hastalara yardım sağlamak amacıyla doktorlara gerekli olan mesleki teçhizat kapsamındaki cihaz ve aletler  
D) Türkiye'de yerleşik bir inşaat şirketinin ticari kiralama sözleşmesi kapsamında şantiyede kullanmak üzere yurt dışından getirdiği hafriyat iş makineleri  
E) Uluslararası deniz trafiğine kayıtlı bir gemide kullanılmak üzere getirilen gemi adamlarının ihtiyaç malzemesi ile paletler  

---

**Soru 78.** **3350 sayılı İthalat Rejimi Kararı** ve **3351 sayılı İthalatta İlave Gümrük Vergisi Uygulanmasına İlişkin Karar** hükümleri hakkında aşağıdakilerden hangisi **yanlıştır**?

A) 3350 sayılı Karar md. 7 uyarınca eski, kullanılmış, yenileştirilmiş, kusurlu (defolu) ve yatık (zamanla dayanıklılığını yitirmiş) eşyanın ithali izne tabidir.  
B) 3351 sayılı Kararın uygulanmasında eşyanın menşeinin doğru beyan edilmesinden ithalatçı sorumlu tutulamaz; hukuki sorumluluk yalnızca menşe belgesini düzenleyen ihracatçıya aittir.  
C) 3351 sayılı Karar kapsamındaki ilave gümrük vergisi hakkında gümrük vergisinin tabi olduğu usul ve hükümler uygulanır; İGV ayrı olarak tahsil olunur ve genel bütçeye irat kaydedilir.  
D) 3350 sayılı Karar md. 9/1 uyarınca II sayılı liste kapsamında yer alan eşyanın aynı zamanda V veya VI sayılı listede yer alması durumunda, bu listelerde belirtilen gümrük vergisi oranlarından daha düşük olanı uygulanır.  
E) 3350 sayılı Karar md. 10/1 uyarınca 4458 sayılı Kanunun 167 nci maddesi çerçevesinde gümrük vergilerinden muaf olarak gerçekleştirilecek ithalat, ek mali yükümlülüğe tabi değildir.  

---

**Soru 79.** **Gümrük Yönetmeliğinin 424 üncü maddesi** uyarınca serbest bölgelerde düzenlenen **Gümrük Statü Belgesi** hakkında aşağıdakilerden hangileri **doğrudur**?

- **I.** GK md. 155/4 uyarınca ilgilinin talebi üzerine gümrük idareleri tarafından serbest bölgeye konulmuş eşyanın gümrük statüsünü onaylayan ve bir örneği Ek-69'da yer alan belgedir.
- **II.** Türkiye Gümrük Bölgesinin başka bir yerinden serbest bölgelere ihracat beyannamesi kapsamında gönderilen eşyanın serbest dolaşımda bulunup bulunmadığının tespiti amacıyla bölgeye giriş aşamasında düzenlenebilir.
- **III.** Serbest bölge işlem formu ile transit olarak serbest bölgeye giriş yapan Avrupa Birliği veya üçüncü ülke menşeli eşya için bölgeye giriş aşamasında düzenlenebilir.

A) Yalnız I  
B) I ve II  
C) I ve III  
D) II ve III  
E) I, II ve III  

---

**Soru 80.** **2 Seri No.lu Gümrük Genel Tebliği (Mahrece İade)** hükümleri uyarınca, giriş beyannamesi tescil edilmiş ancak **henüz serbest dolaşıma girmemiş** eşyanın mahrecine iadesi ile **antrepo beyannamesi tescil edilerek antrepoya alınmış** eşyanın geri gönderilmesine ilişkin aşağıdakilerden hangisi **doğrudur**?

A) Giriş beyannamesi tescil edilmiş ancak henüz serbest dolaşıma girmemiş eşyanın mahrece iadesinde, eşyanın kullanılmamış olduğunun tevsiki için Ticaret ve Sanayi Odası veya Sanayi Odası ekspertiz raporu aranmaz.  
B) Antrepo beyannamesi tescil edilerek antrepoya alınmış eşyanın geri gönderilebilmesi için, eşyanın mutlaka kusurlu veya sözleşme hükümlerine aykırı çıkması şarttır.  
C) Antrepo beyannamesi tescil edilip antrepoya alınmış eşya, GK md. 70/2 uyarınca 60 günlük süre içerisinde geri gönderilir.  
D) Serbest dolaşıma girmemiş eşyanın mahrece iadesi talebi denizyolunda 20 gün, diğer yollarda 45 gün içerisinde yapılmalıdır.  
E) Giriş beyannamesi tescil edilmiş ancak serbest dolaşıma girmemiş eşyanın mahrece iadesinde GK md. 64/1 kapsamındaki beyanname iptali gerekçesine ilişkin kanıtlayıcı belge ibrazı aranmaz.  

---

**Soru 81.** 4458 sayılı Gümrük Kanununun **Gümrük Kontrolü Altında İşleme Rejimi (md. 123–124)** ve **Hariçte İşleme Rejimi (md. 136)** hükümleri hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Gümrük kontrolü altında işleme izni, yalnızca Türkiye Gümrük Bölgesinde yerleşik kişilere verilir.  
B) Gümrük kontrolü altında işleme rejiminde serbest dolaşıma girmemiş eşya, ithalat vergilerine veya ticaret politikası önlemlerine tabi tutulmaksızın niteliğini veya durumunu değiştiren işlemlere tabi tutulur ve elde edilen işlenmiş ürünler kendi gümrük vergileri üzerinden serbest dolaşıma girer.  
C) İhracı, ödenmiş ithalat vergilerinin geri verilmesine veya teminata bağlanmış ithalat vergilerinin kaldırılmasına yol açan serbest dolaşımdaki eşya hariçte işleme rejiminden yararlanabilir.  
D) İhracı, ihracat vergi iadesini gerektiren veya ihracı nedeniyle tarım politikası çerçevesinde vergi iadesi dışında bir mali avantaj sağlanan serbest dolaşımdaki eşyaya hariçte işleme rejimi uygulanmaz.  
E) İşlenmiş ürünler içinde ithal eşyasının teşhisinin mümkün olması, gümrük kontrolü altında işleme izni verilmesinin koşullarındandır.  

---

### 13. Tarife ve Sınıflandırma (S82–S100)

**Soru 82.** Türk Gümrük Tarife Cetvelinin **Genel Yorum Kurallarından Kural 1 ve Kural 6** ile Açıklama Notları hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Bölüm, Fasıl ve Tali Fasıl başlıkları sadece gösterici niteliktedir; eşyanın tarifedeki yerinin saptanmasında yasal bir dayanak oluşturmaz.  
B) Kural 6 uyarınca bir pozisyonun alt pozisyonlarında sınıflandırma yapılırken, tek tireli (-) bir alt pozisyon ile farklı bir daldaki iki tireli (--) bir alt pozisyon doğrudan birbirleriyle mukayese edilebilir.  
C) Kural 6'nın tatbikinde, metinde aksi belirtilmedikçe ilgili Bölüm ve Fasıl Notları da uygulanır.  
D) Bir Altpozisyon Notu ile Fasıl Notunun çelişmesi hâlinde alt pozisyonların yorumlanmasında Altpozisyon Notu esas alınır (örneğin Fasıl 71'de 7110.11 ve 7110.19 alt pozisyonlarında "platin" tanımı için 2 no.lu Altpozisyon Notunun uygulanması gibi).  
E) İki tireli (--) alt pozisyon kapsamı, ait olduğu tek tireli (-) alt pozisyon kapsamının dışına çıkamaz.  

---

**Soru 83.** Tarifenin Yorumu İle İlgili **Genel Yorum Kuralı 2(a)** ve Açıklama Notları hakkında aşağıdakilerden hangisi **yanlıştır**?

A) İmali bitirilmemiş veya aksamı tamamlanmamış eşya, gümrüğe sunulduğunda imali bitirilmiş eşyanın ayırt edici niteliğini içeriyorsa o eşyanın pozisyonunda sınıflandırılır.  
B) Doğrudan kullanıma hazır olmayan ancak bitirilmiş eşyanın yaklaşık şekline sahip plastik şişe taslakları gibi "son şeklini almamış eşya" Kural 2(a) kapsamına girer; buna karşılık çubuk, disk ve boru gibi yarı mamuller bu kapsamda mütalaa edilmez.  
C) Demonte olarak sunulan bir eşyanın montajı için gerekli parçalarının sayısı fazla ise, eşyanın montajının tamamlanmasından arta kalan fazla parçalar ayrı olarak sınıflandırılır.  
D) Kural 2(a) hükümleri, tarım, gıda ve kimya ürünlerinin yer aldığı I ila VI ncı Bölümlere ait pozisyonların kapsamı açısından da normal olarak uygulanır.  
E) Demonte eşyanın parçalarının yalnızca bağlantı elemanları (vida, somun, cıvata vb.), perçinleme veya kaynak yoluyla birleştirilebilecek nitelikte olması ve nihai şekli için daha ileri işçilik görmemesi gerekir.  

---

**Soru 84.** Tarifenin Yorumu İle İlgili **Genel Yorum Kuralı 3(b)** Açıklama Notlarına göre, aşağıdakilerden hangisi **"perakende olarak satılacak hale getirilmiş takım (set)"** kapsamında tek bir pozisyonda **sınıflandırılmaz**?

A) Bir karton kutu içinde spagetti yemeği hazırlanmasında kullanılmak üzere birlikte sunulan pişirilmemiş spagetti (19.02), küçük poşet rendelenmiş peynir (04.06) ve küçük teneke domates sosundan (21.03) oluşan takım  
B) Deri bir mahfaza (42.02) içinde elektrikli saç makası (85.10), tarak (96.15), makas (82.13), fırça (96.03) ve havludan (63.02) oluşan saç tuvalet takımı  
C) Bir adet cam kavanoz içindeki hazır kahve (21.01) ile birlikte karton kutu içinde perakende satışa sunulan seramik fincan ve tabağı (69.12)  
D) Plastik mahfaza (42.02) içinde cetvel, hesap diski, çizim pergeli (90.17), kurşun kalem (96.09) ve kalem açacağından (82.14) oluşan çizim takımı  
E) Patates cipsiyle (20.04) birlikte ambalajlanmış, çörek içinde sığır etinden oluşan sandviçten (16.02) meydana gelen takım  

---

**Soru 85.** Tarifenin Yorumu İle İlgili **Genel Yorum Kuralı 5(a) ve 5(b)** ile Açıklama Notlarına göre, aşağıdakilerden hangisi birlikte sunulduğu eşya ile **aynı pozisyonda sınıflandırılmaz**?

A) Kemana göre şekillendirilmiş, uzun süre kullanılmaya uygun ve kemanla birlikte sunulan keman mahfazası  
B) Dürbün ile birlikte sunulan ve normal olarak dürbünle birlikte satılan türdeki dürbün mahfazası  
C) Elektrikli tıraş makinesiyle birlikte sunulan, makineye göre biçimlendirilmiş tıraş makinesi mahfazası  
D) Mücevheratla birlikte sunulan ve normal olarak birlikte satılan kolye kutusu  
E) İçinde sıkıştırılmış veya sıvılaştırılmış gaz bulunan, tekrar kullanıma elverişli olduğu açıkça belli olan çelik gaz tüpü  

---

**Soru 86.** Türk Gümrük Tarife Cetvelinin **01. Fasıl (Canlı Hayvanlar)** Notu ve Genel Açıklamaları uyarınca aşağıdakilerden hangisi **01. Fasıl kapsamında** sınıflandırılır?

A) Canlı katırlar ve bardolar  
B) 03.01 pozisyonundaki canlı süs balıkları  
C) 30.02 pozisyonundaki canlı mikroorganizma kültürleri  
D) 95.08 pozisyonundaki gezici sirk ve hayvan sergisi hayvanları  
E) 03.06 pozisyonundaki canlı ıstakozlar  

---

**Soru 87.** Türk Gümrük Tarife Cetvelinin **16. Fasıl Notları ve Altpozisyon Notları** uyarınca; sebze, spagetti veya sosla birlikte hazırlanan et/balık içerikli bir gıda müstahzarının 16. Fasılda sınıflandırılabilmesi için et, sosis, sakatat, kan, böcek, balık veya su omurgasızları oranı ağırlık itibarıyla **en az hangi oranı aşmalı** ve 1602.10 altpozisyonunda "homojenize müstahzar" sayılabilmesi için perakende kap net ağırlığı **en fazla ne kadar** olmalıdır?

A) %10'dan fazla – 150 gramı geçmeyen  
B) %15'ten fazla – 200 gramı geçmeyen  
C) %20'den fazla – 500 gramı geçmeyen  
D) %20'den fazla – 250 gramı geçmeyen  
E) %25'ten fazla – 250 gramı geçmeyen  

---

**Soru 88.** Türk Gümrük Tarife Cetvelinin **22. Fasıl (Meşrubat, Alkollü İçkiler ve Sirke)** Notları ve Altpozisyon Notuna göre aşağıdakilerden hangisi **yanlıştır**?

A) 22.02 pozisyonu anlamında "alkolsüz içecekler", alkol derecesi hacim itibarıyla %0,5'i geçmeyen içecekleri ifade eder.  
B) Deniz suyu (25.01) ile damıtılmış veya iletkenliği olan saf sular (28.53), su niteliği taşıdıklarından 22. Fasıl kapsamında sınıflandırılır.  
C) 20, 21 ve 22 nci Fasılların tatbikinde, hacim itibarıyla alkol derecesi 20°C sıcaklıkta tespit edilir.  
D) 2204.10 altpozisyonunun tatbikinde "köpüklü şarap", 20°C sıcaklıkta kapalı kaplarda tutulduğunda basıncı 3 bar veya daha fazla olan şarapları ifade eder.  
E) Ağırlık itibarıyla %10'dan fazla asetik asit içeren asetik asit çözeltisi 22. Fasıla dahil değildir (29.15 pozisyonu).  

---

**Soru 89.** Türk Gümrük Tarife Cetvelinin **30. Fasıl (Eczacılık Ürünleri)** 1 ve 4 no.lu Notları uyarınca aşağıdakilerden hangisi **30. Fasıl (30.06 pozisyonu) kapsamında** sınıflandırılır?

A) Nikotin ihtiva eden, sigarayı bırakmaya yardımcı tablet, ciklet veya bant şeklindeki ürünler  
B) Dişçilikte kullanılan alçı esaslı müstahzarlar  
C) Tedavi edici veya koruyucu özelliği bulunan 33.03 ila 33.07 pozisyonlarındaki parfümeri ve tuvalet müstahzarları  
D) Damardan alınan besleyici müstahzarlar dışındaki diyabetik gıda takviyeleri  
E) Cerrahi dikişler için steril katgütler, ilk yardım kutuları ve raf ömrünün bitmesi nedeniyle tasarlandığı amaçla kullanılamaz hâle gelen eczacılık ürünleri  

---

**Soru 90.** Türk Gümrük Tarife Cetvelinin **42. Fasıl Notları** uyarınca aşağıdakilerden hangisi **42.02 pozisyonu** (sandıklar, bavullar, el çantaları ve benzeri mahfazalar) kapsamında **yer almaz**?

A) Tabii deriden seyahat bavulu  
B) Metalize deriden el çantası  
C) Uzun süre kullanılmak üzere yapılmamış, plastik madde yapraklarından saplı alışveriş çantası  
D) Ruganla kaplanmış deriden evrak çantası  
E) Güderi (kombine deri dâhil) malzemeden yapılmış cüzdan  

---

**Soru 91.** Türk Gümrük Tarife Cetvelinin **49. Fasıl (Basılı Kitaplar, Gazeteler, Resimler ve Baskı Sanayiinin Diğer Mamulleri)** Notları uyarınca aşağıdakilerden hangisi **49.01 pozisyonunda** sınıflandırılır?

A) Tek bir kapak içinde birden fazla gazete ve periyodik yayından meydana gelen takımlar (reklam malzemesi içersin içermesin)  
B) Esasen reklam işine tahsis edilmiş ticari kataloglar ve prospektüsler  
C) Baskılı rölyef hâlindeki haritalar ve dünya küreleri  
D) Basılı oyun kâğıtları  
E) Saydam mesnetli negatif ve pozitif fotoğraflar  

---

**Soru 92.** Türk Gümrük Tarife Cetvelinin **64. Fasıl (Ayakkabılar)** Notları ve Genel Açıklamaları uyarınca aşağıdakilerden hangisi **64. Fasıl kapsamında** sınıflandırılır?

A) Üzerinde fazlaca kullanıldığını gösteren izler bulunan ve balyalar hâlinde sunulan eski ayakkabılar  
B) Asbestten (amyant) mamul koruyucu ayakkabılar  
C) Ölçüye göre özel olarak yapılmış ortopedik ayakkabılar  
D) Patenleri takılı olmayan buz pateni ayakkabıları ile bir kere kullanılacak şekilde taban takılmış atılabilir ayakkabılar  
E) Tekerlekli patenleri takılı hâlde bulunan paten ayakkabıları  

---

**Soru 93.** Türk Gümrük Tarife Cetvelinin **71. Fasıl 4 ve 5 no.lu Notları** uyarınca, ağırlık itibarıyla **%94,5 bakır**, **%3 altın** ve **%2,5 platin** içeren bir metal alaşımı (amalgam değildir) nasıl sınıflandırılır?

A) Bakır alaşımı (Bölüm XV — Fasıl 74)  
B) Platin alaşımı (Bölüm XIV — Fasıl 71)  
C) Altın alaşımı (Bölüm XIV — Fasıl 71)  
D) Adi metal alaşımı (Bölüm XV — Fasıl 81)  
E) Kıymetli metallerle kaplamalı metal (Fasıl 71)  

---

**Soru 94.** Türk Gümrük Tarife Cetvelinin **XV. Bölüm (Adi Metaller) 2 no.lu Notunda** tanımlanan **"genel kullanıma mahsus aksam ve parça"** deyiminin kapsamı hakkında aşağıdakilerden hangisi **yanlıştır**?

A) 73.15 pozisyonundaki zincirler ile 73.18 pozisyonundaki vida, cıvata ve somunlar (ve diğer adi metallerden benzerleri) bu kapsamdadır.  
B) 83.01 pozisyonundaki kilitler ve 83.02 pozisyonundaki menteşe ve donanımlar bu kapsamdadır.  
C) Adi metallerden saat zemberekleri de (91.14) diğer adi metal yaylar gibi genel kullanıma mahsus aksam ve parça kapsamındadır.  
D) 83.06 pozisyonuna giren adi metalden çerçeve ve aynalar bu kapsamdadır.  
E) XVI. Bölüm (makineler) ve XVII. Bölüm (nakil vasıtaları) Notları, bu kapsamdaki adi metal aksam ve parçaları kendi bölümlerinin dışında bırakır.  

---

**Soru 95.** Türk Gümrük Tarife Cetvelinin **XVI. Bölüm (Makineler ve Elektrikli Cihazlar) Notları** hakkında aşağıdakilerden hangisi **yanlıştır**?

A) 84 veya 85. Fasılların herhangi bir pozisyonuna giren aksam ve parçalar (istisna tutulan genel parça pozisyonları hariç) hangi makineye ait olursa olsun kendi pozisyonlarında sınıflandırılır.  
B) Bir bütün oluşturmak üzere bir arada monte edilmiş karma makineler ve birden fazla işlem yapmak üzere tertiplenmiş makineler, metinde aksi belirtilmedikçe asıl fonksiyonu yapan makine gibi sınıflandırılır.  
C) 84 veya 85. Fasılların herhangi bir pozisyonunda açıkça belirlenmiş bir fonksiyonu aynı anda yapmak üzere boru, kablo veya transmisyon tertibatıyla bağlanmış farklı elemanlardan oluşan ünitenin tamamı o fonksiyona uygun pozisyonda sınıflandırılır.  
D) Karışık şekilde sevk edilen elektrikli ve elektronik hurda ve atıklar ile diğer hurda ve atıklar 85.49 pozisyonunda sınıflandırılır.  
E) Makine ve mekanik cihazlarda kullanılmak üzere vulkanize kauçuktan yapılmış taşıyıcı ve transmisyon kolanları (40.10), ait oldukları makineyle birlikte XVI. Bölümde sınıflandırılır.  

---

**Soru 96.** Türk Gümrük Tarife Cetvelinin **XVII. Bölüm (Nakil Vasıtaları) Notları** ve **87. Fasıl Notları** uyarınca aşağıdakilerden hangisi **yanlıştır**?

A) Hem karayolunda hem de raylar üzerinde kullanılabilecek şekilde özel olarak imal edilmiş taşıtlar 87. Fasılın uygun pozisyonunda sınıflandırılır.  
B) Aynı zamanda kara taşıtı olarak da kullanılabilecek şekilde özel olarak imal edilmiş hava taşıtları 87. Fasılın uygun pozisyonunda sınıflandırılır.  
C) Suda işletilmek üzere imal olunan hava yastıklı taşıtlar (sahile veya buz üzerine çıkabilecek yapıda olsun olmasın) 89. Fasıla girer.  
D) Sürücü mahalli ile teçhiz edilmiş motorlu şasiler 87.06 pozisyonunda değil, 87.02 ila 87.04 pozisyonlarında sınıflandırılır.  
E) Çocuklar için her türlü bisikletler 87.12 pozisyonunda, çocuklar için diğer tekerlekli araçlar ise 95.03 pozisyonunda sınıflandırılır.  

---

**Soru 97.** Türk Gümrük Tarife Cetvelinin **90. Fasıl (Optik, Ölçü, Kontrol ve Tıbbi Aletler)** Notları uyarınca aşağıdakilerden hangisi **doğrudur**?

A) 96.20 pozisyonundaki monopod, bipod ve tripodlar fotoğraf makinesi aksesuarı olarak 90. Fasılda sınıflandırılır.  
B) Silahlar için teleskopik dürbünler ve denizaltı veya tanklar için periskopik teleskoplar 90.05 pozisyonunda sınıflandırılır.  
C) Hem 90.13 hem de 90.31 pozisyonunda sınıflandırılabilen optik ölçü veya kontrol cihazları 90.13 pozisyonunda sınıflandırılır.  
D) XVI. Bölümün 3 ve 4 no.lu Not hükümleri (karma makineler ve fonksiyonel üniteler) 90. Fasıla da uygulanır.  
E) 70.09 pozisyonundaki optik olarak işlenmemiş cam aynalar 90. Fasıl kapsamında yer alır.  

---

**Soru 98.** Türk Gümrük Tarife Cetvelinin **97. Fasıl (Sanat Eserleri, Koleksiyon Eşyası ve Antikalar)** Notları ve Genel Açıklamaları uyarınca aşağıdakilerden hangisi **yanlıştır**?

A) Eskiliği 100 yılı aşan, sanatçı tarafından tamamen elle yapılmış bir yağlıboya tablo, antika eşya olarak 97.06 pozisyonunda sınıflandırılır.  
B) 49.07 pozisyonundaki kullanılmamış posta veya damga ve harç pulları 97. Fasıla dahil değildir.  
C) Ticari karakterde seri hâlde üretilen heykel kopyaları, sanatçılar tarafından tasarlanmış veya yaratılmış olsalar bile 97.03 pozisyonu dışında kalır.  
D) Yağlıboya resim, gravür ve estampların çerçeveleri, mahiyet ve kıymet itibarıyla çerçeveledikleri eşyanın değeriyle mütenasip ise bu eşya ile birlikte sınıflandırılır.  
E) 1 ila 4 no.lu Fasıl Notları saklı kalmak şartıyla, 97. Fasılda yer alan eşya Tarifenin diğer herhangi bir faslında değil bu Fasılda sınıflandırılır.  

---

**Soru 99.** Türk Gümrük Tarife Cetvelinin 21 Bölümlük sistematiğine göre, aşağıdaki eşyalardan hangisi diğer dördünden **farklı bir Bölümde** yer alır?

A) Ayakkabılar, getrler ve tozluklar  
B) Başlıklar ve aksamı  
C) Seyahat eşyası ve deriden el çantaları  
D) Şemsiyeler, güneş şemsiyeleri ve bastonlar  
E) Yapma çiçekler ve insan saçından eşya  

---

**Soru 100.** Aşağıdaki eşyaların Türk Gümrük Tarife Cetvelindeki **fasıl numaralarına göre küçükten büyüğe** doğru sıralanışı hangisidir?

- **I.** Seramik mamulleri
- **II.** Kauçuk ve kauçuktan eşya
- **III.** Halılar ve diğer dokumaya elverişli yer kaplamaları
- **IV.** Saatler ve bunların aksam ve parçaları
- **V.** Bakır ve bakırdan eşya

A) II – I – III – V – IV  
B) III – II – I – V – IV  
C) II – III – V – I – IV  
D) II – III – I – IV – V  
E) II – III – I – V – IV

---

## TOPLU CEVAP ANAHTARI TABLOSU (S1–S100)

| Soru | Cevap | Soru | Cevap | Soru | Cevap | Soru | Cevap | Soru | Cevap |
|---:|:---:|---:|:---:|---:|:---:|---:|:---:|---:|:---:|
| **S1** | **B** | **S21** | **B** | **S41** | **E** | **S61** | **B** | **S81** | **C** |
| **S2** | **C** | **S22** | **A** | **S42** | **A** | **S62** | **D** | **S82** | **B** |
| **S3** | **D** | **S23** | **B** | **S43** | **D** | **S63** | **E** | **S83** | **D** |
| **S4** | **A** | **S24** | **D** | **S44** | **E** | **S64** | **A** | **S84** | **C** |
| **S5** | **E** | **S25** | **D** | **S45** | **A** | **S65** | **C** | **S85** | **E** |
| **S6** | **C** | **S26** | **A** | **S46** | **C** | **S66** | **D** | **S86** | **A** |
| **S7** | **A** | **S27** | **E** | **S47** | **E** | **S67** | **B** | **S87** | **D** |
| **S8** | **E** | **S28** | **B** | **S48** | **A** | **S68** | **A** | **S88** | **B** |
| **S9** | **D** | **S29** | **D** | **S49** | **B** | **S69** | **E** | **S89** | **E** |
| **S10** | **E** | **S30** | **C** | **S50** | **B** | **S70** | **C** | **S90** | **C** |
| **S11** | **E** | **S31** | **D** | **S51** | **C** | **S71** | **A** | **S91** | **A** |
| **S12** | **A** | **S32** | **C** | **S52** | **B** | **S72** | **D** | **S92** | **D** |
| **S13** | **D** | **S33** | **C** | **S53** | **D** | **S73** | **B** | **S93** | **B** |
| **S14** | **B** | **S34** | **E** | **S54** | **E** | **S74** | **E** | **S94** | **C** |
| **S15** | **C** | **S35** | **A** | **S55** | **A** | **S75** | **A** | **S95** | **E** |
| **S16** | **D** | **S36** | **B** | **S56** | **D** | **S76** | **C** | **S96** | **B** |
| **S17** | **C** | **S37** | **B** | **S57** | **B** | **S77** | **D** | **S97** | **D** |
| **S18** | **A** | **S38** | **C** | **S58** | **C** | **S78** | **B** | **S98** | **A** |
| **S19** | **B** | **S39** | **E** | **S59** | **E** | **S79** | **E** | **S99** | **C** |
| **S20** | **D** | **S40** | **C** | **S60** | **A** | **S80** | **A** | **S100** | **E** |

**Şık Dağılımı Özeti:** **A:** 20 · **B:** 20 · **C:** 20 · **D:** 20 · **E:** 20 (Toplam: **100**)

---

## AYRINTILI ÇÖZÜMLER VE MEVZUAT DAYANAKLARI (S1–S100)

#### 1. Menşe ve Serbest Ticaret Anlaşmaları (S1–S8)

**S1 — Cevap: B**
- **Çözüm:** 11992 sayılı Cumhurbaşkanı Kararı (R.G. 18.11.2026/33434) ile ilan edildiği üzere Türkiye-Ukrayna STA 1 Ekim 2026 tarihinde yürürlüğe girmiş olup, mal ticaretine ilişkin ürün listelerindeki gümrük vergisi indirimleri 1 Ocak 2027 tarihinden itibaren uygulanacaktır. Dolayısıyla Kasım 2026 ithalatında anlaşma yürürlükte olmakla birlikte tarife indirimi henüz başlamamıştır.
- **Mevzuat Dayanağı:** 17.11.2026 tarihli ve 11992 sayılı CB Kararı (R.G. 18.11.2026 / 33434); Ticaret Bakanlığı Ukrayna STA duyurusu.

**S2 — Cevap: C**
- **Çözüm:** I doğrudur: AB ile Gümrük Birliği menşe değil serbest dolaşım esasına dayandığından A.TR ile ihraç edilen sanayi ürünlerinde üçüncü ülke girdileri için TEV devam eder. II doğrudur: Revize Bölgesel Konvansiyon'da geri ödeme yasağı yalnızca AS 50–63 üncü fasıllar için korunduğundan 01.01.2026 sonrası AKÇT ürünlerinin EUR.1 ile AB'ye ihracatında TEV doğmaz. III yanlıştır: Mısır'la 26.02.2026'dan itibaren çift kural seti geçerlidir; eski kurallara göre EUR-MED eşliğinde yapılan ihracatlarda mer'i mevzuat uyarınca TEV tahsilatına devam edilir.
- **Mevzuat Dayanağı:** Ticaret Bakanlığı İhracat GM 27.03.2026 tarihli ve 120421282 sayılı Yazı; Revize PEM Yönetmeliği md. 18/1.

**S3 — Cevap: D**
- **Çözüm:** Gümrük Genel Tebliği (Gümrük İşlemleri) Seri No: 149 uyarınca menşe ispat ve dolaşım belgelerinin basım, dağıtım, satış ve onayında yalnızca 3 kuruluş yetkilendirilmiştir: TOBB, TESK ve TİM. UND ile Gümrük Müşavirleri Derneklerinin (ve Türk Eximbank'ın) bu konuda yetkisi bulunmamaktadır.
- **Mevzuat Dayanağı:** Gümrük Genel Tebliği (Gümrük İşlemleri) Seri No: 149.

**S4 — Cevap: A**
- **Çözüm:** Türkiye'nin faydalanan ülke olarak ihracatında GTS kapsamında tek taraflı tercihli tarifeden yararlanmak üzere Form A Menşe Belgesi düzenlenebilen başlıca ülkeler Japonya, Avustralya ve Yeni Zelanda'dır. ABD Türkiye'yi GTS kapsamından çıkarmış olup, Rusya Federasyonu da Türkiye'ye GTS kapsamında Form A ile tercih tanımamaktadır. Ayrıca Form A Menşe Belgesi gümrük idarelerince vize edilmez, yetkili odalarca onaylanır.
- **Mevzuat Dayanağı:** GTS Uygulaması (2014/7064 s. Karar ve Ticaret Bakanlığı GTS ihracat düzenlemeleri).

**S5 — Cevap: E**
- **Çözüm:** GY md. 34/1'e göre XI. Bölüm tekstil ürünlerinde genel kural tarife pozisyonu değişikliği olmakla birlikte, GY Ek-5 listesinde yer alan tekstil ürünlerinde pozisyon değişikliği olup olmadığına bakılmaksızın listenin üçüncü sütununda belirtilen özel kural aranır. Ek-5'e göre 56.01 tarife pozisyonundaki ürünler için zorunlu tercihli olmayan menşe kuralı 'liflerden imalat'tır.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 34/1 ve Ek-5 (56.01 tarife pozisyonu).

**S6 — Cevap: C**
- **Çözüm:** 2006/10895 sayılı Karar md. 18/4 hükmüne göre 'İKİNCİ NÜSHADIR' kaydını taşıyan A.TR Dolaşım Belgesinin, ikinci nüshanın düzenlendiği tarihten değil, İLK A.TR Dolaşım Belgesinin ihracatçı gümrük idaresinin vize tarihinden itibaren dört (4) ay içinde ithalatçı ülke gümrük idaresine ibrazı zorunludur. Diğer seçenekler md. 18/1, 2, 3, 5 ve 6 ile birebir uyumludur.
- **Mevzuat Dayanağı:** 2006/10895 sayılı Karar md. 18/1–6.

**S7 — Cevap: A**
- **Çözüm:** 2006/10895 sayılı Karar md. 69 ve 74 uyarınca tedarikçi beyanının gerçekliğini ve bilgilerinin doğruluğunu kontrol etmek üzere gümrük idaresince talep edilen belge INF 4 Bilgi Formu'dur. Yetkilendirilmiş Gümrük Müşavirliği Tebliği (SK1/INF4) hükümlerine göre genel SK1 tespit raporları 5 ay içinde sunulurken, INF4 tespit kodu kapsamındaki raporların sunulma süresi talep yazısı tarihini müteakip en fazla 3 aydır.
- **Mevzuat Dayanağı:** 2006/10895 sayılı Karar md. 3, 69, 74; Yetkilendirilmiş Gümrük Müşavirliği Tebliği (SK1/INF4 süresi).

**S8 — Cevap: E**
- **Çözüm:** I doğrudur: 1/95 sayılı Gümrük Birliği Kararı sanayi ürünleri ve işlenmiş tarım ürünlerini kapsar; temel tarım ürünleri Gümrük Birliği dışında olduğundan OGT uygulama zorunluluğu yoktur. II doğrudur: 1/98 sayılı Karar kapsamı tarım ürünleri ticareti menşe esasına dayalıdır ve EUR.1 (veya fatura beyanı) ile yapılır. III doğrudur: İhracat GM'nin 27.03.2026/120421282 sayılı yazısına göre 01.01.2026 sonrasında 1/98 kapsamı tarım ürünlerinin EUR.1 ile AB'ye ihracatında Revize Konvansiyon gereği (50–63. fasıllar dışında olduğundan) TEV doğmaz.
- **Mevzuat Dayanağı:** 1/95 ve 1/98 sayılı Ortaklık Konseyi Kararları; İhracat GM 27.03.2026 / 120421282 sayılı Yazı.

#### 2. Beyan, Serbest Dolaşıma Giriş ve Gümrük Kanunu Genel Hükümler (S9–S17)

**S9 — Cevap: D**
- **Çözüm:** 04.12.2026 tarihli ve 33450 sayılı R.G.'de yayımlanan Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği değişikliğine göre; ileri veri analitiğiyle seçilen kişi veya işlemlerde, denetimin ilgiliye yazıyla bildirildiği tarihten nihai bilgilendirme yazısının tebliğine kadar geçen süre, 4458 sayılı GK'nın 234 ve 235 inci maddeleri bakımından 'gümrük idaresince tespit' sayılır. Bu nedenle ilgili firma bu süreçte kendiliğinden bildirime bağlı ceza indiriminden yararlanamaz.
- **Mevzuat Dayanağı:** Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliğinde Değişiklik Yapılmasına Dair Yönetmelik (R.G. 04.12.2026 / 33450).

**S10 — Cevap: E**
- **Çözüm:** 04.12.2026 tarihli Yönetmelik değişikliğine göre yıllık kontrol planını belirlemeye yetkili birim 'Ticaret Araştırmaları ve Risk Değerlendirme Genel Müdürlüğü'dür ve plan 'Rehberlik ve Teftiş Başkanlığının' görüşü alınarak belirlenir. Ayrıca birimlerin rapora ilişkin görüşlerini Genel Müdürlüğe bildirme süresi 3 ay değil, en geç 1 aydır (3 ay, bölge müdürlüklerinin rapordaki işlemleri tamamlama süresidir).
- **Mevzuat Dayanağı:** Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği (04.12.2026 / 33450 R.G. değişikliği).

**S11 — Cevap: E**
- **Çözüm:** Her üç öncül de doğrudur: 12025 sayılı CB Kararı ile onaylanan 1/2026 sayılı Karar kapsamındaki kolaylıklar kendiliğinden başlamaz; tarafların işlemlerini tamamladığını bildirdiği tarihi izleyen ayın ilk günü devreye girer (I). Firmaların YYS E-Başvuru Sisteminde veri paylaşım onayı vermesi şarttır (II). Karşılıklı tanıma risk değerlendirmesinde olumlu unsur ve öncelikli muayene sağlar ancak gümrük vergilerini kaldırmaz ve kontrolden muafiyet anlamına gelmez (III).
- **Mevzuat Dayanağı:** 27.11.2026 tarihli ve 12025 sayılı CB Kararı (R.G. 27.11.2026 / 33443); AB-Türkiye GİK 1/2026 sayılı Kararı.

**S12 — Cevap: A**
- **Çözüm:** GK md. 3/2-a uyarınca gümrük idareleri Ticaret Bakanlığı merkez ve taşra teşkilatındaki hiyerarşik birimlerdir (Gümrükler GM, Bölge Müdürlükleri, Gümrük Müdürlükleri, Tasfiye İşletme Müdürlükleri). Gümrük Saymanlık Müdürlükleri ise Ticaret Bakanlığına değil, Hazine ve Maliye Bakanlığına (Muhasebat) bağlı olduğundan gümrük idaresi sayılmaz. B (md. 3/14–15), C (md. 3/26), D (md. 3/20-b) ve E (md. 3/3) doğrudur.
- **Mevzuat Dayanağı:** 4458 sayılı Gümrük Kanunu md. 3/2-a, 3/3, 3/14, 3/15, 3/20-b, 3/26.

**S13 — Cevap: D**
- **Çözüm:** GK md. 57/1-b'ye göre henüz talep bulunmadığı hâlde açık deliller varsa gümrük idareleri eşyayı 3 iş günü süresince re'sen alıkoyabilir veya işlemlerini durdurabilir. GK md. 57/3'e göre durdurma kararının tebliğinden itibaren çabuk bozulabilir eşya için 3 iş günü, diğer eşya için 10 iş günü içinde ihtiyati tedbir kararı getirilmesi gerekir; haklı mazeret hâlinde hak sahibinin talebiyle gümrük idaresince 10 iş gününe kadar ek süre verilebilir.
- **Mevzuat Dayanağı:** 4458 sayılı Gümrük Kanunu md. 57/1-b ve 57/3.

**S14 — Cevap: B**
- **Çözüm:** GY md. 205/4-c uyarınca doğrudan ticaret politikası önlemi/İGV/EMY uygulanan ülke menşeli olduğu beyan edilen eşyada kural olarak menşe şahadetnamesi aranmaz. Ancak aynı fıkranın son iki cümlesindeki istisna gereği, eşyanın aynı zamanda birden fazla önlem/İGV/EMY'ye tabi olması ya da aynı düzenleme kapsamında ülkesine göre farklı oranların belirlenmiş olması hâlinde menşe şahadetnamesi aranır; ibraz edilmemesi durumunda tahsil edilmesi gerekenlerden en yüksek tutarlar esas alınır.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 205/4 (01.04.2020 / 31086 R.G. ile eklenen son iki cümle).

**S15 — Cevap: C**
- **Çözüm:** GY md. 76/3 uyarınca kanuni süre veya verilen ek sürenin bitiminden önce yazılı başvuru üzerine süre uzatılabilir ve 'BİR AYI AŞAN' süre uzatım taleplerinde gerekçenin belirtilmesi şarttır ('elli günü aşan' ifadesi sınavlarda sık kullanılan yanıltıcı bir çeldiricidir). A (76/1), B (76/2), D (76/4-a) ve E (76/4-b) doğrudur.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 76/1–4.

**S16 — Cevap: D**
- **Çözüm:** GY md. 75 ve özet beyan eksiklik/fazlalık takibatı kuralları uyarınca, çok sayıda konteynerin bir arada taşındığı durumlarda konteyner açılarak boşaltma listeleri düzenlenmişse, eksiklik/fazlalık takibatı konteynerden boşaltılan eşya bazında yapılır. Ayrıca özet beyan eksiklik/fazlalık yaptırımı GK md. 234 değil GK md. 237 hükümlerine tabidir.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 75; 4458 sayılı Gümrük Kanunu md. 237.

**S17 — Cevap: C**
- **Çözüm:** GİKY md. 149/2 hükmüne göre YYS sahibi nakliyeci kuruluşlar veya kara, deniz ve hava yolu işletmeleri, azaltılmış zorunlu bilgilerden oluşan özet beyanı 'yalnızca yetkilendirilmiş yükümlü statüsü tanınmış kişilerin eşyasını taşıdıkları durumlarda' verebilirler. A (md. 144/3), B (md. 144/2), D (md. 57/1-a ve 57/2) ve E (md. 4/2) doğrudur.
- **Mevzuat Dayanağı:** Gümrük İşlemlerinin Kolaylaştırılması Yönetmeliği md. 4/2, 57/1-2, 144/2-3, 149/2.

#### 3. Dahilde İşleme Rejimi — DİR (S18–S23)

**S18 — Cevap: A**
- **Çözüm:** GK md. 108/7 uyarınca eşdeğer eşya, işlem görmüş ürünlerin imali için ithal eşyasının yerine kullanılan serbest dolaşımda bulunan eşyadır. GK md. 109'a göre işlem görmüş ürünlerin eşdeğer eşyadan elde edilmesine veya eşdeğer eşyadan elde edilen işlem görmüş ürünlerin ithal eşyasının serbest dolaşıma girmesinden önce TGB dışına ihraç edilmesine (önceden ihracat) izin verilebilir; ayrıca eşdeğer eşya kullanımına kolaylaştırma, yasaklama veya kısıtlama getirilebilir. E şıkkı ikincil işlem görmüş ürün tanımıdır (md. 108/6).
- **Mevzuat Dayanağı:** 4458 sayılı Gümrük Kanunu md. 108/6–7 ve md. 109.

**S19 — Cevap: B**
- **Çözüm:** I doğrudur: AB'ye A.TR Dolaşım Belgesi ile ihraç edilen sanayi ürünleri bünyesindeki üçüncü ülke menşeli girdiler için TEV doğar (Revize PEM sonrası da değişmemiştir). II doğrudur: İthalatın tercihli rejim kapsamında yapıldığı menşe ülke ile varış ülkesi aynıysa TEV aranmaz. III yanlıştır: AB'ye ihraç edilen harp araç, gereç, teçhizat, makine, cihaz, sistemleri ve bunların yedek parçaları için TEV tahsilatı aranmaz (2006/12 Tebliğ md. 33 / TEV istisnaları).
- **Mevzuat Dayanağı:** 4458 sayılı GK md. 194; İhracat 2006/12 sayılı DİR Tebliği md. 33; İhracat GM 27.03.2026 / 120421282 Yazı.

**S20 — Cevap: D**
- **Çözüm:** 2006/12 sayılı Tebliğ md. 28/2 uyarınca şartlı muafiyet kapsamında serbest bölgeye yapılan ihracatın taahhüt kapatmada geçerli olması için en geç belge/izin süresi bitiminden itibaren 3 ay içinde; başka bir ülkeye satış, YTB veya başka belge/izin kapsamında TGB'ye ithalat, serbest bölgedeki tesislerin yapımında veya makine-teçhizat/demirbaş olarak kullanım, gemi inşa teslimi, gümrüksüz satış mağazalarına satış veya taşıtlara kumanya teslimi tevsik edilmelidir. 6 ay içinde başka kullanıcıya devredip stokta bekletme bu haller arasında değildir.
- **Mevzuat Dayanağı:** İhracat: 2006/12 sayılı Dahilde İşleme Rejimi Tebliği md. 28/2.

**S21 — Cevap: B**
- **Çözüm:** 2006/12 Tebliğ md. 20/2'ye göre gemi inşa, komple tesis, üretim süreci 12 ayı aşan ürünler ve savunma sanayii ürünlerinde süre proje süresi kadar belirlenebilir. Md. 20/3'e göre süre sonu, sürenin bitiminin rastladığı ayın son günüdür. Md. 21/1'e göre DİİB ek süre başvurusu belge süresi sonundan itibaren en geç 3 ay içinde (Dİİ'de 2 ay) yapılır. Md. 22/2'ye göre ihracat/üretim gerçekleşme oranının en az %25 olması hâlinde belge orijinal süresinin yarısı kadar ek süre verilebilir.
- **Mevzuat Dayanağı:** İhracat: 2006/12 sayılı Dahilde İşleme Rejimi Tebliği md. 20/2–3, 21/1, 22/2.

**S22 — Cevap: A**
- **Çözüm:** GK md. 115/1 uyarınca yönetmelikle belirlenen listedeki ikincil işlem görmüş ürünlerin serbest dolaşıma sokulmasında ithalat vergileri, asıl işlem görmüş ürünün ihraç edilen kısmı oranında ikincil ürünlerin SDGR beyannamesinin tescil tarihindeki unsurlarına göre hesaplanır; ancak izin hak sahibi GK md. 114 usulüne göre tahakkuk talep edebilir. Ayrıca Ticaret Bakanlığının 13.11.2026/128536369 sayılı yazısıyla DİR'de oluşan kumaş kırpıntılarının 2020/9 sayılı Tebliğ kapsamındaki gözetim kaydından muaf tutulması talebi reddedilmiş olup kayda alma uygulaması sürmektedir.
- **Mevzuat Dayanağı:** 4458 sayılı GK md. 115/1; Ticaret Bakanlığı 13.11.2026 tarihli ve 128536369 sayılı Yazı; 2020/9 sayılı Gözetim Tebliği.

**S23 — Cevap: B**
- **Çözüm:** 2006/12 sayılı Tebliğ md. 45/1-ç ve (d) bentleri uyarınca; belge/izin kapsamında ithal edilen işletme malzemesinin CIF ithal tutarı gerçekleşen FOB ihraç tutarının genel olarak %2'sini (doğal taşlar ile kıymetli maden ve taş ihraç taahhüdü içeren belgelerde %10'unu), değişmemiş eşyanın CIF ithal tutarı ise gerçekleşen FOB ihraç tutarının %1'ini aşamaz; aşan kısma tekabül eden alınmayan vergi müeyyideli olarak tahsil edilir.
- **Mevzuat Dayanağı:** İhracat: 2006/12 sayılı Dahilde İşleme Rejimi Tebliği md. 45/1-ç ve 45/1-d.

#### 4. Transit, TIR ve ATA Karnesi (S24–S29)

**S24 — Cevap: D**
- **Çözüm:** GGT Transit Seri No: 4 md. 4/1 (31.12.2023 / 32416 R.G. Seri No: 15 Tebliğ ile eklenen cümle) uyarınca: 'Ortak transit rejiminde bireysel teminat olarak nakit TL veya Türkiye Cumhuriyet Merkez Bankası tarafından kabul edilen dövizlerin kullanılmasına izin verilmez.' A (md. 3/1-d, 9/3), B (md. 9/4), C (md. 9/5) ve E (md. 9/1) doğrudur.
- **Mevzuat Dayanağı:** Gümrük Genel Tebliği (Transit Rejimi) Seri No: 4 md. 3/1-d, 4/1, 9/1–5.

**S25 — Cevap: D**
- **Çözüm:** GGT Transit Seri No: 4 md. 4/4'e göre transit teminatının hesaplanmasında eşyanın serbest dolaşımda olması, tercihli tarife veya kota uygulaması dikkate alınmaksızın en yüksek oranlar esas alınarak doğabilecek vergilerin tam tutarı dikkate alınır; ortak transitte serbest dolaşımdaki eşya serbest dolaşımda bulunmayan eşya kabul edilir. Md. 5/1-a'ya göre kapsamlı teminatta yetkili idare Bölge Müdürlükleri iken, teminattan vazgeçme için yetkili teminat gümrük idaresi Gümrükler Genel Müdürlüğüdür.
- **Mevzuat Dayanağı:** Gümrük Genel Tebliği (Transit Rejimi) Seri No: 4 md. 3/1-f-g, 4/4 ve 5/1-a.

**S26 — Cevap: A**
- **Çözüm:** GGT TIR Seri No: 1 md. 22/2'ye göre geçerlilik süresinin bitiş tarihinde veya öncesinde hareket gümrük idaresince kabul edilen TIR karnesi taşıma sonlandırılıncaya kadar geçerlidir. Md. 58/4'e göre aktarma zorunlu olup taşıt onay belgesi bulunan taşıt temin edilemezse eşya muayene edilir, TIR karnesine uygunsa karne meşruhatla sonlandırılır ve taşıt transit beyannamesi kapsamında sevk edilir. Ayrıca D şıkkı yanlıştır: 04.07.2026/33300 R.G. değişikliğiyle md. 20/1'de hareket ve varış idarelerinin toplam sayısı azami 8 olarak düzenlenmiştir.
- **Mevzuat Dayanağı:** Gümrük Genel Tebliği (TIR İşlemleri) Seri No: 1 md. 20/1 (04.07.2026 / 33300 R.G.), md. 22/2 ve md. 58/4.

**S27 — Cevap: E**
- **Çözüm:** Üç öncül de doğrudur: 1 Seri No.lu TIR Tebliği md. 61 ve Ek-10 kapsamında yüksek riskli içki/tütün ürünlerinin (tağyir edilmemiş etil alkol, tafia vb.) miktarı ne olursa olsun normal TIR karnesiyle taşınması yasaktır; buna karşılık tağyir (denatüre) edilmiş etil alkol ve metil alkol taşınabilir. 1975 TIR Sözleşmesine Gürcistan, BAE, Rusya ve Ürdün taraf iken Libya taraf değildir.
- **Mevzuat Dayanağı:** 1975 TIR Sözleşmesi; GGT (TIR İşlemleri) Seri No: 1 md. 61 ve Ek-10.

**S28 — Cevap: B**
- **Çözüm:** GY md. 227/7 hükmüne göre 'Bir Türk limanına denizyolu ile gelen serbest dolaşımda olmayan eşyanın gemiden indirilmeksizin aynı gemi ile bir başka Türk limanına taşınması durumunda transit beyannamesi düzenlenmez.' Diğer seçenekler md. 227/1, 3, 5 ve 6 ile birebir uyumludur.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 227/1–7.

**S29 — Cevap: D**
- **Çözüm:** GGT Geçici İthalat Seri No: 4 md. 4'e göre ATA Karnesi kapsamı eşya varışından önce elektronik olarak beyan edilebilir ve md. 6/1–2'ye göre Ek B1 ve Ek B3 eşyasına 6 aydan az olmayacak şekilde yurtta kalma süresi verilir. A yanlıştır (taşıma araçları hariç, md. 2). B yanlıştır (posta trafiğinde kabul edilmez, md. 3). C yanlıştır (pasaporta özel işaret gerekmez, md. 4/f). E yanlıştır (Oda, Elçilik/Konsolosluk veya Noter imza/mührü gerekir, md. 4/a).
- **Mevzuat Dayanağı:** Gümrük Genel Tebliği (Geçici İthalat) Seri No: 4 md. 2, 3, 4/a, 4/f ve 6/1–2.

#### 5. Antrepo ve İşleticiler (S30–S34)

**S30 — Cevap: C**
- **Çözüm:** GY md. 518/2 (22.08.2025 R.G. değişikliği) uyarınca asgari ödenmiş sermaye şartı: 1. ve 2. Bölge illeri için 40.000.000 TL, 3. ve 4. Bölge illeri için 20.000.000 TL, 5. ve 6. Bölge illeri için 10.000.000 TL'dir. Ayrıca GY md. 518/9'a göre yatırım izni verilenlerin bildirim tarihinden itibaren 6 ay içinde tesisi hazır hâle getirerek ilgili gümrük müdürlüğüne başvurması gerekir.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 518/2 (22.08.2025 R.G. değişikliği) ve md. 518/9.

**S31 — Cevap: D**
- **Çözüm:** GY md. 525/7-a ve (b) bentleri uyarınca: YGM asgari ücret tarifesinin altında hizmet verilmesi sonucu YGM belgesinin geri alınmasında 1 ay, ancak YGM ile antrepo işleticisi arasında tespit işlemi haricinde doğrudan veya dolaylı iş ilişkisinin tespiti hâlinde 1 ay değil 3 AY süreyle ilgili antrepoya eşya alınmasına izin verilmez! A, B, C (md. 525/10) ve E (md. 525/11 — 22.08.2025 R.G. değişikliği) doğrudur.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 525/7, 525/10 ve 525/11 (22.08.2025 R.G.).

**S32 — Cevap: C**
- **Çözüm:** GY md. 527/2'ye göre ilk 1.000 m² veya 2.000 m³ için 3.000.000 TL, sonraki her 1.000 m² veya 2.000 m³ (küsuratlar yukarı tamamlanır) için 1.000.000 TL hesaplanır ve 40.000.000 TL tavanı 'her bir antrepo için' uygulanır (md. 527/2-ç):
• 1. Antrepo (42.000 m²): 3M + 41M = 44M → tek antrepo tavanı gereği 40.000.000 TL
• 2. Antrepo (5.500 m²): 3M + 5M (4.500 m² → 5 dilim) = 8.000.000 TL
• 3. Antrepo (6.200 m³): 3M + 3M (4.200 m³ → 3 dilim) = 6.000.000 TL
• 4. Antrepo (800 m²): 3.000.000 TL
• 5. Antrepo (1.500 m³): 3.000.000 TL
Toplam = 40M + 8M + 6M + 3M + 3M = 60.000.000 TL. Antrepo sayısı 5 ve üzeri olduğundan (md. 527/5) toplamın %75'i (%25 indirim) alınır: 60.000.000 × 0,75 = 45.000.000 TL.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 527/2 ve 527/5.

**S33 — Cevap: C**
- **Çözüm:** GY md. 550/2-b-(2) uyarınca rafineri mevcudunun tespitinde, karşılaştırma sonucunda kayden antrepo sahasında mevcut görülen miktar ile envanter miktarları arasında bulunacak ve yıllık ithal tutarının %2'sini aşmayan eksik veya fazlalıklar verim marjı kabul edilir.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 548–550/2-b-(2).

**S34 — Cevap: E**
- **Çözüm:** GY md. 553/1'e göre kapatılan antrepo ve geçici depolama yerlerinin dosyaları kapanış tarihinden itibaren 3 yıl değil 5 YIL süreyle saklanır. Ayrıca md. 553/3-c uyarınca makbuzun 7 gün içinde ibraz edilmemesi hâlinde 30 gün değil, bu sürenin bitiminden itibaren 15 GÜN içinde bir müzekkere ile durum aynı vergi dairesine bildirilir. A, B, C ve D şıkları md. 553/2–3 ile tam uyumludur.
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği md. 553/1–3.

#### 6. Muafiyetler, Posta-Hızlı Kargo, Sınır Ticareti ve Kumanya (S35–S41)

**S35 — Cevap: A**
- **Çözüm:** 2009/15481 sayılı Karar md. 62/1 (07.01.2026/33130 R.G., yürürlük 06.02.2026) hükmüyle genel 30 Avro basitleştirilmiş kargo eşyası kaldırılmış; md. 62/1 yalnızca sağlık kuruluşu raporu veya doktor reçetesine istinaden gerçek kişiye gelen, ticari olmayan, 1.500 Avro ve brüt 30 kg'ı aşmayan ilaç cinsi eşya ile takviye edici gıdalara özgülenmiştir. AB'den doğrudan gelirse %30, diğer ülkelerden (Japonya) %60 (ÖTV IV listede yer alırsa ilave +%20) tek ve maktu vergi uygulanır. Dolayısıyla takviye edici gıdaya %60 (600 Avro) uygulanırken, 25 Avro kılıf md. 62/1 dışındadır.
- **Mevzuat Dayanağı:** 2009/15481 sayılı Karar md. 62/1 ve 62/5 (07.01.2026 / 33130 R.G., yürürlük 06.02.2026).

**S36 — Cevap: B**
- **Çözüm:** 03.01.2026/33126 R.G. Seri No: 5 Tebliğ ile güncellenen 2009/15481 md. 126 ve Posta/Hızlı Kargo Tebliği md. 10/7'ye göre ETGB ihracat sınırı brüt 600 kg ve 30.000 Avro'dur. Md. 10/6'ya göre taşıma aracı hareket idaresini terk ettikten sonraki 24 saat içinde düzeltme yapılabilir. C yanlıştır (asgari altılı tarife alt pozisyonu, md. 10/5). D yanlıştır (gönderilen eşyada hem ulusal hem ortak transitte asıl sorumlu operatördür, md. 10/9). E yanlıştır (havalimanı gümrük müdürlüklerinden yapılır, md. 10/8).
- **Mevzuat Dayanağı:** 2009/15481 sayılı Karar md. 126; GGT (Posta ve Hızlı Kargo) Seri No: 1 md. 10/5–9 (Seri No: 5 R.G. 03.01.2026 / 33126).

**S37 — Cevap: B**
- **Çözüm:** 2009/15481 md. 97 ve 2026/12 sayılı Genelge uyarınca muafiyetle ithal edilen eşyanın muafiyet hakkı olmayanlara devri, satışı veya kiralanması gümrük idaresinin iznine tabidir ve bu durumda doğması gereken gümrük vergileri tahsil edilir. A, C, D ve E seçenekleri 2026/12 sayılı Genelge hükümleriyle tam uyumludur.
- **Mevzuat Dayanağı:** 2009/15481 sayılı Karar md. 97; Ticaret Bakanlığı 2026/12 sayılı Genelge (19.11.2026).

**S38 — Cevap: C**
- **Çözüm:** I doğrudur: Karar md. 58/2 uyarınca Ek-9 (A) bölümü yalnız yolcu beraberinde, (B) bölümü ise yolcu gelişinden 1 ay önce veya 3 ay sonra getirilebilir. II doğrudur: 18 yaş üstü yolcu için puro 50 adet, >%22 alkol 1 L, parfüm-kolonya toplam 600 ml'ye kadar (500 ml ≤ 600 ml), cilt bakım/makyaj 5 adet muafiyet sınırındadır. III yanlıştır: Ek-9 eşyası için 430 Avro kıymet limitine değil, kendi miktar limitlerine bakılır; çay sınırı 1 kg, puro sınırı 50 adettir.
- **Mevzuat Dayanağı:** 2009/15481 sayılı Karar md. 58/2, md. 60 ve Ek-9.

**S39 — Cevap: E**
- **Çözüm:** 4874 sayılı Karar md. 9/3'e göre ithalatta eşyanın ilgili sınır ülkesinde üretildiğine dair menşe şahadetnamesi aranır ve üçüncü ülke menşeli ürünlerin ithalatına izin verilmez. Ayrıca md. 11/1 gereğince petrol ve petrol ürünleri, damping/sübvansiyon/korunma önlemine tabi ürünler ile canlı hayvan ve hayvansal ürünler sınır ticaretine konu edilemez. A (md. 6/3), B (md. 8/4), C (md. 9/1) ve D (md. 9/2) doğrudur.
- **Mevzuat Dayanağı:** 4874 sayılı Sınır Ticaretinin Düzenlenmesine İlişkin CB Kararı md. 6/3, 8/4, 9/1–3, 11/1–2.

**S40 — Cevap: C**
- **Çözüm:** I doğrudur: Türk bayraklı gemide ölçüt kıymet değil 'ağırlık', oran ise 'yarısından fazlası'dır. II doğrudur: GY md. 482/2 ilkesine göre dış seferden gelip hiç dahili yük almadan başka Türk liman/havalimanına ihraç yükü almak üzere boş yapılan sefer dış seferin devamı sayılır ve GK md. 176 kapsamında vergisiz yakıt kullanılabilir. III yanlıştır: Öncesi iç sefer olduğundan (dış seferden gelmediğinden) Antalya'ya yapılan boş uçuş dış seferin devamı sayılmaz ve vergisiz yakıt kullanılamaz.
- **Mevzuat Dayanağı:** 4458 sayılı GK md. 176; Gümrük Yönetmeliği md. 482/2 ve dış sefer uygulama hükümleri.

**S41 — Cevap: E**
- **Çözüm:** 2009/15481 sayılı Karar md. 49/4 uyarınca 'Taşınabilir alet ve cihazlar hariç olmak üzere, bir ticaret veya meslek icabı kullanılacak malzemelerin bu Ayırımdaki hükümler kapsamında muaf olarak serbest dolaşıma girişine izin verilmez.' A (md. 46/2), B (md. 47/1), C (md. 54/1) ve D (md. 52/1–2) doğrudur.
- **Mevzuat Dayanağı:** 2009/15481 sayılı Karar md. 46/2, 47/1, 49/4, 52/1–2, 54/1.

#### 7. Kaçakçılıkla Mücadele — 5607 s.K. (S42–S44)

**S42 — Cevap: A**
- **Çözüm:** 5607 s.K. md. 3/22'ye göre fiiller teşebbüs aşamasında kalsa bile tamamlanmış gibi cezalandırılır; md. 3/23'e göre eşya değerinin fahiş olması hâlinde ceza yarısından bir katına kadar artırılır. B yanlıştır (ters yazılmış: hafifse yarısına, pek hafifse 1/3'üne kadar indirilir). C yanlıştır (md. 3/10 yalnızca akaryakıt, tütün, makaron, yaprak sigara kâğıdı, etil alkol/metanol/alkollü içkiyi kapsar; elektronik/ilaç/canlı hayvan yok). D yanlıştır (md. 3/21'de yalnız 2–5 yıl hapis var, adli para cezası yok). E yanlıştır (5607 md. 14 mülga edilmiştir).
- **Mevzuat Dayanağı:** 5607 sayılı Kaçakçılıkla Mücadele Kanunu md. 3/10, 3/21, 3/22, 3/23; mülga md. 14.

**S43 — Cevap: D**
- **Çözüm:** 5607 s.K. md. 4/7 uyarınca kaçakçılık fiillerini önlemek, izlemek ve araştırmakla görevli olup da bu Kanun'da tanımlanan suçların işlenmesine kasten göz yuman kişi, 'işlenen suçun müşterek faili olarak' sorumlu tutulur. A (md. 4/1), B (md. 4/2), C (md. 4/3) ve E (md. 4/8) eşleştirmeleri doğrudur.
- **Mevzuat Dayanağı:** 5607 sayılı Kaçakçılıkla Mücadele Kanunu md. 4/1, 4/2, 4/3, 4/7, 4/8.

**S44 — Cevap: E**
- **Çözüm:** Üç öncül de güncel mevzuata göre doğrudur: 5607 md. 5/2-a gereği (md. 3/7 hariç) gümrüklenmiş değerin 2 katının soruşturma evresinde ödenmesi hâlinde ceza 1/2 (kovuşturmada hükme kadar ödenirse 1/3) indirilir. 09.11.2022 Kanun ve 18.01.2024 Yönetmelik değişiklikleriyle defterdarlık yerine YİKOB getirilmiş, yönetmelik çıkarma yetkisinden Hazine ve Maliye Bakanlığı çıkarılarak EPDK görüşüyle yalnız Ticaret ve İçişleri Bakanlıkları yetkili kılınmıştır.
- **Mevzuat Dayanağı:** 5607 sayılı KMK md. 5/2, md. 11 & md. 16/A (09.11.2022); Kaçak Akaryakıt Yönetmeliği md. 18 ve md. 21 (18.01.2024 değişikliği).

#### 8. Kambiyo, İhracat, YGM ve Uluslararası Sözleşmeler (S45–S50)

**S45 — Cevap: A**
- **Çözüm:** 32 sayılı Karar md. 3/d (15.03.2025 değişikliği) uyarınca 185.000 TL'yi aşan Türk parasının yurt dışına çıkarılması Bakanlıkça belirlenecek esaslar dâhilinde yapılır (eski 25.000 TL sınırı yükseltilmiştir). Md. 7/2-b'ye göre standart ve standart dışı işlenmemiş kıymetli madenlerin genel ithali yalnız TCMB ve kıymetli madenler aracı kuruluşlarınca yapılır ve 3 iş günü içinde Borsa İstanbul A.Ş.'ye teslim edilir. DİR kapsamında ise standart dışı işlenmemiş kıymetli maden ithali serbesttir (7/2-ç) ve aracı kuruluşların DİR kapsamı ithalatında Borsa İstanbul'a teslim şartı yoktur (7/2-d). Ayrıca efektif çıkış sınırı 10.000 Avro'dur (md. 4/f).
- **Mevzuat Dayanağı:** Türk Parası Kıymetini Koruma Hakkında 32 sayılı Karar md. 3/d (15.03.2025), md. 4/f, md. 7/2-a–d.

**S46 — Cevap: C**
- **Çözüm:** Teyit komisyonu, ihracatçının alıcının ödememe/ödeme güçlüğü riskinden korunmak üzere riski üstlenen teyit bankasına ödediği komisyondur (ihbar komisyonunda risk üstlenilmez). A yanlıştır (1-M Genelgesinde zorunlu devir oranı %0'dır). B yanlıştır (NZD, TCMB'ce alım-satım konusu yapılan konvertibl dövizlerden değildir). D yanlıştır (GY md. 57/2: TCMB'nin Alım Satıma Konu Olmayan Dövizlere İlişkin Bilgi Amaçlı Kurlar Listesi esas alınır). E yanlıştır (serbest dövizli ticaret karşılıklı ticaret türü değildir).
- **Mevzuat Dayanağı:** TCMB 1-M Genelgesi; Gümrük Yönetmeliği md. 57/2; Dış Ticaret Ödeme Şekilleri ve Gümrük Kıymeti Uygulaması.

**S47 — Cevap: E**
- **Çözüm:** 2025/9903 sayılı CB Kararı md. 23/2'ye göre 'Teşvik belgesi kapsamında serbest bölgelerden kullanılmış komple tesis ithaline izin verilmez.' Ayrıca md. 23/5 uyarınca kullanılmış komple tesis veya kullanılmış makine ve teçhizat; vergi indirimi, makine desteği ve faiz veya kâr payı desteğinden faydalanamaz. A (md. 13/3), B ve C (md. 13/4) ile D (md. 23/1) doğrudur.
- **Mevzuat Dayanağı:** 2025/9903 sayılı Yatırımlarda Devlet Yardımları Hakkında CB Kararı md. 13/3–4 ve md. 23/1, 2, 5.

**S48 — Cevap: A**
- **Çözüm:** GY Ek-14 uyarınca 1000 daha önce bir rejime tabi tutulmamış eşyanın kesin ihracatı, 1040 muafiyete tabi olmadan serbest dolaşım ile eş zamanlı yurt içi kullanıma giren eşyanın kesin ihracatı, 1023 ise ihraç edildiği şekliyle geri gelmek üzere geçici ihraç edilen eşyanın kesin ihracatıdır (HİR sonrası kesin ihracat 1021'dir). C yanlıştır (çıkış bildirimi taşıt TGB'yi terk edinceye kadar verilir, sonra verilirse GK 241/1 uygulanır). D yanlıştır (çıkış özet beyanı 150 gün). E yanlıştır (yükümlüye 3 numaralı nüsha iade edilir).
- **Mevzuat Dayanağı:** Gümrük Yönetmeliği Ek-14; GK md. 165/C–D, md. 241/1; Çıkış Bildirimi ve Çıkış Özet Beyanı hükümleri.

**S49 — Cevap: B**
- **Çözüm:** Asgari Ücret Tarifesi Tebliği md. 5/1-b (30.12.2025 R.G.) uyarınca SDŞ, DTSŞ ve YYS sahibi firmaların ihracat işlemlerinde %20 indirim uygulanabilir; OKSB ve onaylanmış ihracatçı ibaresi bentten çıkarılmıştır (eski %25 oranı geçersizdir). YGM Tebliği md. 6/2 gereği yetki belgesi başvuruları en geç 60 günde sonuçlandırılır. C yanlıştır (OK1 süresi 30 gündür ve süre geçerse geçersizdir). D yanlıştır (2026 tavanları İTH-13: 78.000 TL, ANT-1: 26.000 TL). E yanlıştır (md. 4/1-ğ'de 'şartlı tespit raporu' tanımlanmıştır).
- **Mevzuat Dayanağı:** Asgari Ücret Tarifesi Tebliği md. 5/1-b ve 5/1-ç (R.G. 30.12.2025); Yetkilendirilmiş Gümrük Müşavirliği Tebliği md. 4/1-ğ, 6/2, 16/e.

**S50 — Cevap: B**
- **Çözüm:** 1980 tarihli Milletlerarası Mal Satımına İlişkin Sözleşmeler Hakkında BM Antlaşması (CISG), 'Viyana Satım Sözleşmesi' olarak bilinir ve Türkiye bu sözleşmeye taraftır. 7223 sayılı Ürün Güvenliği ve Teknik Düzenlemeler Kanunu'na göre ürünlerin hem güvenli hem teknik düzenlemeye uygun olması zorunludur; ithalatçının yükümlülüğü beyanname tesciliyle bitmez (piyasaya arz, izlenebilirlik vb. devam eder) ve dış ticarette uygunluk denetimlerinin usul ve esasları Cumhurbaşkanınca belirlenir.
- **Mevzuat Dayanağı:** 1980 BM Viyana Satım Sözleşmesi (CISG); 7223 sayılı Ürün Güvenliği ve Teknik Düzenlemeler Kanunu md. 3, 5, 9 ve ilgili hükümleri.

---

#### 9–13. Vergi-Hesaplama, İç Vergiler, Yükümlülük-Cezalar, Rejimler ve Tarife (S51–S100)

**S51 — Cevap: C** (16.000 TL / 20.000 TL)
- **Dayanak:** 3065 s. KDVK md. 21/ç (7555 s. Kanun, R.G. 24.07.2025) & 4760 s. ÖTVK md. 16/4.
- **Hesaplama:**
  - Gümrük Vergisi = `40.000 × %10 = 4.000 TL`
  - Teminata bağlanan ÖTV (I) = `3.000 litre × 12 TL = 36.000 TL` *(gümrükte nakden tahsil edilmez, teminata bağlanır)*.
  - 24.07.2025 değişikliği (KDVK md. 21/ç) uyarınca teminatın hesaplanmasına esas ÖTV tutarı **KDV matrahına dahil edilir**:
    - `KDV Matrahı = 40.000 + 4.000 + 36.000 = 80.000 TL`
    - `KDV = 80.000 × %20 = 16.000 TL`
  - Gümrük idaresince tahsil edilecek toplam vergi = `GV + KDV = 4.000 + 16.000 = 20.000 TL`.
- **Tuzak:** A şıkkı 24.07.2025 öncesi eski kuraldır; B şıkkı teminata bağlanan 36.000 TL ÖTV'yi nakden tahsil edilmiş gibi toplama ekler.

**S52 — Cevap: B** (225.000 TL)
- **Dayanak:** 4458 s. GK md. 24, 27, 28, 30 & GY md. 51/9.
- **Hesaplama (`1 USD = 10 TL`):**
  - FOB bedel: `200 × 100 × 10 = 200.000 TL` *(DAHİL)*
  - Yurt dışı navlun: `1.500 × 10 = 15.000 TL` *(GK 27/1-e DAHİL)*
  - Belgesiz sigorta (emsal %3 — GY md. 51/9): `200.000 × %3 = 6.000 TL` *(DAHİL)*
  - Satış komisyonu: `400 × 10 = 4.000 TL` *(GK 27/1-a-i DAHİL)*
  - **Gümrük Kıymeti** = `200.000 + 15.000 + 6.000 + 4.000 = 225.000 TL`.
- **Hariç Unsurlar:** Satın alma komisyonu (`5.000 TL`, GK 27/4 & 28/1-e), ardiye (`8.000 TL`), yurt içi ekspertiz (`3.000 TL`) ve tescil sonrası fazla çalışma (`2.000 TL`) gümrük kıymetine **dahil edilmez**.

**S53 — Cevap: D** (256.500 TL)
- **Dayanak:** 3065 s. KDVK md. 21/a, b, c.
- **Hesaplama:**
  - Gümrük Kıymeti (S52): `225.000 TL`
  - Gümrük Vergisi (`%8`): `225.000 × %8 = 18.000 TL` *(KDVK 21/b)*
  - Ek Mali Yükümlülük (EMY): `200 × 1,5 × 10 = 3.000 TL` *(KDVK 21/b)*
  - Satın alma komisyonu (yurt dışında ödenen, vergilendirilmemiş): `500 × 10 = 5.000 TL` *(KDVK 21/c DAHİL)*
  - Tescil öncesi ardiye (KDV istisnalı): `8.000 − 2.500 = 5.500 TL` *(KDVK 21/c DAHİL)*
  - **KDV Matrahı** = `225.000 + 18.000 + 3.000 + 5.000 + 5.500 = 256.500 TL`.
- **Hariç Unsurlar:** Tescil sonrası ardiye (`2.500 TL`), tescil sonrası fazla çalışma (`2.000 TL`) ve Türkiye'de KDV'si ödenerek faturalandırılan ekspertiz gideri (`3.000 TL`) KDV matrahına **girmez**.

**S54 — Cevap: E** (504.000 TL)
- **Dayanak:** 4458 s. GK md. 3/26, 24/3-b, 27/1-b-ii, 27/1-c, 27/5-a, 28/1-d & 5607 s.K. md. 2/1-b.
- **Hesaplama:**
  - Gümrük Kıymeti = `300.000 (CIF) + 30.000 (bedelsiz kalıp & nakliye) + 20.000 (satış koşulu royalti) = 350.000 TL`.
  - *(Türkiye'de çoğaltma hakkı 15.000 TL [GK 27/5-a] ve alıcının kendi hesabına pazarlama gideri 25.000 TL [GK 24/3-b] gümrük kıymetine **hariçtir**.)*
  - GV (`%10`) = `35.000 TL` · İGV (`%10`) = `35.000 TL`
  - KDV Matrahı = `350.000 + 35.000 + 35.000 = 420.000 TL` → KDV (`%20`) = `84.000 TL`
  - **Gümrüklenmiş Değer** = `GK + İthalat Vergileri = 350.000 + (35.000 + 35.000 + 84.000) = 504.000 TL`.

**S55 — Cevap: A** (176.000 TL / 52.800 TL)
- **Dayanak:** 4458 s. GK md. 234/1-b, 234/3 (%10 güncel oran), 234/6 & KDVK md. 51.
- **Hesaplama:**
  - Ek GV = `400.000 × %5 = 20.000 TL`
  - Ek İGV = `400.000 × %15 = 60.000 TL`
  - Ek KDV = `(400.000 + 20.000 + 60.000) × %20 = 96.000 TL`
  - **Ek Vergi Toplamı** = `20.000 + 60.000 + 96.000 = 176.000 TL`
  - GK 234/1-b normal 3 kat ceza = `176.000 × 3 = 528.000 TL`
  - GK 234/3 kendiliğinden bildirim indirimi (**%10**): `528.000 × %10 = 52.800 TL`.
- **Tuzak:** B şıkkı (`79.200 TL`) eski **%15** oranıyla hesaplanmıştır.

**S56 — Cevap: D** (240.000 TL)
- **Dayanak:** Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği Değişikliği (R.G. **04.12.2026 / 33450**) & GK md. 234/1-b.
- **Kural:** 04.12.2026 değişikliğiyle, **ileri veri analitiği** yöntemleriyle sonradan kontrol kapsamına seçilen firmalarda denetim başlangıç bildiriminden nihai bilgilendirme yazısının tebliğine kadar geçen süre **GK md. 234 ve 235 bakımından gümrük idaresince tespit sayılır**. Dolayısıyla bu süreçte yapılan bildirimlerde **GK md. 234/3 (%10 kendiliğinden bildirim indirimi) uygulanamaz!**
- **Hesaplama:**
  - Ek GV = `250.000 × %10 = 25.000 TL`
  - Ek KDV = `(250.000 + 25.000) × %20 = 55.000 TL`
  - Vergi Farkı = `25.000 + 55.000 = 80.000 TL`
  - GK 234/1-b İdari Para Cezası (indirimsiz 3 kat) = `80.000 × 3 = 240.000 TL`.

**S57 — Cevap: B** (52.500.000 TL)
- **Dayanak:** GY md. 527/2-a, b, c, ç ve 527/5 (güncel tutarlar: ilk 1.000 m² veya 2.000 m³ için **3.000.000 TL**, sonraki her 1.000 m² veya 2.000 m³ için **1.000.000 TL**, **bir antrepo için** tavan **40.000.000 TL**; 5 ve üzeri antrepoda toplamın **%75'i**).
- **Hesaplama:**
  1. Antrepo (`42.500 m²`): `3M + ceil(41.500 / 1.000) × 1M = 3M + 42M = 45M TL` → **GY 527/2-ç tek antrepo tavanı** uygulanır = **`40.000.000 TL`**.
  2. Antrepo (`8.200 m²`): `3M + ceil(7.200 / 1.000) × 1M = 3M + 8M` = **`11.000.000 TL`**.
  3. Antrepo (`4.700 m²`): `3M + ceil(3.700 / 1.000) × 1M = 3M + 4M` = **`7.000.000 TL`**.
  4. Antrepo (`13.000 m³`): `3M + ceil(11.000 / 2.000) × 1M = 3M + 6M` = **`9.000.000 TL`**.
  5. Antrepo (`950 m²`, saha alanı `500 m²` dikkate alınmaz!): `≤ 1.000 m²` = **`3.000.000 TL`**.
  - 2. fıkra toplamı = `40M + 11M + 7M + 9M + 3M = 70.000.000 TL`.
  - 5 ve üzeri antrepo (GY 527/5 — %25 indirim / %75): `70.000.000 × %75 = 52.500.000 TL`.
- **Tuzak:** A şıkkı (`30.000.000 TL`), 40.000.000 TL tavanını yanlışlıkla 5 antreponun **toplamına** uygulayıp %75 alan klasik not hatasıdır; oysa GY 527/2-ç açıkça *"Bir antrepo için"* der.

**S58 — Cevap: C** (580 Avro)
- **Dayanak:** 2009/15481 s. Karar md. 62/1 (R.G. 07.01.2026 / 33130, yürürlük 06.02.2026).
- **Kural:** Posta/hızlı kargo ile gerçek kişiye sağlık raporu/reçete ile gelen ≤ 1.500 Avro ilaç ve takviye edici gıdalarda AB'den doğrudan gelirse **%30**, diğer ülkelerden gelirse **%60**, ÖTV (IV) sayılı listede yer alırsa ilave **+%20** tek ve maktu vergi alınır.
- **Hesaplama:**
  - 1. Gönderi (AB, ÖTV IV değil): `600 × %30 = 180 Avro`
  - 2. Gönderi (Çin/AB dışı + ÖTV IV): `500 × (%60 + %20) = 500 × %80 = 400 Avro`
  - **Toplam:** `180 + 400 = 580 Avro`.

**S59 — Cevap: E** (89.135 TL)
- **Dayanak:** 4760 s. ÖTVK md. 11–12, ÖTV (III) Sayılı Liste Uygulama Tebliği (III/A/1.2) & **13.12.2026 tarihli 12129 sayılı CB Kararı** (R.G. 33459).
- **Hesaplama:**
  - Toplam hacim: `2.000 kutu × 0,5 litre = 1.000 litre`
  - Nispi ÖTV (`%63`): `120.000 × %63 = 75.600 TL`
  - Asgari Maktu Vergi (AMV = `Alkol Derecesi × AMV Tutarı × Litre`): `5 × 17,8270 × 1.000 = 89.135 TL`
  - Malttan üretilen birada nispi ve asgari maktu karşılaştırılır, **büyük olan** tahsil edilir: `max(75.600, 89.135) = 89.135 TL`.

**S60 — Cevap: A** (1.320 Avro)
- **Dayanak:** İthalat Rejimi Kararı Min–Max Maktulu Nispi Vergi Kuralı: `min(max(Nispi, Min), Max)`.
- **Hesaplama:**
  - **1. Kalem:** Nispi = `6.000 × %15 = 900`, Min = `400 × 1,50 = 600`, Max = `400 × 1,80 = 720` → Nispi > Max → **720 Avro**.
  - **2. Kalem:** Nispi = `2.000 × %10 = 200`, Min = `500 × 0,60 = 300`, Max = `500 × 1,00 = 500` → Nispi < Min → **300 Avro**.
  - **3. Kalem:** Nispi = `3.000 × %10 = 300`, Min = `200 × 1,00 = 200`, Max = `200 × 2,00 = 400` → Min ≤ Nispi ≤ Max → **300 Avro**.
  - **Toplam:** `720 + 300 + 300 = 1.320 Avro`.

**S61 — Cevap: B** (4.800 TL)
- **Dayanak:** 4458 s. GK md. **234/2** (Dahilde İşleme, GKAİR ve Tam Muafiyetli Geçici İthalatta vergi farkının **yarısı**) & maktu EMY kuralı.
- **Hesaplama:**
  - Beyan kıymeti = `500 × 40 = 20.000 TL` → GV = `2.000`, Maktu EMY = `500 × 4 = 2.000`, KDV = `(20.000 + 2.000 + 2.000) × %20 = 4.800` → Beyan toplam vergisi = `8.800 TL`.
  - Gerçek kıymet = `500 × 100 = 50.000 TL` → GV = `5.000`, Maktu EMY = `2.000` *(maktu olduğu için değişmez!)*, KDV = `(50.000 + 5.000 + 2.000) × %20 = 11.400` → Gerçek toplam vergi = `18.400 TL`.
  - Vergi farkı = `18.400 − 8.800 = 9.600 TL`.
  - **GK md. 234/2 Ceza (DİR → yarısı)** = `9.600 ÷ 2 = 4.800 TL`.
- **Tuzak:** A şıkkı (`28.800 TL`) serbest dolaşıma girişteki 3 kat kuralını (234/1-b) DİR'e yanlış uygulamıştır.

**S62 — Cevap: D** (13.363 TL)
- **Dayanak:** GGT (Gümrük İşlemleri) Seri No: 219 (R.G. 10.12.2026 / 33456, yürürlük **01.01.2027**): 2027 yılı GK md. 241/1 baz usulsüzlük cezası **1.909 TL** (2 katı: **3.818 TL**, 4 katı: **7.636 TL**, 6 katı: **11.454 TL**, 8 katı: **15.272 TL**).
- **Hesaplama:**
  1. GK md. 234/4 (genel yönetim kapsamındaki kamu idaresi) → GK 241/1 (**1 kat**) = `1.909 TL`
  2. GK md. 241/3-b (ilişki beyan edilmemesi) → **2 kat** = `3.818 TL`
  3. GK md. 241/4-f (antrepoda izinsiz elleçleme) → **4 kat** = `7.636 TL`
  - **Toplam:** `1.909 + 3.818 + 7.636 = 13.363 TL`.
- **Tuzak:** A şıkkı (`10.458 TL`) 2026 tutarı (`1.494 × 7`), B şıkkı (`8.337 TL`) 2025 tutarı (`1.191 × 7`) ile hesaplanmıştır.

---

**S63 — Cevap: E**
- **Dayanak:** 2007/13033 sayılı BKK md. 1/1, 1/3 ve 1/5.
- **Açıklama:** Kararın **1/3 üncü maddesi** uyarınca, (I) sayılı listenin *"A) Gıda Maddeleri"* bölümünde yer alan ürünlerden **Özel Tüketim Vergisine tabi olanların** tesliminde %1 değil, 1/1-(c) bendindeki **%10** KDV oranı uygulanır. Diğer şıklar Kararın yürürlükteki metnine birebir uygundur.

**S64 — Cevap: A**
- **Dayanak:** 4760 s. ÖTVK md. 1 ve md. 6 (Diplomatik İstisna).
- **Açıklama:** ÖTVK md. 6'daki diplomatik istisna yalnızca Kanuna ekli **(I), (II) ve (III)** sayılı listelerde yer alan mallar için geçerlidir; **(IV) sayılı listede diplomatik istisna yoktur**. Diğer şıklar md. 1/1 ve 1/2 hükümlerini doğru yansıtmaktadır.

**S65 — Cevap: C** (İndirgeme yöntemi)
- **Dayanak:** 5520 s. KVK md. 13/4 & 4458 s. GK md. 25/2-c.
- **Açıklama:** KVK md. 13 (OECD Transfer Fiyatlandırması Rehberi esaslı) yöntemleri: *Karşılaştırılabilir fiyat, Maliyet artı, Yeniden satış fiyatı* (geleneksel) ile *İşleme dayalı net kâr marjı* ve *Kâr bölüşüm* (işleme dayalı kâr) yöntemleridir. **İndirgeme yöntemi** bir transfer fiyatlandırması yöntemi değil, GK md. 25/2-c'de düzenlenen bir **gümrük kıymeti** belirleme yöntemidir.

**S66 — Cevap: D**
- **Dayanak:** DTÖ Ticaretin Kolaylaştırılması Anlaşması (TFA) md. 3.
- **Açıklama:** TFA uyarınca üyelerin **tarife sınıflandırması** ve **eşyanın menşei** konularında ön karar vermeleri zorunludur; buna karşılık **gümrük kıymetinin tespitinde kullanılacak uygun yöntem ve kriterler** konusunda ön karar verilmesi zorunlu olmayıp üyeler bu konuda ön karar vermeleri için **teşvik edilir**.

**S67 — Cevap: B**
- **Dayanak:** 4458 s. GK md. 24/2 & Gümrük Yönetmeliği Ek-8 Yorum Notları.
- **Açıklama:** GY Ek-8 Yorum Notlarına göre, alıcı ile satıcı arasında ilişki bulunan **her durumda satış koşullarının incelenmesi gerekmez**; idarenin fiyatın ilişkiden etkilendiğine dair şüphesi yoksa ek bilgi istenmeksizin satış bedeli kabul edilir.

**S68 — Cevap: A**
- **Dayanak:** Gümrük Yönetmeliği md. 53/1, 53/5, 53/6 ve 53/7.
- **Açıklama:** GY md. 53/5 uyarınca beyannamenin tescili anında mevcudiyeti bilinemeyen kıymet/KDV matrah unsurları için en geç muhasebe kayıtlarına intikal ettirildiği ayı takip eden ayın **26 ncı günü akşamına kadar** beyanda bulunulur. Süresi içinde tamamlayıcı beyan verilmemesi hâlinde 6183 sayılı Kanun gecikme zammı oranında **gecikme faizi** ve GK 241/1 cezası uygulanır (B yanlış); konsinye çabuk bozulabilir eşya 53/1-a kapsamındadır (C yanlış); istisnai kıymet GK 24 kapsamındaki satış bedeli yönteminde uygulanır (D yanlış).

**S69 — Cevap: E**
- **Dayanak:** 88/12944 s. KKDF Kararı md. 4/12, 2004/7668 s. Karar, CBK 12027 (R.G. 27.11.2026 / 33443) & CBK 11205 (Nisan 2026).
- **Açıklama:** Takas ödeme şekliyle yapılan ithalatta KKDF kesintisi doğmaması için takas işleminin ilk ithalat ya da ihracat beyannamesinin tescil tarihinden itibaren **2 yıl** değil **1 yıl** içinde tamamlanması gerekir. A, B, C ve D şıkları yürürlükteki güncel KKDF kurallarına uygundur.

**S70 — Cevap: C** (Gümrük Müdürlüğü – Bölge Müdürlüğü – Bakanlık)
- **Dayanak:** GY md. 500/1 & GGT (Gümrük İşlemleri) Seri No: 219 (R.G. 10.12.2026 / 33456, yürürlük **01.01.2027**).
- **Açıklama:** 01.01.2027 itibarıyla geri verme/kaldırma yetki sınırları:
  - **6.046.000 TL'ye kadar** → **Gümrük Müdürlüğü** (`5.800.000 TL` bu sınırdadır — 2026 sınırı 4.730.000 TL ile karıştırılmamalıdır!)
  - **60.587.000 TL'ye kadar** → **Gümrük ve Dış Ticaret Bölge Müdürlüğü** (`55.000.000 TL` bu sınırdadır — 2026 sınırı 47.397.000 TL ile karıştırılmamalıdır!)
  - **60.587.000 TL'nin üstü** → **Ticaret Bakanlığı** (`62.000.000 TL`).

**S71 — Cevap: A**
- **Dayanak:** 2009/15481 s. Karar md. 122 & GGT (Gümrük İşlemleri) Seri No: 219 (R.G. 10.12.2026 / 33456, yürürlük **01.01.2027**).
- **Açıklama:** 2026 yılı %27,83 yeniden değerleme oranıyla (VUK 599) 01.01.2027'den itibaren fazla çalışma ücretleri saat başı ihracat **176 TL**, diğer **415 TL**; Türk plakalı kamyon başı ihracat **415 TL**, diğer **651 TL** olmuştur. (B şıkkı 2026 tutarlarıdır.)

**S72 — Cevap: D** (I, II ve III)
- **Dayanak:** CB Kararı 12028 & Tahsilat Genel Tebliği Seri: C Sıra No: 10 (R.G. **27.11.2026 / 33443**), 6183 s.K. md. 48 & 51, GGT (Tahsilat İşlemleri) Seri No: 2.
- **Açıklama:** 27.11.2026 itibarıyla aylık gecikme zammı **%3,2** (önceki %3,7), yıllık tecil faizi **%29** (önceki %39) olarak uygulanmaktadır (I ve II doğru). 6183 s.K. md. 51/3 uyarınca gümrük idarelerince kesilen idari para cezalarına gecikme zammı uygulanmaz (III doğru). Tecil için borçlunun **yazılı talebi şarttır**; idare re'sen tecil yapamaz (IV yanlış).

**S73 — Cevap: B**
- **Dayanak:** 4458 s. GK md. 216 & Anayasa Mahkemesinin **22.07.2025 tarihli (E. 2023/165, K. 2025/165)** kararı.
- **Açıklama:** GK md. 216/1, AYM'nin 22.07.2025 tarihli kararıyla iptal edilmiştir. Yürürlükte kalan **216/2 nci fıkra** uyarınca geri verme kararının tebliğ edildiği tarihten itibaren **dört ay** içerisinde idarece kararın uygulanmaması hâlinde, **ilgilinin talebi üzerine** tebliğ tarihinden ödeme tarihine kadar geçen süre için **kanuni faiz** oranında faiz ödenir.

**S74 — Cevap: E**
- **Dayanak:** 4458 s. GK md. 197/1–3 ve md. 198/1–2.
- **Açıklama:** GK md. **197/3** uyarınca, yükümlü tarafından gümrük beyannamesinde gösterilen vergi tutarı ile gümrük idaresince hesaplanan vergi tutarının eşit olması hâlinde **gümrük idarelerinin eşyayı teslim etmesi, gümrük vergilerinin yükümlüye tebliği yerine geçer**.

**S75 — Cevap: A**
- **Dayanak:** 4458 s. GK md. 214 & 2009/15481 s. Karar md. 117–120.
- **Açıklama:** Ticari risk niteliğindeki *"eşyanın Kararda belirtilen nedenler dışında satılamamış olması"* geri verme veya kaldırma hallerinden biri değildir. B, C, D ve E şıkları Kararda açıkça sayılan özel geri verme/kaldırma hâlleridir.

**S76 — Cevap: C**
- **Dayanak:** 4458 s. GK md. 242 ve md. **244/6**.
- **Açıklama:** GK md. **244/6** uyarınca, üzerinde uzlaşılan idari para cezaları hakkında 5326 sayılı Kabahatler Kanununun 17 nci maddesi uyarınca **ayrıca %25 peşin ödeme indiriminden yararlanılamaz**.

---

**S77 — Cevap: D**
- **Dayanak:** Gümrük Yönetmeliği md. 171/1 (a, b, ç, e, f bentleri).
- **Açıklama:** Canlı hayvanlar, silinmez işaretli ambalajlar, organ nakli için doktorlara gerekli mesleki teçhizat, gemi adamlarının ihtiyaç malzemesi ve paletler GY md. 171/1 kapsamında sözlü beyan edilir. Ticari kiralama kapsamında şantiyede kullanılacak hafriyat iş makineleri sözlü beyana tabi değildir (normal yazılı beyan ve kısmi muafiyet rejimine tabidir).

**S78 — Cevap: B**
- **Dayanak:** 3350 s. İthalat Rejimi Kararı (md. 7, 9/1, 10/1) & 3351 s. İGV Kararı.
- **Açıklama:** 3351 sayılı İthalatta İlave Gümrük Vergisi Uygulanmasına İlişkin Kararın uygulanmasında eşyanın menşeinin doğru beyan edilmesinden **ithalatçı sorumludur**. Diğer şıklar 3350 ve 3351 sayılı Kararların yürürlükteki hükümleridir.

**S79 — Cevap: E** (I, II ve III)
- **Dayanak:** Gümrük Yönetmeliği md. 424/1 ve 424/2 (a, b, c bentleri).
- **Açıklama:** Gümrük Statü Belgesi (Ek-69), ilgilinin talebi üzerine gümrük idaresince düzenlenir (I doğru); Türkiye Gümrük Bölgesinin başka bir yerinden serbest bölgelere ihracat beyannamesiyle gönderilen eşya için giriş aşamasında (II doğru) ve serbest bölge işlem formuyla transit olarak giriş yapan AB/üçüncü ülke menşeli eşya için giriş aşamasında (III doğru) düzenlenebilir.

**S80 — Cevap: A**
- **Dayanak:** 2 Seri No.lu Gümrük Genel Tebliği (Mahrece İade) md. 2–5 & GK md. 46, 64/1, 70/2.
- **Açıklama:** Giriş beyannamesi tescil edilmiş ancak henüz serbest dolaşıma girmemiş eşyanın mahrece iadesinde kullanılmamış olduğunun tevsiki için **TSO veya Sanayi Odası ekspertiz raporu aranmaz** (A doğru; bu rapor serbest dolaşıma girmiş eşyada aranır). Antrepoya alınmış eşya kusurlu olmasa da herhangi bir nedenle geri gönderilebilir (B yanlış) ve süresi **30 gündür** (C yanlış). GK md. 46 süreleri denizyolunda **45 gün**, diğer yollarda **20 gündür** (D yanlış); GK 64/1 iptal gerekçesi kanıtlayıcı belge ile tevsik edilir (E yanlış).

**S81 — Cevap: C**
- **Dayanak:** 4458 s. GK md. 123–124 (GKAİR) ve md. **136/a** (HİR).
- **Açıklama:** GK md. **136/a** uyarınca; ihracı, ödenmiş ithalat vergilerinin geri verilmesine veya teminata bağlanmış ithalat vergilerinin kaldırılmasına yol açan serbest dolaşımdaki eşyaya **hariçte işleme rejimi uygulanmaz**.

---

**S82 — Cevap: B**
- **Dayanak:** TGTC Genel Yorum Kuralları — Kural 1 ve Kural 6 Açıklama Notları.
- **Açıklama:** Kural 6 uyarınca bir pozisyonun alt pozisyonlarında sınıflandırma yapılırken **sadece aynı seviyedeki alt pozisyonlar** (tek tireli [-] kendi arasında, iki tireli [--] kendi arasında) mukayese edilebilir; tek tireli bir alt pozisyon ile farklı daldaki iki tireli alt pozisyon doğrudan kıyaslanamaz.

**S83 — Cevap: D**
- **Dayanak:** TGTC Genel Yorum Kuralları — Kural 2(a) Açıklama Notları (II), (III), (VII), (IX).
- **Açıklama:** Kural 2(a) Açıklama Notları (III) ve (IX) uyarınca, bu kural **I ila VI ncı Bölümlere** (canlı hayvanlar, bitkisel ürünler, yağlar, gıda, mineral maddeler ve kimya sanayii) ait pozisyonların kapsamı açısından **normal olarak uygulanmaz**.

**S84 — Cevap: C**
- **Dayanak:** TGTC Genel Yorum Kuralları — Kural 3(b) Açıklama Notu (X).
- **Açıklama:** Kural 3(b) Açıklama Notu (X)'te açıkça örneklendiği üzere; bir adet cam kavanoz içindeki hazır kahve (21.01) ile birlikte karton kutu içinde perakende satışa sunulan seramik fincan ve tabağı (69.12) **takım oluşturmaz**; her bir eşya kendi uygun pozisyonunda ayrı ayrı sınıflandırılır. (A: 19.02, B: 85.10, D: 90.17, E: 16.02 takım örnekleridir.)

**S85 — Cevap: E**
- **Dayanak:** TGTC Genel Yorum Kuralları — Kural 5(a) ve 5(b) Açıklama Notları (II)–(IV).
- **Açıklama:** Kural 5(b) uyarınca, tekrar kullanıma elverişli olduğu açıkça belli olan ambalaj kapları (sıkıştırılmış veya sıvılaştırılmış gazlar için çelik gaz tüpleri/metal variller gibi) içindeki eşya ile birlikte değil, **kendi pozisyonunda ayrı olarak** sınıflandırılır. A, B, C ve D şıkları Kural 5(a) kapsamında birlikte sınıflandırılan mahfaza örnekleridir.

**S86 — Cevap: A** (Canlı katırlar ve bardolar)
- **Dayanak:** TGTC Fasıl 01 Notu ve 01.01 Pozisyon Açıklaması.
- **Açıklama:** Canlı atlar, eşekler, **katırlar ve bardolar** `01.01` pozisyonunda (01. Fasıl) yer alır. Fasıl 01 Notu gereği 03.01/03.06/03.07/03.08 kapsamı balık ve kabuklular (B, E), 30.02 mikroorganizma kültürleri (C) ve 95.08 sirk hayvanları (D) 01. Fasıl **haricindedir**.

**S87 — Cevap: D** (%20'den fazla – 250 gramı geçmeyen)
- **Dayanak:** TGTC Fasıl 16 Not 2 ve Altpozisyon Notu 1.
- **Açıklama:** Fasıl 16 Not 2 uyarınca gıda müstahzarları ağırlık itibarıyla **%20'den fazla** sosis, et, sakatat, kan, böcek, balık veya su omurgasızları içermeleri şartıyla 16. Fasıla girer. Altpozisyon Notu 1'e göre 1602.10 "homojenize müstahzarlar" için perakende kap net ağırlığı **250 gramı geçmemelidir**.

**S88 — Cevap: B**
- **Dayanak:** TGTC Fasıl 22 Not 1, Not 2, Not 3 ve Altpozisyon Notu 1.
- **Açıklama:** Fasıl 22 Not 1 uyarınca **deniz suyu (25.01)** ile **damıtılmış veya iletkenliği olan saf sular (28.53)** 22. Fasıla **dahil değildir**. A (%0,5), C (20°C), D (3 bar) ve E (%10 asetik asit → 29.15) şıkları Fasıl 22 Notlarına birebir uygundur.

**S89 — Cevap: E**
- **Dayanak:** TGTC Fasıl 30 Not 1 ve Not 4 (a, g, k bentleri).
- **Açıklama:** Fasıl 30 Not 4 uyarınca cerrahi dikişler için **steril katgütler**, **ilk yardım kutuları** ve **raf ömrünün bitmesi nedeniyle esasen tasarlandığı amaçla kullanılamaz hâle gelen eczacılık ürünleri** `30.06` pozisyonunda sınıflandırılır. A (24.04), B (34.07), C (33.03–33.07) ve D (Bölüm IV) Fasıl 30 Not 1 gereği 30. Fasıl haricindedir.

**S90 — Cevap: C**
- **Dayanak:** TGTC Fasıl 42 Not 1 ve Not 3(A).
- **Açıklama:** Fasıl 42 Not 3(A) uyarınca, **plastik madde yapraklarından yapılmış saplı çantalar (uzun süre kullanılmak üzere yapılmamış)** 42.02 pozisyonu haricindedir ve **39.23** pozisyonunda sınıflandırılır. Fasıl 42 Not 1 uyarınca "deri" tabiri güderi (kombine deri dâhil), rugan ve metalize deriyi de kapsar.

**S91 — Cevap: A**
- **Dayanak:** TGTC Fasıl 49 Not 1, Not 3 ve Not 5.
- **Açıklama:** Fasıl 49 **Not 3** uyarınca, sayfa hâlinde olmayıp başka surette birleştirilmiş gazeteler ve periyodik yayınlar ile **tek bir kapak içinde birden fazla gazete ve periyodik yayından meydana gelen takımlar**, reklam malzemesi içersin içermesin **49.01 pozisyonunda** sınıflandırılır. B (reklam katalogları → 49.11, Not 5), C (rölyef harita/küre → 90.23, Not 1/b), D (oyun kâğıtları → Fasıl 95, Not 1/c) ve E (saydam fotoğraflar → Fasıl 37, Not 1/a) 49.01 dışındadır.

**S92 — Cevap: D**
- **Dayanak:** TGTC Fasıl 64 Genel Açıklamaları (A-4, A-10) ve Kapsam Dışı Hükümleri.
- **Açıklama:** Patenleri takılı olmayan buz pateni ayakkabıları ile bir kere kullanılacak şekilde **taban takılmış** atılabilir ayakkabılar **64. Fasılda** yer alır. A (63.09), B (68.12), C (90.21) ve E (patenleri takılı ayakkabılar → 95.06) 64. Fasıl haricindedir.

**S93 — Cevap: B** (Platin alaşımı — Bölüm XIV, Fasıl 71)
- **Dayanak:** TGTC Fasıl 71 Not 5(A), (B), (C).
- **Açıklama:** Fasıl 71 Not 5 gereği kıymetli metal içeren alaşımlarda (amalgam hariç) öncelik sırası **Platin → Altın → Gümüş** şeklindedir: ağırlık itibarıyla **%2 veya daha fazla platin** içeren her alaşım, bünyesinde daha yüksek oranda altın (%3) veya bakır (%94,5) bulunsa dahi **platin alaşımı (Fasıl 71)** sayılır.

**S94 — Cevap: C**
- **Dayanak:** TGTC Bölüm XV Not 2(a), (b), (c).
- **Açıklama:** Bölüm XV Not 2(b) açıkça *"Adi metallerden yaylar ve yay yaprakları, **saat zemberekleri hariç (91.14 pozisyonu)**"* hükmünü içerir; dolayısıyla saat zemberekleri genel kullanıma mahsus aksam ve parça kapsamında **değildir**.

**S95 — Cevap: E**
- **Dayanak:** TGTC Bölüm XVI Not 1(a), Not 2, Not 3, Not 4 ve Not 6(B).
- **Açıklama:** Bölüm XVI **Not 1(a)** uyarınca, 39. Fasıldaki plastik maddelerden veya vulkanize kauçuktan taşıyıcı ya da transmisyon kolanları (**40.10 pozisyonu**) XVI. Bölüme **dahil değildir**. A (Not 2/a), B (Not 3), C (Not 4) ve D (Not 6/B — 85.49) doğrudur.

**S96 — Cevap: B**
- **Dayanak:** TGTC Bölüm XVII Not 4, Not 5 ve Fasıl 87 Not 3, Not 4.
- **Açıklama:** Bölüm XVII **Not 4** uyarınca, aynı zamanda kara taşıtı olarak da kullanılabilecek şekilde özel olarak imal edilmiş **hava taşıtları**, 87. Fasılda değil **88. Fasılın** uygun pozisyonunda sınıflandırılır. (Hem karayolu hem raylı taşıtlar ile hem denizde hem karada kullanılan motorlu taşıtlar ise 87. Fasılda yer alır.)

**S97 — Cevap: D**
- **Dayanak:** TGTC Fasıl 90 Not 1(d, l), Not 3, Not 4 ve Not 5.
- **Açıklama:** Fasıl 90 **Not 3** açıkça *"XVI. Bölümün 3 ve 4 no.lu Not hükümleri bu Fasıla da uygulanır"* hükmünü taşır (D doğru). A (monopod/tripod → 96.20, Not 1/l hariç), B (silah dürbünü/tank periskopu → 90.05 hariç, 90.13, Not 4), C (hem 90.13 hem 90.31 → **90.31**, Not 5) ve E (optik işlenmemiş cam ayna → 70.09, Not 1/d hariç) yanlıştır.

**S98 — Cevap: A**
- **Dayanak:** TGTC Fasıl 97 Not 1(a), Not 4, Not 5(A)-(B), Not 6 ve 97.01 altpozisyonları.
- **Açıklama:** Fasıl 97 **Not 5(B)** uyarınca **97.06 pozisyonu (antikalar), bu Faslın daha önceki pozisyonlarında (97.01–97.05) yer alan eşyalara uygulanmaz**. Dolayısıyla eskiliği 100 yılı aşan tamamen elle yapılmış bir yağlıboya tablo `97.06` yerine `97.01` (`9701.21` — 100 yaşını geçen yağlıboya resimler) pozisyonunda sınıflandırılır.

**S99 — Cevap: C** (Seyahat eşyası ve deriden el çantaları)
- **Dayanak:** TGTC 21 Bölümlük Genel Yapı.
- **Açıklama:** Ayakkabılar (**Fasıl 64**), başlıklar (**Fasıl 65**), şemsiyeler/bastonlar (**Fasıl 66**) ile yapma çiçekler ve insan saçından eşya (**Fasıl 67**) **XII. Bölümde** yer alır. Buna karşılık seyahat eşyası ve deriden el çantaları (**Fasıl 42**) **VIII. Bölümde** sınıflandırılır.

**S100 — Cevap: E** (II – III – I – V – IV)
- **Dayanak:** TGTC Fasıl Sıralaması.
- **Açıklama:**
  - **II.** Kauçuk ve kauçuktan eşya → **Fasıl 40** (Bölüm VII)
  - **III.** Halılar ve diğer dokumaya elverişli yer kaplamaları → **Fasıl 57** (Bölüm XI)
  - **I.** Seramik mamulleri → **Fasıl 69** (Bölüm XIII)
  - **V.** Bakır ve bakırdan eşya → **Fasıl 74** (Bölüm XV)
  - **IV.** Saatler ve bunların aksam ve parçaları → **Fasıl 91** (Bölüm XVIII)
  - Küçükten büyüğe doğru sıralama: **40 < 57 < 69 < 74 < 91 → II – III – I – V – IV**.
