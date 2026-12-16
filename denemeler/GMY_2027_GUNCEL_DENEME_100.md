# 2027 GÜNCEL GÜMRÜK MÜŞAVİR YARDIMCILIĞI (GMY) DENEME SINAVI (100 SORU)

- **Sınav Formatı:** Hacettepe Üniversitesi (YBÖM) GMY Yazılı Sınavı üslubunda **100 soru** (S1–S20 Genel Yetenek / Genel Kültür + S21–S100 Gümrük Mevzuatı), her soru **5 şıklı (A–E)** ve tek kesin doğru cevaplıdır.
- **Mevzuat Güncellik Tarihi:** **16 Aralık 2026** itibarıyla Resmî Gazete'de yayımlanmış tüm 2026 değişiklikleri ve **01.01.2027** yürürlüklü düzenlemeler esas alınmıştır:
  - **10.12.2026 / 33456 R.G. — GGT (Gümrük İşlemleri) Seri No: 219 (Yürürlük 01.01.2027):** GK 241 usulsüzlük cezası **1.909 TL** (2 katı **3.818 TL**, 4 katı **7.636 TL**), GY 500/1 yetki sınırları **6.046.000 TL / 60.587.000 TL**, fazla çalışma **176 / 415 / 651 TL**.
  - **04.12.2026 / 33450 R.G. — Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği değişikliği:** İleri veri analitiği (YZ/makine öğrenmesi), ikincil kontrol, Sonradan Kontrol Komisyonu ve ileri veri analitiğiyle seçilenlerde denetim süresinin GK 234–235 bakımından idarece tespit sayılması.
  - **27.11.2026 / 33443 R.G. — CB Kararı 12028 & Tahsilat C-10:** Aylık gecikme zammı **%3,2**, yıllık tecil faizi **%29**.
  - **27.11.2026 / 33443 R.G. — CB Kararı 12025:** AB-Türkiye Gümrük İşbirliği Komitesi **1/2026 sayılı YYS (AEO) Karşılıklı Tanıma Kararı**.
  - **19.11.2026 — Ticaret Bakanlığı Genelge 2026/12:** Deniz-hava ulaştırmacılığı muafiyetinde 2014/17 mülga, 5 yeni BİLGE kodu (`97DNZ`, `BK97A`, `BK97B`, `BK972`, `97AKS`) ve yolcu hava taşıtında en az **20 koltuk** şartı.
  - **07.01.2026 / 33130 R.G. (Yürürlük 06.02.2026) — 2009/15481 Karar md. 62/1:** 1.500 Avro reçeteli/raporlu ilaç ve takviye edici gıda (AB %30 / diğer %60 / ÖTV IV +%20).
  - **22.08.2025 R.G. — GY 518/2:** Antrepo ödenmiş sermaye (40M / 20M / 10M TL) · **22.07.2025 AYM E.2023/165, K.2025/165:** GK 216/1 iptal kararı · **30.12.2025 R.G.:** Asgari Ücret Tarifesi (%20 indirim, OKSB çıkarıldı) · **18.01.2024 R.G.:** Kaçak Akaryakıt Yönetmeliği (Ticaret ve İçişleri Bakanlıkları, YİKOB).
- **Sayısal Doğrulama:** S6–S10 matematik soruları ile gümrük mevzuatındaki tüm sayısal hesaplar [`gmy_2027_mat_test.py`](gmy_2027_mat_test.py) ile Python 3.13 ortamında doğrulanmıştır.

---

## KONU DAĞILIM TABLOSU

| Bölüm / Konu Alanı | Soru Aralığı | Soru Sayısı | 2021–2026 GMY Atlası & 2027 Odak |
|---|---|---:|---|
| **Türkçe** | S1–S5 | 5 | Yapı/ek, amaç-neden-koşul, bağlamda anlam, anlatım biçimi, noktalama |
| **Matematik** | S6–S10 | 5 | Saat farkı, üslü işlem, kesir/oran, dikdörtgen çevre-alan, ardışık yüzde |
| **İnkılap Tarihi** | S11–S15 | 5 | I. Dünya Savaşı, Millî Mücadele, Lozan, Atatürk ilkeleri, 1930'lar ekonomi |
| **Anayasa / Vatandaşlık** | S16–S20 | 5 | Temel hak ve ödevler, yasama, yürütme, yargı/Resmî Gazete, YSK |
| **Beyan-Serbest Dolaşım & GK-Genel & FSMH** | S21–S35 | 15 | GK 3/2-a, GK 35/A, GY 76/3, GK 57, GK 70–79, GY 205, **04.12.2026 Sonradan Kontrol** |
| **Gümrük Kıymeti** | S36–S44 | 9 | GK 24–28, GK 30 (TCMB satış), GK 32, GY 43–55, GY 53 istisnai kıymet |
| **Yükümlülük-Teminat-Faiz-Geri Verme** | S45–S53 | 9 | GK 194–198 (%3,2/%29), GK 208, GK 211–214, **GY 500/1 (2027)**, **GK 216/1 AYM**, 2009/15481 md. 117–120 |
| **Cezalar-İtiraz-Uzlaşma** | S54–S62 | 9 | GK 234 (**04.12.2026 istisnası** & 234/4 **1.909 TL**), GK 235–239, **GK 241 (2027)**, GK 242–244, GY Ek-82 |
| **Gümrük Müşavirliği, Temsil & Disiplin** | S63–S69 | 7 | GK 5, GK 225–230, GK Geçici 6, GY 563, YGM (7 yıl), Asgari Ücret (%20, OKSB hariç) |
| **Kaçakçılık (5607 s.K.)** | S70–S75 | 6 | 5607 md. 3, 4, 5, 12, 19–23 ve **18.01.2024 Ticaret-İçişleri** yetkisi |
| **Antrepo & Geçici Depolama** | S76–S81 | 6 | GK 93–107, GY 518 (40M/20M/10M), GY 525 kusurlar, GY 527 götürü teminat, GY 516 plan değişikliği |
| **İhracat-Geri Gelen & Rejim Kodları** | S82–S86 | 5 | GK 150–151, GK 168 (3 yıl), GY 415–417, **GY Ek-14 rejim kodları (1000/1040/1023)** |
| **Geçici İthalat & DİR & HİR-GKAİR** | S87–S92 | 6 | GK 108–115, GK 128–134 (%3/ay), 2009/15481 md. 43, CPD, ticari kiralama (3 yıl), HİR/GKAİR |
| **Muafiyetler, Posta-Kargo & Serbest Bölge** | S93–S97 | 5 | GK 167, **md. 62 (06.02.2026)**, Ek-9 & md. 61, **Genelge 2026/12 (20 koltuk)**, GY 424 & GK 156 |
| **Transit, Menşe, Tarife/BTB & YYS/OKSB** | S98–S100 | 3 | GGT Transit 4 (GRN/LRN/MRN), GGT 149 (TOBB/TESK/TİM) & GY 34, GK 9 BTB, **AB 1/2026 YYS** & OKSB |
| **TOPLAM** | **S1–S100** | **100** | **20 GY/GK + 80 Gümrük Mevzuatı · 20A/20B/20C/20D/20E · %37 Olumsuz Kök** |

---

## BÖLÜM I: GENEL YETENEK VE GENEL KÜLTÜR (S1–S20)

### S1
Aşağıdaki cümlelerde geçen altı çizili sözcüklerden hangisi **yapım eki almamıştır**?

A) Limandaki **gözcü** kulesi fırtına nedeniyle geçici olarak kapatıldı.
B) Eski **evlerimizden** geriye yalnızca birkaç sararmış fotoğraf kaldı.
C) Uzun süren **çizim** aşamasından sonra projenin maketi tamamlandı.
D) Yeni alınan cihaz, belgelerin **doğruluk** denetimini saniyeler içinde yapıyor.
E) Yaz aylarında bu yaylanın **tuzlu** rüzgârı insanı hemen serinletiyor.

### S2
Aşağıdaki cümlelerin hangisinde **amaç-sonuç** ilişkisi vardır?

A) Sıcaklıklar mevsim normallerinin üzerine çıktığından barajlardaki su seviyesi azaldı.
B) Raporları bu akşama kadar teslim ederseniz yarın sabah incelemeye başlayabiliriz.
C) Yıllardır görüşemediği çocukluk arkadaşını yolda görünce şaşkınlıktan donakaldı.
D) Yeni mevzuat değişikliklerini eksiksiz öğrenmek maksadıyla hafta sonu seminere katıldı.
E) Gece boyunca etkili olan yoğun sis yüzünden limandaki yükleme işlemleri aksadı.

### S3
"Gümrük idaresinin son yayımladığı tebliğ, sektörde uzun süredir tartışılan belirsizliğe son **verdi**."

Bu cümledeki **"verdi"** sözcüğünün anlamca karşılığı aşağıdakilerden hangisidir?

A) Sona erdirmek, ortadan kaldırmak
B) Bir kimseye mal veya para teslim etmek
C) Kendini bir işe veya düşünceye adamak
D) Bir ürün veya verim ortaya koymak
E) Bir yön veya biçim kazandırmak

### S4
"Buzul göllerinin suları güneş ışığıyla birleştiğinde turkuazdan laciverde uzanan onlarca ton oluşturur. Kıyıdaki keskin kayalıkların arasına sıkışmış yosunlar nemli bir koku yayarken, yükseklerdeki karlı doruklar rüzgârın savurduğu ince bulutlarla örtülür. Vadi boyunca sıralanan çam ağaçlarının koyu yeşili bu berrak manzaraya derinlik katar."

Bu parçada ağır basan **anlatım biçimi** aşağıdakilerden hangisidir?

A) Tartışma
B) Öyküleme
C) Tanık gösterme
D) Açıklama
E) Betimleme

### S5
Aşağıdaki cümlelerin hangisinde **noktalı virgül (;)** diğerlerinden **farklı bir görevde** kullanılmıştır?

A) Çiftçi tarlaya buğday, arpa, yulaf; bahçeye domates, biber, patlıcan ekti.
B) Avrupa'dan Almanya, Fransa, İtalya; Asya'dan Japonya, Güney Kore, Singapur fuara katıldı.
C) At ölür, meydan kalır; yiğit ölür, şan kalır.
D) Kırtasiyeden defter, kalem, silgi; kitapçıdan roman, deneme, sözlük aldım.
E) İlk grupta Ahmet, Kerem, Selim; ikinci grupta Zeynep, Deniz, Ayşe yarışacak.

### S6
Bir gümrük antreposuna 14 Mayıs 2027 günü saat **09.45**'te giriş yapan bir TIR, yükleme işlemlerini tamamlayarak aynı gün saat **16.20**'de antrepodan çıkış yapmıştır.

Bu TIR antrepoda toplam kaç saat kaç dakika kalmıştır?

A) 5 saat 35 dakika
B) 6 saat 25 dakika
C) 6 saat 35 dakika
D) 6 saat 45 dakika
E) 7 saat 35 dakika

### S7
$$2^5 + 3^3 - 4^2 + 5^0$$

işleminin sonucu kaçtır?

A) 43
B) 44
C) 45
D) 48
E) 59

### S8
Bir lojistik deposundaki **360** kolinin $\frac{1}{4}$'ü elektronik, $\frac{1}{3}$'ü tekstil, $\frac{1}{6}$'sı kırtasiye, kalanı ise kozmetik ürünlerinden oluşmaktadır.

Buna göre bu depoda **kaç koli kozmetik ürünü** vardır?

A) 60
B) 75
C) 80
D) 90
E) 120

### S9
Uzun kenarı kısa kenarının **3 katı** olan dikdörtgen şeklindeki bir geçici depolama sahasının çevresi **96 metre**dir.

Bu sahanın alanı kaç metrekaredir?

A) 288
B) 324
C) 360
D) 396
E) 432

### S10
Etiket fiyatı **2.500 TL** olan bir ürüne sezon sonunda önce **%20** indirim yapılmış, ardından indirimli fiyat üzerinden **%10** ek indirim daha uygulanmıştır.

Bu ürünün son satış fiyatı kaç TL'dir?

A) 1.800
B) 1.750
C) 1.850
D) 1.900
E) 1.950

### S11
I. Dünya Savaşı'nda Osmanlı Devleti'nin İngiliz birliklerini kuşatarak **Kut'ül Amare Zaferi**'ni kazandığı cephe aşağıdakilerden hangisidir?

A) Kafkas Cephesi
B) Kanal Cephesi
C) Hicaz-Yemen Cephesi
D) Irak Cephesi
E) Suriye-Filistin Cephesi

### S12
Millî Mücadele döneminde **"Manda ve himaye kabul olunamaz."** ilkesi ilk kez hangi kongrede karara bağlanmıştır?

A) Erzurum Kongresi
B) Sivas Kongresi
C) Balıkesir Kongresi
D) Alaşehir Kongresi
E) Pozantı Kongresi

### S13
24 Temmuz 1923 tarihli **Lozan Barış Antlaşması** ile aşağıdakilerden hangisi Türkiye'nin tam bağımsızlık anlayışına uygun biçimde **kesin olarak kaldırılmıştır**?

A) Boğazlar Komisyonu
B) Fener Rum Patrikhanesi
C) Kapitülasyonlar
D) Hatay'daki Fransız mandası
E) Musul üzerindeki İngiliz mandası

### S14
Aşağıdakilerden hangisi **Atatürk'ün laiklik ilkesi** doğrultusunda gerçekleştirilen inkılaplar arasında **yer almaz**?

A) Halifeliğin kaldırılması
B) Türk Tarih Kurumunun kurulması
C) Şeriye ve Evkaf Vekâletinin kaldırılması
D) Tekke, zaviye ve türbelerin kapatılması
E) 1924 Anayasası'ndan "Devletin dini İslam'dır." ibaresinin çıkarılması

### S15
1930'lu yıllarda Türkiye'de devletçilik politikası kapsamında hazırlanan **Birinci Beş Yıllık Sanayi Planı**'nın (1934) uygulanmasında tekstil ve imalat sanayii yatırımlarını üstlenmek üzere 1933 yılında kurulan kuruluş aşağıdakilerden hangisidir?

A) Türkiye İş Bankası
B) Ziraat Bankası
C) Sanayi ve Maadin Bankası
D) Türkiye Emlak ve Eytam Bankası
E) Sümerbank

### S16
1982 Anayasası'na göre aşağıdakilerden hangisi **"Siyasi Haklar ve Ödevler"** bölümünde **yer almaz**?

A) Seçme, seçilme ve siyasi faaliyette bulunma hakları
B) Vatan hizmeti
C) Mülkiyet hakkı
D) Vergi ödevi
E) Dilekçe, bilgi edinme ve kamu denetçisine başvurma hakkı

### S17
1982 Anayasası'na göre, Cumhurbaşkanı tarafından bir kez daha görüşülmek üzere Türkiye Büyük Millet Meclisine geri gönderilen kanunu TBMM **değiştirmeden** kabul etmek isterse hangi çoğunlukla kabul etmesi gerekir?

A) Toplantıya katılanların salt çoğunluğu
B) Üye tamsayısının beşte üçü
C) Üye tamsayısının üçte ikisi
D) Toplantıya katılanların üçte ikisi
E) Üye tamsayısının salt çoğunluğu

### S18
1982 Anayasası'na göre **Cumhurbaşkanlığı kararnameleri** hakkında aşağıdakilerden hangisi **söylenemez**?

A) Temel haklar, kişi hakları ve ödevleri olağan dönem Cumhurbaşkanlığı kararnamesiyle düzenlenebilir.
B) Anayasada münhasıran kanunla düzenlenmesi öngörülen konularda Cumhurbaşkanlığı kararnamesi çıkarılamaz.
C) Kanunda açıkça düzenlenen konularda Cumhurbaşkanlığı kararnamesi çıkarılamaz.
D) Cumhurbaşkanlığı kararnamesi ile kanunlarda farklı hükümler bulunması hâlinde kanun hükümleri uygulanır.
E) Türkiye Büyük Millet Meclisinin aynı konuda kanun çıkarması durumunda Cumhurbaşkanlığı kararnamesi hükümsüz hâle gelir.

### S19
1982 Anayasası'na göre **Anayasa Mahkemesi** kaç üyeden oluşur ve üyeler kaç yıl için seçilir?

A) 11 üye – 8 yıl
B) 12 üye – 10 yıl
C) 15 üye – 10 yıl
D) 15 üye – 12 yıl
E) 17 üye – 12 yıl

### S20
1982 Anayasası'na göre **Yüksek Seçim Kurulu (YSK)** ile ilgili aşağıdaki ifadelerden hangisi doğrudur?

A) Altı asıl ve üç yedek üyeden oluşur.
B) Yedi asıl ve dört yedek üyeden oluşur; kararları kesin olup aleyhine başka bir mercie başvurulamaz.
C) Üyelerinin tamamı Cumhurbaşkanı tarafından atanır.
D) YSK kararlarına karşı on beş gün içinde Danıştaya itiraz edilebilir.
E) Üyelerinin yarısı TBMM, yarısı Anayasa Mahkemesi tarafından seçilir.

---

## BÖLÜM II: GÜMRÜK MEVZUATI (S21–S100)

### S21
4458 sayılı Gümrük Kanununun 3 üncü maddesinin (2/a) bendi uyarınca aşağıdakilerden hangisi **"gümrük idaresi"** kapsamında **sayılmaz**?

A) Gümrük müdürlükleri
B) Gümrükler Genel Müdürlüğü
C) Tasfiye işletme müdürlükleri
D) Gümrük ve dış ticaret bölge müdürlükleri
E) Gümrük saymanlık müdürlükleri

### S22
4458 sayılı Gümrük Kanununun 3 üncü maddesine göre, **"eşyanın Türkiye Gümrük Bölgesinde serbest dolaşıma girmiş olup olmadığı yönünden durumunu"** ifade eden kavram aşağıdakilerden hangisidir?

A) Gümrük gözetimi
B) Gümrük statüsü
C) Gümrük rejimi
D) Gümrük denetimi
E) Gümrükçe onaylanmış işlem veya kullanım

### S23
4458 sayılı Gümrük Kanununun **35/A maddesi** uyarınca **özet beyan** hakkında aşağıdakilerden hangisi doğrudur?

A) Türkiye Gümrük Bölgesinin karasuları veya hava sahasından gümrük bölgesi içinde durmaksızın geçen taşıt araçları ile taşınan eşya için özet beyan verilmez.
B) Özet beyan her hâlükârda eşyanın Türkiye Gümrük Bölgesine getirilmesinden ve boşaltılmasından sonra verilir.
C) Özet beyan yalnızca kâğıt ortamında düzenlenebilir; veri işleme tekniği kullanılamaz.
D) Özet beyan hiçbir koşulda giriş gümrük idaresinden başka bir gümrük idaresine verilemez.
E) Yükümlünün bilgisayar sistemindeki özet beyan bilgilerine erişilebilse dahi özet beyan yerine bildirimde bulunulması kabul edilemez.

### S24
4458 sayılı Gümrük Kanununun 46 ncı maddesi ve Gümrük Yönetmeliğinin **76 ncı maddesi** uyarınca, gümrüğe sunulan eşyaya gümrükçe onaylanmış bir işlem veya kullanım belirlenmesine ilişkin süreler hakkında aşağıdakilerden hangisi **söylenemez**?

A) Denizyolu ile gelen eşya için özet beyanın verildiği tarihten itibaren kırk beş gün içinde işlem veya kullanım belirlenir.
B) Diğer yollarla gelen eşya için özet beyanın verildiği tarihten itibaren yirmi gün içinde işlem veya kullanım belirlenir.
C) Eşyanın adli veya idari takibata konu olması hâlinde bu takibat nedeniyle geçen süreler kanuni sürelerin hesabında göz önünde bulundurulmaz.
D) Elli günü aşan süre uzatım taleplerinde gerekçe belirtilmesi şart olup bir ayı aşan ancak elli günü geçmeyen taleplerde gerekçe aranmaz.
E) Kayıtlı posta (taahhütlü veya APS) ya da kayıtlı kargo ile yapılan süre uzatım başvurularında dilekçenin postaya veya kargoya verildiği tarih esas alınır.

### S25
4458 sayılı Gümrük Kanununun **57 nci maddesi** uyarınca, gümrük idaresine henüz hak sahibi tarafından bir talepte bulunulmadığı durumda, eşyanın fikri ve sınaî mülkiyet haklarını ihlal ettiğine dair açık deliller olması hâlinde gümrük idaresi eşyayı **resen** hangi süreyle alıkoyabilir veya gümrük işlemlerini durdurabilir?

A) Bir iş günü
B) İki iş günü
C) Üç iş günü
D) Beş iş günü
E) On iş günü

### S26
4458 sayılı Gümrük Kanununun **57 nci maddesi** (Fikri ve Sınaî Hakların Korunması) hakkında aşağıdaki ifadelerden hangisi **yanlıştır**?

A) Yolcuların kendi kullanımlarına mahsus kişisel eşya ile ticari mahiyette olmayan ve muafiyet sınırları içinde kalan hediyelik eşya için de 57 nci madde hükümleri uygulanır.
B) Durdurma veya alıkoyma kararının hak sahibine tebliğinden itibaren çabuk bozulabilir eşya için üç iş günü, diğer eşya için on iş günü içinde mahkemeden ihtiyati tedbir kararı getirilmezse eşya hakkında beyan sahibinin talebi doğrultusunda işlem yapılır.
C) Hak sahibinin izniyle üretilmiş ancak hak sahibinin rızası dışında bir gümrük işlemine tabi tutulan eşya (paralel ithalat) 57 nci madde kapsamı dışındadır.
D) Gümrük işlemlerinin durdurulduğu veya alıkonulduğu eşyanın mahkemece ihlal tespitine gerek olmaksızın kolaylaştırılmış imha kapsamında gümrük kontrolü altında imhasına izin verilebilir.
E) Fikri ve sınaî hakları ihlal ettiği mahkeme kararıyla kesinleşen eşya, markasızlaştırılarak veya asli nitelikleri değiştirilerek tasfiye edilebilir.

### S27
4458 sayılı Gümrük Kanununun **70 ve 71 inci maddeleri** uyarınca gümrük beyannamesinin tescili ve şekli ile ilgili aşağıdaki ifadelerden hangisi doğrudur?

A) Yazılı beyannameler mutlaka beyan sahibinin el yazısıyla doldurulur; bilgisayarla hazırlanmış beyannameler kabul edilmez.
B) Beyanname tescil edildikten sonra eşyanın gümrüğe sunulmuş olması şartı aranmaz.
C) Veri işleme tekniği yoluyla yapılan beyanlarda beyannameye eklenmesi gereken belgeler gümrük idaresine hiçbir zaman ibraz edilmez ve saklanmaz.
D) Beyannamenin tescili için eşyanın gümrüğe sunulmuş olması ve beyannamenin 60 ıncı madde şartlarına uygun olması gerekir.
E) Gümrük beyannamesinin tescil edilmesi, eşyanın otomatik olarak serbest dolaşıma girdiği anlamına gelir.

### S28
4458 sayılı Gümrük Kanununun **73 üncü maddesi** uyarınca, gümrük idareleri aşağıda belirtilen durumlardan hangisi gerçekleştiğinde beyan sahibinin talebi üzerine beyannamede **düzeltme yapılmasına izin verebilir**; diğer bir ifadeyle aşağıdakilerden hangisi düzeltme yasağı kapsamındaki hallerden **değildir**?

A) Beyan sahibine eşyanın muayene edileceğinin bildirilmesi
B) Beyan edilen bilgilerin yanlış olduğunun gümrük idaresince tespit edilmesi
C) Eşyanın beyan sahibine teslim edilmiş olması
D) Yukarıdaki yasaklardan birinin varlığı hâlinde dahi düzeltme ile beyanname kapsamı eşya dışında başka bir eşyanın kapsama alınması talebi
E) Tescil edilen beyannamede eşyanın muayene edileceği henüz bildirilmemiş, bilgilerin yanlışlığı idarece tespit edilmemiş ve eşya teslim edilmemiş olması hâlinde beyan sahibince aynı eşyaya ilişkin düzeltme talebinde bulunulması

### S29
4458 sayılı Gümrük Kanununun **74 üncü maddesinin ikinci fıkrası** ve ilgili mevzuat uyarınca eşyanın Türkiye Gümrük Bölgesine getirilmeden serbest dolaşıma girişi (gemi ve hava taşıtları dâhil) hakkında aşağıdakilerden hangisi doğrudur?

A) Eşyanın Türkiye Gümrük Bölgesine getirilmeden serbest dolaşıma girişine ilişkin usul ve esasları belirlemeye Gümrükler Genel Müdürlüğü yetkilidir.
B) Eşyanın Türkiye Gümrük Bölgesine getirilmeden serbest dolaşıma girişine ilişkin usul ve esasları belirlemeye Cumhurbaşkanı yetkilidir; hava taşıtlarında Sivil Havacılık Genel Müdürlüğünce düzenlenen Teknik Uygunluk Belgesi aranır.
C) Hava taşıtlarının Türkiye Gümrük Bölgesine getirilmeden serbest dolaşıma girişinde Ulaştırma ve Altyapı Bakanlığının uygun görüşü aranmaz.
D) Serbest dolaşıma girişte ticaret politikası önlemleri uygulanmaksızın yalnızca gümrük vergisinin ödenmesi yeterlidir.
E) Gemi ve hava taşıtları hiçbir koşulda Türkiye Gümrük Bölgesine getirilmeden serbest dolaşıma sokulamaz.

### S30
Bir ithalat işleminde takvim şu şekildedir:
- Giriş özet beyanı tescili: **04.03.2027**
- Geçici depolama yerine alınma: **06.03.2027**
- Serbest dolaşıma giriş beyannamesinin tescili: **11.03.2027**
- Fiziki muayene ve laboratuvar tahlili: **13.03.2027**
- Vergilerin ödenmesi ve eşyanın teslimi: **15.03.2027**

Gümrük Yönetmeliğinin **205 inci maddesi** uyarınca ticaret politikası önlemleri, ilave gümrük vergisi ve diğer mali yükümlülüklerin uygulanmasında kural olarak hangi tarih esas alınır?

A) 04.03.2027
B) 06.03.2027
C) 11.03.2027
D) 13.03.2027
E) 15.03.2027

### S31
4458 sayılı Gümrük Kanununun **77 nci maddesi** uyarınca, nihai kullanımı nedeniyle indirimli veya sıfır vergi oranı uygulanarak serbest dolaşıma girmiş eşyanın gümrük gözetimi aşağıdakilerden hangisi ile **sona ermez**?

A) İndirimli veya sıfır vergi oranı uygulamasına ilişkin koşulların devam etmesi
B) Eşyanın öngörülen nihai kullanım amacına tahsis edilmesi
C) Eşyanın ihraç edilmesi
D) Eşyanın imha edilmesi
E) Eşyanın belirlenmiş amaçlar dışında kullanılmasına izin verilmesi üzerine tahsili gereken vergilerin ödenmesi

### S32
4458 sayılı Gümrük Kanununun **79 uncu maddesi** uyarınca, serbest dolaşıma girmiş eşyanın bu **gümrük statüsünü kaybettiği** hâllerden biri aşağıdakilerden hangisidir?

A) Eşyanın yurt içinde başka bir firmaya satılması
B) Eşyanın Türkiye Gümrük Bölgesi içindeki bir başka ile sevk edilmesi
C) Serbest dolaşıma giriş beyannamesinin iptal edilmesi veya kusurlu olması nedeniyle vergilerinin geri verilerek/kaldırılarak ihraç edilmesi
D) Eşyanın serbest dolaşıma girişinden sonra gümrük kıymetinin sonradan kontrolde incelenmesi
E) Eşyanın yurt içindeki bir fabrikada üretim girdisi olarak kullanılması

### S33
**04.12.2026 tarihli ve 33450 sayılı Resmî Gazete** ile değişik **Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği** uyarınca, *"eşyanın tesliminden sonra gümrük beyannamesi ve ilgili belgelerin Genel Müdürlük ya da bölge müdürlüğü kontrol şubelerince incelenmesi"* hangi kavramla tanımlanmıştır?

A) Yerinde inceleme
B) Ön inceleme
C) Riskli işlem taraması
D) Uzaktan denetim
E) İkincil kontrol

### S34
**04.12.2026 tarihli ve 33450 sayılı Resmî Gazete** ile değişik **Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği** hakkında aşağıdakilerden hangisi **yanlıştır**?

A) İleri veri analitiği; veri madenciliği, yapay zekâ, makine öğrenmesi, büyük veri analizi ve karar destek sistemleri gibi bilgisayar tabanlı teknikleri kapsar.
B) Yıllık sonradan kontrol programları yalnızca Gümrükler Genel Müdürünün onayıyla yürürlüğe girer; komisyon görüşü veya Bakan onayı aranmaz.
C) Sonradan Kontrol Komisyonu, Bakan Yardımcısı başkanlığında yılda en az bir kez toplanır.
D) Riskli kişi veya işlemler Ticaret Araştırmaları ve Risk Değerlendirme Genel Müdürlüğünce ileri veri analitiği teknikleriyle saptanır.
E) Müfettişin yazıyla bildirdiği tespitlere ilişkin ilgilinin görüş bildirme süresi 10 gün olup yazılı talep hâlinde 10 güne kadar ek süre verilebilir.

### S35
4458 sayılı Gümrük Kanununun **13 ve 14 üncü maddeleri** uyarınca belgelerin saklanması ve sürelerin hesaplanması hakkında aşağıdakilerden hangisi doğrudur?

A) İlgili kişiler gümrük kontrolü amacıyla belgeleri düzenlendiği tarihten itibaren üç yıl süre ile saklamak zorundadır.
B) Kanunda belirtilen sürelerin bitim tarihinin resmî tatil gününe rastlaması hâlinde süre tatilden önceki son iş gününde biter.
C) Süre ay olarak belirlenmiş ve sürenin bittiği ayda başladığı güne tekabül eden gün yoksa süre bir sonraki ayın ilk iş gününde biter.
D) Kanuna göre gümrük idaresine posta ile taahhütlü olarak gönderilen yazılı başvurularda, başvurunun postaya verildiği tarih gümrük idaresine verilme tarihi yerine geçer.
E) Kanunda belirtilen süreler, mücbir sebep veya özel bir hüküm bulunmasa dahi yükümlünün tek taraflı bildirimiyle her zaman uzatılabilir.

### S36
4458 sayılı Gümrük Kanununun **24 üncü maddesi** uyarınca, ithal eşyasının gümrük kıymetinin **satış bedeli yöntemine** göre belirlenebilmesi için aranan koşullardan biri **değildir**?

A) Eşyanın alıcı tarafından elden çıkarılması veya kullanımı üzerinde kanunen konulanlar, coğrafi bölge sınırlamaları veya kıymeti önemli ölçüde etkilemeyenler dışında kısıtlama bulunmaması
B) Satış bedelinin belirlenmesinde ihraç ülkesinin iç piyasa satış fiyatının esas alınması
C) Satışın veya fiyatın, kıymeti belirlenmekte olan eşya bakımından değeri tespit edilemeyen bir koşul veya edime bağlı olmaması
D) Eşyanın alıcı tarafından tekrar satışı, devri veya kullanımından doğan hasılanın doğrudan veya dolaylı olarak satıcıya intikal eden kısmının 27 nci maddeye göre ayarlanabilir olması
E) Alıcı ile satıcı arasında bir ilişki bulunmaması veya ilişki varsa da bu ilişkinin satış bedelini etkilememiş olması

### S37
4458 sayılı Gümrük Kanununun **25 inci maddesi** uyarınca satış bedeli yönteminin uygulanamadığı hâllerde izlenecek ikincil kıymet belirleme yöntemlerinin **doğru sıralaması** aşağıdakilerden hangisidir?

A) Aynı eşyanın satış bedeli → Benzer eşyanın satış bedeli → İndirgeme yöntemi → Hesaplanmış kıymet yöntemi → Son yöntem
B) Benzer eşyanın satış bedeli → Aynı eşyanın satış bedeli → İndirgeme yöntemi → Hesaplanmış kıymet yöntemi → Son yöntem
C) Aynı eşyanın satış bedeli → Benzer eşyanın satış bedeli → Hesaplanmış kıymet yöntemi → İndirgeme yöntemi → Son yöntem
D) Aynı eşyanın satış bedeli → İndirgeme yöntemi → Benzer eşyanın satış bedeli → Hesaplanmış kıymet yöntemi → Son yöntem
E) Hesaplanmış kıymet yöntemi → İndirgeme yöntemi → Aynı eşyanın satış bedeli → Benzer eşyanın satış bedeli → Son yöntem

### S38
4458 sayılı Gümrük Kanununun **25 ve 26 ncı maddeleri** uyarınca aşağıdaki ifadelerden hangisi **yanlıştır**?

A) Beyan sahibinin yazılı talebinin gümrük idaresince uygun bulunması şartıyla indirgeme yöntemi ile hesaplanmış kıymet yönteminin uygulama sırası değiştirilebilir.
B) Son yöntem uygulanırken Türkiye'de üretilen eşyanın Türkiye içindeki satış fiyatı kıymet tespitinde esas alınamaz.
C) Son yöntem uygulanırken ihracatçı ülkenin iç piyasa fiyatı kıymet tespitinde esas alınamaz.
D) Son yöntem uygulanırken gümrük idaresinin tespit ettiği iki alternatif kıymetten yüksek olanı esas alınmak zorundadır.
E) Son yöntem uygulanırken asgari gümrük kıymetleri veya keyfi ya da fiktif kıymetler esas alınamaz.

### S39
FOB fatura bedeli **40.000 ABD doları** olan ithal eşyası için, fatura bedeline dâhil edilmemiş ve ayrı gösterilmiş giderler aşağıdadır:
- Yurt dışı taşıma (navlun) gideri: **3.200 $**
- Yurt dışı sigorta gideri: **800 $**
- Alıcının üstlendiği işçilik ve malzeme dâhil ambalaj bedeli: **500 $**
- Satış komisyonu: **1.500 $**
- Satın alma komisyonu: **1.000 $**
- İthalattan sonra Türkiye'de yapılan kurulum ve montaj gideri: **2.000 $**

4458 sayılı Gümrük Kanununun **27 ve 28 inci maddeleri** uyarınca bu eşyanın gümrük kıymeti kaç ABD dolarıdır?

A) 44.000
B) 45.500
C) 46.000
D) 47.000
E) 49.000

### S40
4458 sayılı Gümrük Kanununun **28 inci maddesi** uyarınca, eşyanın fiilen ödenen veya ödenecek fiyatından ayırt edilebilmeleri koşuluyla aşağıdakilerden hangisi gümrük kıymetine **dâhil edilmez**?

I. İthal eşyasının Türkiye'de çoğaltılması hakkı için yapılan ödemeler  
II. Satın alma komisyonları  
III. Eşyanın Türkiye'ye giriş liman veya yerine kadar yapılan taşıma ve sigorta giderleri  
IV. İthalat sırasında Türkiye'de ödenecek ithalat vergileri  

A) Yalnız I
B) I ve II
C) II ve III
D) I, III ve IV
E) I, II ve IV

### S41
CIF kıymeti **12.500 Avro** olan bir eşyanın serbest dolaşıma giriş beyannamesinin tescil edildiği tarihte geçerli Türkiye Cumhuriyet Merkez Bankası (TCMB) Avro kurları şu şekildedir:
- Döviz alış kuru: **38,00 TL**
- Döviz satış kuru: **38,40 TL**
- Efektif alış kuru: **37,90 TL**
- Efektif satış kuru: **38,60 TL**

4458 sayılı Gümrük Kanununun **30 uncu maddesi** uyarınca bu eşyanın gümrük kıymetinin Türk Lirası karşılığı kaç TL'dir?

A) 473.750
B) 475.000
C) 477.500
D) 480.000
E) 482.500

### S42
Gümrük Yönetmeliğinin **43 ve 55 inci maddeleri** uyarınca, aşağıdakilerden hangisi gümrük kıymetinin belirlenmesinde alıcı ile satıcı arasında **ilişkinin varlığının kabul edildiği** hâllerden biri **değildir**?

A) Birbirlerinin memuru veya idarecileri olmaları
B) Birbirlerinin yasal ortakları olmaları
C) İşçi ve işveren ilişkisi içinde bulunmaları
D) Her iki firmanın da oy hakkı veren hisse senetlerinin %5 veya daha fazlasının doğrudan ya da dolaylı olarak üçüncü bir kişinin elinde bulunması
E) Alıcı ile satıcının yalnızca aynı sektörde faaliyet gösteren ve birbirinden bağımsız iki ticari şirket olması

### S43
Gümrük Yönetmeliğinin **53 üncü maddesi** uyarınca **istisnai kıymetle beyan** uygulamasına ilişkin aşağıdaki ifadelerden hangisi doğrudur?

A) Kıymet unsurları yükümlülük başladıktan sonra belli olacak eşya hiçbir koşulda istisnai kıymetle beyan edilemez.
B) İstisnai kıymetle beyanda tamamlayıcı beyan, istisnai kıymet unsurlarının tahakkuk ettiği ayı takip eden ayın **yirmi altıncı günü** akşamına kadar verilir.
C) İstisnai kıymetle beyan yalnızca ihracat rejiminde uygulanır; serbest dolaşıma giriş rejiminde uygulanmaz.
D) Boru hatları veya elektrik telleri ile taşınan sürekli akış hâlindeki eşya istisnai kıymetle beyan kapsamı dışındadır.
E) İstisnai kıymetle beyanda bulunulması hâlinde gümrük idaresine hiçbir zaman teminat verilmez.

### S44
4458 sayılı Gümrük Kanununun **32 nci maddesi** uyarınca, Gümrük Tarifesinde ağırlık esasına göre vergiye tabi eşyaya ilişkin aşağıdaki ifadelerden hangisi doğrudur?

A) Net ağırlığa veya sadece ağırlığa atıfta bulunulan hâllerde, eşyanın kendi ağırlığı ile tüm ambalaj maddeleri ve kapların ağırlıkları toplamı esas alınır.
B) Brüt ağırlığı üzerinden vergiye tabi eşya ambalajsız geldiği takdirde tahmini ambalaj ağırlığı %10 oranında eklenir.
C) Brüt ağırlığa atıfta bulunulan hâllerde eşyanın kendi ağırlığı ile tüm ambalaj maddeleri ve kapların ağırlıkları toplamı; net ağırlığa veya sadece ağırlığa atıfta bulunulan hâllerde ise eşyanın kendi ağırlığı esas alınır.
D) Brüt ağırlığı üzerinden vergiye tabi eşya ambalajsız geldiği takdirde vergilendirme yapılamaz ve eşya mahrecine iade edilir.
E) Ağırlık esasına göre vergiye tabi eşyada kapların ağırlığı hiçbir hâlde vergi hesabına dâhil edilmez.

### S45
4458 sayılı Gümrük Kanununun **197 nci maddesi** uyarınca gümrük vergilerinin tebliği ve zamanaşımı hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Gümrük vergilerinin tebliği, yükümlülüğün doğduğu tarihten itibaren beş yıl içinde yapılmalıdır; beş yıllık genel tebliğ zamanaşımı uygulanır.
B) Gümrük vergilerinin hiç alınmadığı veya noksan alındığı belirlenen hâllerde yapılan tebligat kural olarak yükümlülüğün doğduğu tarihten itibaren üç yıl içinde yapılır.
C) Gümrük vergileri alacağının ceza uygulamasını gerektiren bir fiile ilişkin olması ve zaman aşımı daha uzun bulunan bu fiil nedeniyle ceza davası açılmış olmak kaydıyla, bu alacaklar Türk Ceza Kanunundaki dava ve ceza zamanaşımı süreleri içerisinde kovuşturulup tahsil edilir.
D) Gümrük vergileri, tahakkukundan hemen sonra yükümlüye tebliğ edilir.
E) Şu kadar ki, gümrük yükümlülüğünün doğduğu olayla ilgili olarak dava açılması zamanaşımını durdurur.

### S46
Tebliğ edilen **120.000 TL** tutarındaki ek tahakkuk gümrük vergisi için yükümlü, 15 günlük ödeme süresi dolmadan yazılı talepte bulunup teminat göstererek 4458 sayılı Gümrük Kanununun **198 inci maddesinin birinci fıkrası** uyarınca **30 gün** süre uzatımı almış ve borcunu tam 30 uncu günün sonunda ödemiştir.

**27.11.2026 tarihli** Tahsilat Genel Tebliği (Seri: C Sıra No: 10) ile belirlenen güncel yıllık **%29 tecil faizi** oranına göre (basit faiz, 1 yıl = 360 gün esasıyla) uzatılan 30 gün için ödenecek tecil faizi kaç TL'dir?

A) 1.900
B) 2.400
C) 2.900
D) 3.840
E) 3.900

### S47
**27.11.2026 tarihli ve 33443 sayılı Resmî Gazete**'de yayımlanan 12028 sayılı Cumhurbaşkanı Kararı ile Tahsilat Genel Tebliği (Seri: C Sıra No: 10) uyarınca, 6183 sayılı Kanun kapsamında süresinde ödenmeyen gümrük alacaklarına uygulanacak **aylık gecikme zammı** ve tecil edilen alacaklara uygulanacak **yıllık tecil faizi** oranları sırasıyla aşağıdakilerden hangisidir?

A) Aylık %3,7 – Yıllık %39
B) Aylık %3,2 – Yıllık %29
C) Aylık %4,5 – Yıllık %48
D) Aylık %2,5 – Yıllık %24
E) Aylık %3,5 – Yıllık %36

### S48
4458 sayılı Gümrük Kanununun **211 ve 212 nci maddeleri** uyarınca gümrük vergilerinin geri verilmesi veya kaldırılması hakkında aşağıdakilerden hangisi **söylenemez**?

A) Kanunen ödenmemeleri gerektiği hâlde ödenmiş olduğu belirlenen gümrük vergileri geri verilir; kanunen tahakkuk ettirilmemeleri gerektiği hâlde tahakkuk ettirilenler kaldırılır.
B) Kanunen ödenmemesi gereken vergilerin geri verilmesi veya kaldırılması için vergilerin yükümlüye tebliği tarihinden itibaren üç yıl içinde gümrük idaresine başvurulması gerekir.
C) Mücbir sebep veya beklenmeyen hâllerde üç yıllık başvuru süresi uzatılabilir.
D) Bir gümrük beyannamesine dayanılarak ödenmiş olan gümrük vergileri, bu beyannamenin iptal edilmesi üzerine ilgilinin talebiyle geri verilir.
E) Beyannamenin iptali nedeniyle yapılacak geri verme başvurularında süre, beyannamenin iptal kararının tebliğinden itibaren beş yıldır.

### S49
4458 sayılı Gümrük Kanununun **213 üncü maddesi** uyarınca, beyannamenin tescil tarihi itibarıyla kusurlu veya sözleşme hükümlerine aykırı olduklarından bahisle ithalatçı tarafından kabul edilmeyen eşyanın gümrük vergilerinin geri verilmesi veya kaldırılması için vergilerin yükümlüye tebliği tarihinden itibaren hangi süre içinde gümrük idaresine müracaat edilmesi gerekir?

A) Bir yıl
B) Üç ay
C) Altı ay
D) İki yıl
E) Üç yıl

### S50
**10.12.2026 tarihli ve 33456 sayılı Resmî Gazete**'de yayımlanan ve **01.01.2027** tarihinde yürürlüğe giren Gümrük Genel Tebliği (Gümrük İşlemleri) **Seri No: 219** ile güncellenen Gümrük Yönetmeliğinin **500 üncü maddesinin birinci fıkrası** uyarınca, 2027 yılında **18.500.000 TL** tutarındaki bir geri verme talebini sonuçlandırmaya yetkili merci aşağıdakilerden hangisidir?

A) İlgili Gümrük Müdürlüğü (sınır: 6.046.000 TL'ye kadar)
B) Ticaret Bakanlığı Gümrükler Genel Müdürlüğü (sınır: 60.587.000 TL'nin üzeri)
C) Hazine ve Maliye Bakanlığı Vergi Denetim Kurulu
D) İlgili Gümrük ve Dış Ticaret Bölge Müdürlüğü (sınır: 6.046.000 TL'den 60.587.000 TL'ye kadar)
E) İlgili İl Vergi Dairesi Başkanlığı


### S51
Gümrük Yönetmeliğinin **493 ve 495 inci maddeleri** uyarınca gümrük işlemlerinde kabul edilen teminatlar ve teminat sistemleri hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Toplu teminat ve götürü teminat sistemleri, transit rejimi hariç olmak üzere ilgili kişinin gümrük işlemlerinde kullanılabilir.
B) Hükümetçe belli edilecek Millî Esham ve Tahvilât, teminatın kabul edilmesine en yakın borsa cetvelleri üzerinden %15 fazlasıyla teminat olarak değerlendirilir.
C) Tedavülde olan nakit Türk Lirası ve bankalar tarafından verilen süresiz teminat mektupları teminat olarak kabul edilir.
D) Götürü teminat uygulamasından yetkilendirilmiş yükümlü sertifikasına veya onaylanmış kişi statü belgesine sahip yükümlüler ile 527 nci madde uyarınca antrepo işleticileri yararlanabilir.
E) Genel yönetim kapsamındaki kamu idarelerinin ve Türkiye'deki yabancı misyon şeflerinin verecekleri garanti mektupları teminat olarak kabul edilir.

### S52
4458 sayılı Gümrük Kanununun **216 ncı maddesi** (ve Anayasa Mahkemesinin **22.07.2025 tarihli, E.: 2023/165, K.: 2025/165** sayılı iptal kararı) uyarınca gümrük vergilerinin geri verilmesinde faiz uygulaması hakkında aşağıdakilerden hangisi doğrudur?

A) GK 216/1'in (geri verme kararında faiz ödenmemesine ilişkin genel kural) Anayasa Mahkemesince iptal edilmesinin yanı sıra, GK 216/2 uyarınca geri verme kararının tebliğinden itibaren **dört ay** içinde idarece kararın uygulanmaması hâlinde, ilgilinin talebi üzerine tebliğ tarihinden ödeme tarihine kadar **kanuni faiz** ödenir.
B) Geri verme kararının tebliğinden itibaren bir ay içinde ödeme yapılmazsa ilgilinin talebi aranmaksızın gecikme zammı oranında faiz ödenir.
C) GK 216/2'de öngörülen idarenin uygulama süresi altı ay olup faiz oranı tecil faizi oranıdır.
D) Anayasa Mahkemesinin 22.07.2025 tarihli kararıyla GK 216 ncı maddenin ikinci fıkrası tamamen yürürlükten kaldırılmıştır.
E) Geri verme kararlarında hiçbir koşulda ve hiçbir süre aşımında yükümlüye faiz ödenemez.

### S53
2009/15481 sayılı Bakanlar Kurulu Kararının **117 ila 120 nci maddeleri** (ve GK 214) uyarınca, yükümlünün hile veya açık ihmalinin bulunmaması şartıyla aşağıdakilerden hangisi gümrük vergilerinin geri verilebileceği veya kaldırılabileceği özel hâller arasında **sayılmamıştır**?

A) Gönderen kişi tarafından eşyanın yanlış adrese gönderilmesi
B) Sipariş verilirken yapılan hata nedeniyle eşyanın alıcısı tarafından amaçlanan kullanıma uygun bulunmaması
C) İthaline esas olan sözleşme hükümlerine göre teslimi gereken tarihten sonra eşyanın alıcıya ulaşmış olması
D) Türkiye Gümrük Bölgesinde serbest dolaşıma girip ihraç edilen eşyanın Karar'da belirtilen nedenler dışında alıcı bulamayarak satılamamış olması
E) Taşıma aracının varış yerinde açılamaması ve dolayısıyla boşaltılmasının mümkün olmaması nedeniyle eşyanın iade edilmesi

### S54
Serbest dolaşıma giriş rejiminde tarife pozisyonu beyanındaki aykırılık nedeniyle beyana göre hesaplanan ithalat vergileri **100.000 TL**, muayene sonucuna göre alınması gereken ithalat vergileri ise **120.000 TL**'dir.

4458 sayılı Gümrük Kanununun **234 üncü maddesinin (1/a) ve (3) üncü fıkraları** uyarınca; bu aykırılık gümrük idaresince tespit edildiğinde uygulanacak idari para cezası ile gümrük idaresince tespit edilmeden önce beyan sahibince **kendiliğinden bildirilmesi** hâlinde uygulanacak idari para cezası sırasıyla kaç TL'dir?

A) 20.000 TL – 2.000 TL
B) 40.000 TL – 4.000 TL
C) 60.000 TL – 12.000 TL
D) 60.000 TL – 15.000 TL
E) 60.000 TL – 6.000 TL

### S55
**04.12.2026 tarihli ve 33450 sayılı Resmî Gazete**'de yayımlanarak aynı gün yürürlüğe giren **Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği** değişikliği ile 4458 sayılı Gümrük Kanununun **234 ve 235 inci maddeleri** arasındaki ilişki hakkında aşağıdakilerden hangisi **yanlıştır**?

A) İleri veri analitiği teknikleriyle seçilen kişi veya işlemler bakımından denetimin ilgiliye yazıyla bildirildiği tarihten nihai bilgilendirme yazısının tebliğine kadar geçen süre, GK 234 ve 235 bakımından gümrük idaresince tespit sayılır.
B) İleri veri analitiği ile denetime seçilen ve kendisine denetim bildirimi yapılan yükümlü, nihai bilgilendirme yazısının tebliğine kadar GK 234/3 kapsamındaki %10 kendiliğinden bildirim indiriminden yararlanamaz.
C) İleri veri analitiği ile seçilen işlemlerde denetim bildirimi yapılsa dahi, müfettiş raporu kesinleşene kadar yükümlünün başvurusu hâlinde GK 234/3 uyarınca %10 kendiliğinden bildirim indirimi mutlaka uygulanır.
D) Dahilde işleme rejimi, gümrük kontrolü altında işleme rejimi ve tam muafiyet suretiyle geçici ithalat rejiminde GK 234/1'deki farklılıkların tespiti hâlinde vergi farkının yarısı tutarında idari para cezası verilir.
E) GK 234/1-c uyarınca satış birimine göre miktar itibarıyla %5'i geçmeyen fark ile maddi hesap hatasından doğan noksan kıymet beyanlarında vergi farkının yarısı tutarında ceza uygulanır.

### S56
Genel yönetim kapsamındaki bir kamu idaresinin serbest dolaşıma giriş beyannamesinde **2027 yılında** 80.000 TL tutarında ithalat vergisi noksanlığı tespit edilmiştir.

4458 sayılı Gümrük Kanununun **234 üncü maddesinin dördüncü fıkrası** ve **01.01.2027** yürürlüklü **Seri No: 219 Gümrük Genel Tebliği** uyarınca bu kamu idaresine uygulanacak idari para cezası kaç TL'dir?

A) 1.909
B) 1.494
C) 3.818
D) 24.000
E) 240.000

### S57
CIF kıymeti **250.000 TL** ve gümrük vergileri toplamı **50.000 TL** olan eşyanın beyannamede yeni olarak beyan edilmesine karşın yapılan muayenede **kullanılmış** ve ithalinin **izne tabi** olduğu tespit edilmiştir.

4458 sayılı Gümrük Kanununun **235 inci maddesinin (1/c) bendi** uyarınca uygulanacak idari para cezası kaç TL'dir?

A) 100.000
B) 500.000
C) 600.000
D) 1.000.000
E) 1.200.000

### S58
İhracat vergilerinden muaf, FOB değeri **450.000 TL** olan bir eşyanın belirlenen gümrük kapıları dışında başka bir yerden izinsiz olarak yurt dışına çıkarılmaya teşebbüs edilmesi hâlinde, 4458 sayılı Gümrük Kanununun **239 uncu maddesinin birinci fıkrası** uyarınca alınacak idari para cezası kaç TL'dir?

A) 22.500
B) 45.000
C) 90.000
D) 225.000
E) 450.000

### S59
**01.01.2027** tarihinde yürürlüğe giren **Seri No: 219 Gümrük Genel Tebliği** uyarınca, 2027 yılında;
- Vergi kaybı doğurmamasına karşın GK 24'e göre birbirleriyle ilişkisi bulunan kişiler arasındaki satış işleminin beyan edilmemesi hâlinde (**GK 241/3-b — 2 katı**),
- GK 241 inci maddenin dördüncü fıkrası kapsamındaki bir usulsüzlük fiilinde (**GK 241/4 — 4 katı**)

uygulanacak idari para cezası tutarları sırasıyla kaç TL'dir?

A) 1.494 TL – 2.988 TL
B) 1.909 TL – 3.818 TL
C) 2.988 TL – 5.976 TL
D) 3.818 TL – 7.636 TL
E) 7.636 TL – 15.272 TL

### S60
4458 sayılı Gümrük Kanununun **241 inci maddesi** ve Gümrük Yönetmeliğinin **Ek-82** sayılı listesi uyarınca, usulsüzlük cezasının **iki katı** uygulanacak hâller arasında aşağıdakilerden hangisi **yer almaz**?

A) GK 6 ve 7 nci maddelere göre gümrük idarelerince verilen kararlara dayanak oluşturan belge ve bilgilerin ilgili kişilerce yanlış olarak verilmesi
B) Vergi kaybı doğurmamasına karşın birbirleriyle ilişkisi bulunan kişiler arasında satış işlemi olması ve bu ilişkinin beyan edilmemesi
C) Gümrük antrepo rejimine tabi tutulan eşyanın antrepolara konuldukları tarihte işleticiler tarafından kayıtlara geçirilmemesi
D) Türkiye Gümrük Bölgesinde karayoluyla transit eşya taşıyan taşıt araçlarının verilen süreleri yirmi dört saate kadar aşması
E) Gümrük idaresine verilen özet beyanda, eşyanın yükleme veya boşaltma limanının hiç belirtilmemesi dışındaki basit yazım hatalarının süresinde kendiliğinden düzeltilmesi

### S61
4458 sayılı Gümrük Kanununun **231 ve 242 nci maddeleri** uyarınca idari para cezalarında zamanaşımı ve itiraz usulü hakkında aşağıdakilerden hangisi doğrudur?

A) Yükümlüler kendilerine tebliğ edilen gümrük vergileri ve cezalara karşı tebliğ tarihinden itibaren 30 gün içinde itiraz edebilirler.
B) İtiraz dilekçesinin süresi içinde yanlış makama verilmesi hâlinde itiraz reddedilir ve başvuru hakkı düşer.
C) Yükümlüler tebliğ edilen gümrük vergileri, cezalar ve idari kararlara karşı tebliğden itibaren **15 gün** içinde bir üst makama (yoksa aynı makama) itiraz edebilir; itirazlar **30 gün** içinde karara bağlanır ve genel ceza zamanaşımı süresi **3 yıldır**.
D) İdareye intikal eden itirazların karara bağlanma süresi 60 gündür.
E) Gümrük idari para cezaları kural olarak fiilin işlendiği tarihten itibaren 1 yıl geçmekle zamanaşımına uğrar.

### S62
4458 sayılı Gümrük Kanununun **244 üncü maddesi** uyarınca **uzlaşma** müessesesi hakkında aşağıdakilerden hangisi **söylenemez**?

A) Uzlaşma talebi, tebliğ tarihinden itibaren on beş gün içinde yapılır.
B) Uzlaşma talebinde bulunulması hâlinde itiraz veya dava açma süresi durur; uzlaşmanın vaki olmaması veya temin edilememesi hâlinde süre kaldığı yerden işlemeye başlar, sürenin bitimine beş günden az kalmışsa süre beş güne tamamlanır.
C) Gümrük vergileri ve cezalarına ilişkin fiilin 5607 sayılı Kaçakçılıkla Mücadele Kanununda yer alan kaçakçılık suçları ile ilişkili olması hâlinde uzlaşma hükümleri uygulanmaz.
D) Uzlaşma tutanakları idari işlem niteliğinde olduğundan, vergi yükümlüsü üzerinde uzlaşılan tutar hakkında 30 gün içinde vergi mahkemesinde dava açabilir.
E) Uzlaşmanın vaki olmaması veya temin edilememesi hâlinde yeniden uzlaşma talebinde bulunulamaz.

### S63
4458 sayılı Gümrük Kanununun **5 inci maddesi** uyarınca **temsil hakkı** ile ilgili aşağıdaki ifadelerden hangisi doğrudur?

A) Doğrudan temsilci kendi adına fakat başkasının hesabına hareket eder.
B) Dolaylı temsilci başkasının adına ve hesabına hareket eder.
C) Temsilci, bir başka kişi adına veya hesabına hareket ettiğini beyan etmese dahi her durumda temsil edilen adına hareket etmiş sayılır.
D) Gümrük müşavir yardımcıları, dolaylı temsil suretiyle gümrük beyannamesini kendi adlarına imzalayabilirler.
E) Başkasının adına ve hesabına hareket eden kişi doğrudan temsilci, kendi adına fakat başkasının hesabına hareket eden kişi dolaylı temsilcidir; başkası adına/hesabına hareket ettiğini beyan etmeyen kişi kendi adına ve hesabına hareket ediyor sayılır.

### S64
4458 sayılı Gümrük Kanununun **225, 226 ve 227 nci maddeleri** ile Gümrük Yönetmeliğinin ilgili hükümleri uyarınca gümrük müşavir yardımcılığı ve stajyerlik hakkında aşağıdakilerden hangisi **söylenemez**?

A) Gümrük müşavir yardımcılığı stajyerleri, yanlarında çalıştıkları gümrük müşavirinden yazılı yetki almak şartıyla gümrük idarelerinde her türlü gümrük işini takip edebilirler.
B) Gümrük müşavir yardımcısı olabilmek için bir gümrük müşavirinin yanında en az bir yıl staj yapmak şarttır.
C) Gümrük müşavir yardımcıları, gümrüklerde tek başlarına iş takibinde bulunamaz ve kendi adlarına fatura düzenleyemezler.
D) Eşyanın gümrükçe onaylanmış bir işlem veya kullanıma tabi tutulmasına ilişkin faaliyetler sahiplerince doğrudan temsil, gümrük müşavirlerince dolaylı temsil yoluyla takip edilip sonuçlandırılır.
E) Gümrük müşavirliği ve gümrük müşavir yardımcılığı sınavlarına en fazla üçer kez girilebilir.

### S65
4458 sayılı Gümrük Kanununun **229 ve 230 uncu maddeleri** ile Gümrük Yönetmeliğinin **563 üncü maddesi** uyarınca gümrük müşavirliği şirketleri ve mesleki sorumluluk hakkında aşağıdakilerden hangisi doğrudur?

A) Gümrük müşavirliği yapacak tüzel kişiliklere gümrük müşaviri ve müşavir yardımcısı dışındaki yatırımcılar da %49'a kadar ortak olabilir.
B) Gümrük müşavirleri, kanunlara göre tutmaya mecbur oldukları defterleri, vekâletname, sözleşme, fatura, makbuz ve masraf belgelerinin asıl ve örneklerini özel kanunlar saklı kalmak kaydıyla **beş yıl** muhafaza etmek zorundadır.
C) Tüzel kişilik ortağı olan gümrük müşavirleri aynı zamanda gerçek kişi olarak da serbest meslek makbuzu keserek mesleki faaliyette bulunabilir.
D) Gümrük müşavirliğinin bir tüzel kişilik olması hâlinde gümrük beyannamesini imzalayan gümrük müşavirinin cezai sorumluluğu ortadan kalkar; yalnızca şirket tüzel kişiliği sorumludur.
E) Anonim şirket şeklinde kurulan gümrük müşavirliği şirketlerinde yönetim kurulu üyelerinin şirket ortağı olması zorunlu değildir.

### S66
4458 sayılı Gümrük Kanununun **Geçici 6 ncı maddesi** uyarınca gümrük müşavirleri ve gümrük müşavir yardımcılarına uygulanacak **disiplin cezaları** hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Uyarma ve kınama cezaları yetkili gümrük ve dış ticaret bölge müdürü tarafından verilir.
B) Geçici olarak mesleki faaliyetten alıkoyma cezası altı aydan az, bir yıldan çok olmamak üzere Bakanlık Merkez Disiplin Kurulu tarafından verilir.
C) Meslekten çıkarma cezası Bakanlık Yüksek Disiplin Kurulu tarafından verilir.
D) Disiplin cezaları, mevzuata aykırılığın gümrük idarelerince tespit edildiği tarihten itibaren beş yıl süreyle uygulanmadığı takdirde zamanaşımına uğrar.
E) Meslek mensubu hakkında savunması alınmadan disiplin cezası verilemez; yetkili disiplin kurulunca en az on gün savunma süresi verilir.

### S67
Gümrük Yönetmeliğinin **563 üncü maddesi** uyarınca, gümrük müşavirlerinin şahıslarına ve şirketlerine ait ibrazı zorunlu bilgi ve belgelerdeki değişiklikler ile yanlarında çalışan müşavir yardımcıları ve stajyerlerin işe başlama/ayrılma bildirim süreleri hakkında aşağıdakilerden hangisi doğrudur?

A) Değişiklikler 15 gün içinde derneğe, dernekten 15 gün içinde Bölge Müdürlüğüne bildirilir; değişiklik yoksa bildirim yapılmaz.
B) Değişiklikler 1 ay içinde doğrudan Ticaret Bakanlığına bildirilir; değişiklik yoksa her yılın Ocak ayında yazı verilir.
C) Değişiklikler 3 iş günü içinde derneğe bildirilir; değişiklik yoksa her yılın altıncı ayı içinde bildirim yapılır.
D) Değişiklikler 10 gün içinde Bölge Müdürlüğüne bildirilir; değişiklik yoksa her yılın son ayı içinde yazı verilir.
E) Değişiklikler **bir hafta** içinde gümrük müşavirleri derneğine, dernekçe de en geç **bir hafta** içinde ilgili Bölge Müdürlüğüne bildirilir; değişiklik olmayan hâllerde ise durum her yılın **ikinci ayı** içinde dernek vasıtasıyla Bölge Müdürlüğüne bildirilir.

### S68
Yetkilendirilmiş Gümrük Müşavirliği (YGM) Tebliği uyarınca, **yetkilendirilmiş gümrük müşaviri** olabilmek için aranan şartlardan biri **değildir**?

A) En az yedi yıl süre ile gümrük müşavirliği izin belgesine sahip olmak (GK 228/1 ve Geçici 5/1-2 hak sahipleri için)
B) Son yedi yıl içinde GK Geçici 6 ncı madde uyarınca kesinleşmiş geçici olarak mesleki faaliyetten alıkoyma cezası almamış olmak
C) Dolaylı temsil suretiyle gümrük idarelerinde iş takip etmek ve en az bir gümrük müşavirliği şirketine ortak olmak
D) Tespit işlemlerinin yapılacağı kişiler ve antrepo işleticileri ile ortaklık ve çalışan statüde ilişkisi bulunmamak
E) Görevini bağımsızlık, tarafsızlık ve dürüstlükle yerine getirecek mesleki yeterlilik ve sicil koşullarını taşımak

### S69
**30.12.2025 tarihli Resmî Gazete** ile güncellenen **Gümrük Müşavirliği ve Yetkilendirilmiş Gümrük Müşavirliği Asgari Ücret Tarifesine İlişkin Tebliğ** hakkında aşağıdakilerden hangisi doğrudur?

A) Belirli ihracatçı ve statü sahibi firmaların işlemlerinde uygulanabilecek indirim oranı **%20** olup, **Onaylanmış Kişi Statü Belgesi (OKSB)** sahipleri bu indirim kapsamından çıkarılmıştır; Asgari Ücret Tarifesi altında hizmet verilmesi hâlinde her beyanname için hem gümrük müşavirine hem de yükümlüye ayrı ayrı GK 241/1 cezası uygulanır.
B) SDŞ, DTSŞ, OKSB ve YYS sahiplerinin tüm işlemlerinde %25 oranında indirim uygulanmaya devam etmektedir.
C) Asgari Ücret Tarifesi altında hizmet verilmesi hâlinde yalnızca gümrük müşavirine ceza uygulanır; yükümlüye idari para cezası kesilmez.
D) Asgari Ücret Tarifesinin uygulanmasında doğan ihtilaflarda nihai karar merci Türkiye Odalar ve Borsalar Birliğidir.
E) Gümrük işlemlerinde kullanılan beyanname, dolaşım belgesi ve menşe şahadetnamesi gibi belgelerin ücretleri kural olarak gümrük müşaviri tarafından karşılanır.

### S70
**5607 sayılı Kaçakçılıkla Mücadele Kanununun 3 üncü maddesi** uyarınca kaçakçılık suçları hakkında aşağıdaki ifadelerden hangisi **yanlıştır**?

A) İthali kanun gereği yasak olan eşyayı ülkeye sokan kişi hakkında 5607 sayılı Kanun kapsamında hapis ve adlî para cezası öngörülür.
B) Genel düzenleyici idari işlemlerle ithali veya ihracı yasaklanmış eşyanın yurda sokulması veya çıkarılması da 5607 sayılı Kanunun 3 üncü maddesi kapsamında kaçakçılık suçu sayılır.
C) İhracı kanun gereği yasak olan eşyayı ülkeden çıkaran kişi, fiil daha ağır cezayı gerektiren başka bir suç oluşturmadığı takdirde 1 yıldan 3 yıla kadar hapis ve 5.000 güne kadar adlî para cezası ile cezalandırılır.
D) Teşvik, sübvansiyon veya parasal iadelerden yararlanmak amacıyla hayali ihracat yapan kişi hakkında 1 yıldan 5 yıla kadar hapis ve 10.000 güne kadar adlî para cezası öngörülür.
E) Hayali ihracat suçunda beyanname ve eki belgelerde gösterilen ile gerçekte ihraç edilen eşya arasında %10'u aşmayan bir fark bulunması hâlinde yalnız 4458 sayılı Gümrük Kanunu hükümlerine göre işlem yapılır.

### S71
**5607 sayılı Kaçakçılıkla Mücadele Kanununun 3 üncü maddesi** uyarınca, kaçakçılık suçunun konusunu oluşturması hâlinde verilecek cezanın **artırılmasını** gerektiren özel eşya grubunda aşağıdakilerden hangisi yer alır?

A) Akaryakıt, tütün, tütün mamulleri, makaron, yaprak sigara kâğıdı, etil alkol, metanol ve alkollü içkiler
B) Yalnızca motorlu kara taşıtları ve yedek parçaları
C) Yalnızca tekstil ürünleri ve hazır giyim eşyası
D) Yalnızca canlı hayvan ve işlenmemiş tarım ürünleri
E) Yalnızca bilişim cihazları ve yazılım ürünleri

### S72
**5607 sayılı Kaçakçılıkla Mücadele Kanununun 4 üncü maddesi** uyarınca **nitelikli hâller** (cezayı artıran nedenler) hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Suçun bir örgütün faaliyeti çerçevesinde işlenmesi hâlinde verilecek ceza iki kat artırılır.
B) Suçun üç veya daha fazla kişi tarafından birlikte işlenmesi hâlinde verilecek ceza üç kat artırılır.
C) Suçun tüzel kişinin faaliyeti çerçevesinde veya yararına olarak işlenmesi hâlinde ayrıca bunlara özgü güvenlik tedbirlerine hükmolunur.
D) Suçun kaçakçılık fiillerini önlemek, izlemek ve araştırmakla görevli kişiler tarafından veya meslek ve sanatın sağladığı kolaylıklardan yararlanmak suretiyle işlenmesi hâlinde verilecek ceza yarı oranında artırılır.
E) Belgede sahtecilik yapılarak kaçakçılık suçunun işlenmesi hâlinde ayrıca bu suçtan dolayı da cezaya hükmolunur.

### S73
**5607 sayılı Kaçakçılıkla Mücadele Kanununun 5 inci maddesi** (**Etkin Pişmanlık**) uyarınca, 3 üncü maddenin yedinci fıkrası hariç olmak üzere kaçakçılık suçlarından birini işlemiş olan kişi, suç konusu eşyanın **gümrüklenmiş değerinin iki katı** kadar parayı Devlet Hazinesine **soruşturma evresi sona erinceye kadar** ve **kovuşturma evresinde hüküm verilinceye kadar** öderse verilecek cezada sırasıyla hangi oranlarda indirim yapılır?

A) Üçte iki – Yarı oranında
B) Tam cezasızlık – Yarı oranında
C) Yarı oranında – Üçte bir oranında
D) Üçte bir oranında – Dörtte bir oranında
E) Dörtte üç oranında – Üçte bir oranında

### S74
**5607 sayılı Kaçakçılıkla Mücadele Kanununun 12 nci maddesi** uyarınca **yasak eşyanın geri gönderilmesi** hakkında aşağıdakilerden hangisi doğrudur?

A) Yabancı ülkelerden gelen yasak eşya yükleme veya taşıma belgelerinde belirtilerek gümrüğe getirilse dahi hiçbir koşulda iade edilmez, doğrudan imha edilir.
B) Toplum ve çevre sağlığı yönünden tehlikeli ve zararlı eşya ile atık maddeler hakkında soruşturma başlatılmaz, yalnızca gümrük idaresince alıkonulur.
C) Yükleme belgelerinde belirtilen yasak eşya teminat alınmaksızın serbest dolaşıma sokulur.
D) Toplum ve çevre sağlığı yönünden tehlikeli eşya gümrük antreposunda 1 yıl bekletildikten sonra tasfiye edilir.
E) Yabancı ülkelerden gelen yasak eşya yükleme veya taşıma belgelerinde belirtilerek gümrüğe getirilirse teminat altında ve gerekli güvenlik tedbirleri alınarak geldiği yere veya diğer bir ülkeye iade ve sevk olunur; toplum ve çevre sağlığı yönünden tehlikeli ve zararlı eşya ile atık maddeler ise ilgililer hakkında soruşturma başlatılmakla birlikte derhal getirildiği ülkeye iade edilir.

### S75
**5607 sayılı Kaçakçılıkla Mücadele Kanununun 19 ve 23 üncü maddeleri** ile **18.01.2024 tarihli değişiklik sonrası Kaçak Akaryakıtın Tasfiyesi Yönetmeliği** hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Mülkî amirler, Ticaret Bakanlığı gümrük personeli, Emniyet Genel Müdürlüğü, Jandarma Genel Komutanlığı ve Sahil Güvenlik Komutanlığı personeli kaçakçılığı önleme, izleme ve araştırmakla yükümlüdür.
B) 5607 sayılı Kanunun 23/1-a maddesi uyarınca 6136 sayılı Kanun kapsamındaki silah ve mermi yakalamalarında, sahipli yakalama hâlinde ikramiyenin %25'i kamu davasının açılmasını, %75'i mahkûmiyet veya müsadere kararının kesinleşmesini takip eden 3 ay içinde ödenir.
C) 5607 sayılı Kanunun 23/1-a maddesi kapsamındaki silah ve mermi yakalamalarında sahipsiz yakalama hâlinde ikramiye, yakalanan eşya değerinin %50'si olarak müsadere kararının kesinleşmesini takip eden 3 ay içinde ödenir.
D) 18.01.2024 tarihli değişiklik sonrasında Kaçak Akaryakıtın Tasfiyesi Yönetmeliği hükümlerini Ticaret Bakanı, İçişleri Bakanı ve Hazine ve Maliye Bakanı birlikte yürütür; satış yetkisinde defterdarlık uygulaması devam etmektedir.
E) 5607 sayılı Kanunun 3 üncü maddesi kapsamındaki suçları ihbar edenler ile muhbirlerin kimliği, izinleri olmadıkça veya ihbarın niteliği haklarında suç oluşturmadıkça hiçbir şekilde açıklanamaz.

### S76
4458 sayılı Gümrük Kanununun **93 ve 94 üncü maddeleri** ile Gümrük Yönetmeliğinin **329 uncu maddesi** uyarınca **gümrük antrepo tipleri** hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Genel antrepolar A, B ve F tiplerinden; özel antrepolar ise C, D ve E tiplerinden oluşur.
B) A tipi antrepo, işleticisinin stok kayıtlarını tuttuğu ve eşyada noksanlık olması hâlinde gümrük vergilerini ödemekten sorumlu olduğu genel antrepo tipidir.
C) B tipi antrepoda antrepo işleticisi yalnızca antrepoyu kiralar ve antrepo stok kayıtları tutulmadığından beyanname ve belgeler gümrük kontrolüne esas teşkil eder.
D) Serbest dolaşımda olmayan eşyanın sergilendiği fuar ve sergiler de antrepo sayılır.
E) F tipi antrepo, yalnızca antrepo işleticisine ait eşyanın konulması amacıyla özel şirketler tarafından işletilen özel antrepo tipidir.

### S77
4458 sayılı Gümrük Kanununun **96, 97 ve 101 inci maddeleri** uyarınca gümrük antrepo rejiminde **süre ve sorumluluk** hakkında aşağıdakilerden hangisi doğrudur?

A) Eşyanın gümrük antrepo rejimi altında kalış süresi kural olarak en fazla iki yıldır.
B) Eşyanın gümrük antrepo rejimi altında kalış süresi kural olarak en fazla beş yıldır.
C) Eşyanın antrepo rejimi altında kalış süresi **sınırsızdır**; ancak gümrük idareleri gerek görülen hâllerde eşyaya gümrükçe onaylanmış yeni bir işlem veya kullanım tayin edilmesi için süre belirleyebilir.
D) Gümrük antreposundaki eşyanın güvenliği ve gümrük gözetiminden çıkarılmaması sorumluluğu yalnızca eşyayı getiren nakliyeciye aittir.
E) Fuar ve sergilere konulan veya ihraç edilmek üzere antrepolara konulan eşya için her zaman tam oranlı teminat alınır.

### S78
**22.08.2025 tarihli Resmî Gazete** ile değişik Gümrük Yönetmeliğinin **518 inci maddesinin ikinci fıkrası** uyarınca, genel antrepo yatırım izni almak üzere başvuracak anonim veya limited şirketlerde aranan **en az faaliyet süresi** ve Yatırım Teşvik Bölgelerine göre **ödenmiş sermaye tutarları** aşağıdakilerden hangisinde doğru verilmiştir?

A) Asgari 3 yıl faaliyet · 1–2. Bölge: **40.000.000 TL**, 3–4. Bölge: **20.000.000 TL**, 5–6. Bölge: **10.000.000 TL**
B) Asgari 2 yıl faaliyet · 1–2. Bölge: 20.000.000 TL, 3–4. Bölge: 10.000.000 TL, 5–6. Bölge: 5.000.000 TL
C) Asgari 3 yıl faaliyet · 1–2. Bölge: 30.000.000 TL, 3–4. Bölge: 15.000.000 TL, 5–6. Bölge: 7.500.000 TL
D) Asgari 5 yıl faaliyet · 1–2. Bölge: 40.000.000 TL, 3–4. Bölge: 20.000.000 TL, 5–6. Bölge: 10.000.000 TL
E) Asgari 1 yıl faaliyet · Tüm bölgeler için tek tip 25.000.000 TL

### S79
Gümrük Yönetmeliğinin **525 inci maddesi** uyarınca antrepo kusurları, süreler ve yıllık fiyat tarifesi hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Ek-80'de sayılan kusurların tespiti hâlinde ilk tebligat tarihinden itibaren "Hafif Kusur"da üç ay, "Orta Kusur"da bir ay süre verilir ve bu sürede antrepoya eşya girişine izin verilir.
B) "Hafif Kusur" veya "Orta Kusur" nedeniyle verilen süreler hiçbir şekilde uzatılamaz; ayrıca "Ağır Kusur" tespit edilse dahi 1 ay boyunca antrepoya eşya girişine izin verilir.
C) "Hafif Kusur" veya "Orta Kusur"un verilen süre içinde giderilememesi ile "Ağır Kusur" durumlarında antrepoya eşya girişine izin verilmez.
D) Antrepo açma izni (kendi isteğiyle kapatma hariç) geri alınan anonim şirket yönetim kurulu üyeleri, limited şirket ortakları/müdürü ve %10 veya daha fazla pay sahibi gerçek kişilerin yer aldığı diğer tüzel kişilere iznin geri alındığı tarihten itibaren 5 yıl süreyle yeniden antrepo açma izni verilmez.
E) Genel antrepolarda uygulanacak yıllık fiyat tarifesi, Ocak ayı sonuna kadar ilgili Gümrük ve Dış Ticaret Bölge Müdürlüğüne gönderilir; aksi hâlde ilgili antrepoya eşya girişine izin verilmez.

### S80
Bir antrepo işleticisi, her biri **4.500 m²** alana sahip **5 adet** genel antrepo için Gümrük Yönetmeliğinin **527 nci maddesi** kapsamında **yaygın götürü teminat** vermek istemektedir.

Güncel GY 527/2 ve 527/5 hükümleri (ilk 1.000 m² için 3.000.000 TL; sonraki her 1.000 m² için 1.000.000 TL — 1.000 m² altı artışlar 1.000 m²'ye tamamlanır; tek antrepo üst sınırı 40.000.000 TL; 5 ve üzeri antrepoda toplamın %75'i) uyarınca vermesi gereken **toplam yaygın götürü teminat tutarı** kaç TL'dir?

A) 15.000.000
B) 21.000.000
C) 24.375.000
D) 26.250.000
E) 35.000.000

### S81
Gümrük Yönetmeliğinin **516 ncı maddesinin ikinci ve üçüncü fıkraları** uyarınca geçici depolama yerlerinde yapılmak istenen değişiklik taleplerini sonuçlandırmaya yetkili merciler hakkında aşağıdakilerden hangisi doğrudur?

A) Plan değişikliği gerektiren talepler Gümrük Müdürlüğünce, gerektirmeyenler ise Bölge Müdürlüğünce sonuçlandırılır.
B) Hem plan değişikliği gerektiren hem gerektirmeyen tüm talepler Gümrük Müdürlüğünce kesin olarak sonuçlandırılır.
C) Plan değişikliği gerektiren talepler Bölge Müdürlüğünce sonuçlandırılır; aynı bölge içindeki başka bir gümrük müdürlüğüne bağlanma talebi ise Gümrük Müdürlüğünce karara bağlanır.
D) Plan değişikliği gerektirmeyen talepler ilgili Gümrük Müdürlüğünün görüşüyle **Bölge Müdürlüğünce** sonuçlandırılarak Bakanlığa bilgi verilir; **plan değişikliği gerektiren talepler** ile başka bir gümrük müdürlüğüne bağlanma talepleri ise Bölge Müdürlüğünün görüşüyle **Bakanlıkça** sonuçlandırılır.
E) Geçici depolama yerlerinde açılış sonrası hiçbir şekilde plan değişikliği yapılamaz.

### S82
4458 sayılı Gümrük Kanununun **151 inci maddesi** ve Gümrük Yönetmeliğinin **416 ncı maddesi** uyarınca **fiilî ihracat** ve eşyanın Türkiye Gümrük Bölgesini terk ettiği tarih hakkında aşağıdakilerden hangisi doğrudur?

A) İhraç eşyası, ihracat beyannamesinin tescil edildiği anda fiilen ihraç edilmiş sayılır.
B) Deniz ve hava yoluyla çıkışlarda eşyanın Türkiye Gümrük Bölgesini terk ettiği tarih, eşyanın liman veya havalimanındaki geçici depolama yerine alındığı tarihtir.
C) İhraç eşyası, beyannamenin tescili sırasında bulunduğu durum ve niteliğini gümrük kontrolünden çıktığı sırada da aynen muhafaza edip bu hâliyle TGB'yi terk etmesi koşuluyla fiilen ihraç edilmiş sayılır; deniz ve hava yoluyla çıkışlarda eşyanın yüklendiği deniz veya hava taşıtının hareket ettiği tarih TGB'yi terk tarihi olarak kabul edilir.
D) Kara ve demir yoluyla çıkışlarda eşyanın yüklendiği aracın gümrük müdürlüğünden ayrıldığı tarih esas alınır; sınır kapısından fiilen çıkması aranmaz.
E) Dış seferdeki deniz ve hava taşıtlarına kumanya teslimlerinde teslim tarihi değil, seferin varış limanına ulaştığı tarih esas alınır.

### S83
4458 sayılı Gümrük Kanununun **168 inci maddesi** uyarınca, Türkiye Gümrük Bölgesinden ihraç edildikten sonra **üç yıl** içinde yeniden serbest dolaşıma giren eşyaya tanınan **geri gelen eşya muafiyeti** aşağıdakilerden hangisine **uygulanmaz**?

A) Aynen ihraç edildiği durumda olması hâli hariç, hariçte işleme rejimi çerçevesinde Türkiye Gümrük Bölgesinden ihraç edilen eşyaya ve ihracı bir dış ticaret önlemine konu olan eşyaya
B) Kesin ihraç edildikten sonra alıcı tarafından beğenilmediği için 18 ay sonra aynen geri dönen serbest dolaşımdaki sanayi ürününe
C) Mücbir sebep nedeniyle 3 yıllık süre aşılmış ancak gümrük idaresince süre uzatımı verilmiş geri gelen eşyaya
D) Nihai kullanım kapsamında indirimli vergiyle serbest dolaşıma girip ihraç edildikten sonra 2 yıl içinde aynı nihai kullanım amacıyla geri dönen eşyaya
E) Türkiye'nin anlaşmalarla dâhil olduğu gümrük birliği gümrük bölgelerinin diğer bir noktasından ihraç edildikten sonra 1 yıl içinde Türkiye'ye geri dönen eşyaya

### S84
Gümrük Yönetmeliğinin **417 nci maddesi** uyarınca ihracat işlemlerinde **geçici depolama süresi** ve **beyanname kapatma süresi** hakkında aşağıdakilerden hangisi doğrudur?

A) Geçici depolama yerlerine konulmaksızın ihraç edilecek eşyanın beyanname kapatma süresi bir ay olup, Bölge Müdürlüğünce bir ay uzatılabilir.
B) Geçici depolama yerlerine konulmaksızın ihraç edilecek eşyanın beyanname kapatma süresi **iki aydır**; bu süre **gümrük müdürlüklerince** makul sebeplerle en çok **iki ay** uzatılabilir; süresi içinde işlemleri tamamlanmayan beyannameler iptal edilir.
C) İhracat amacıyla geçici depolama yerlerine konulan eşya buralarda üç ay kalabilir ve Gümrükler Genel Müdürlüğünce bir ay daha uzatılabilir.
D) Geçici depolama yerlerine konulmaksızın ihraç edilecek eşyanın beyanname kapatma süresi sınırsızdır.
E) İhracat beyannamesi kapatma süresini uzatmaya ilgili İhracatçı Birliği yetkilidir.

### S85
Gümrük Yönetmeliğinin **415 inci maddesinin ikinci fıkrası** uyarınca, aşağıdakilerden hangisi ihracatta gümrük beyannamesi yerine kullanılabilen belgeler arasında **yer almaz**?

A) Sözlü beyan formu
B) ATA Karnesi
C) CPD Karnesi
D) Form 302 belgesi
E) Proforma fatura

### S86
Gümrük Yönetmeliğinin **Ek-14** sayılı listesinde yer alan **4 haneli ihracat rejim kodlarına** göre;
- **1040** kodu,
- **1023** kodu

sırasıyla hangi işlemleri ifade etmektedir?

A) 1040: Muafiyete tabi olarak serbest dolaşıma giren eşyanın kesin ihracatı · 1023: Hariçte işleme rejimi kapsamında geçici ihraç edilen eşyanın kesin ihracatı
B) 1040: **Muafiyete tabi olmadan** serbest dolaşım ile eş zamanlı yurt içi kullanıma giren eşyanın kesin ihracatı · 1023: **İhraç edildiği şekli ile geri gelmek üzere geçici ihraç edilen** eşyanın kesin ihracatı
C) 1040: Daha önce bir rejime tabi tutulmamış eşyanın kesin ihracatı · 1023: Antrepo rejimi sonrası kesin ihracat
D) 1040: Dahilde işleme rejimi şartlı muafiyet kapsamında kesin ihracat · 1023: Geçici ithalat rejimi sonrası kesin ihracat
E) 1040: Muafiyete tabi olmadan serbest dolaşıma giren eşyanın geçici ihracatı · 1023: Hariçte işleme rejimi kapsamında geçici ihracat

### S87
4458 sayılı Gümrük Kanununun **108 inci maddesi** uyarınca **dahilde işleme rejimi (DİR)** kapsamında aşağıdakilerden hangisi **"işleme faaliyetleri"** tanımı içinde **yer almaz**?

A) Eşyanın montajı, kurulması ve diğer eşya ile birleştirilmesi dâhil olmak üzere işçiliğe tabi tutulması
B) Eşyanın işlenmesi
C) Eşyanın yenilenmesi ve düzenli hâle getirilmesi dâhil olmak üzere tamir edilmesi
D) Eşyanın hiçbir fiziksel veya kimyasal işleme tabi tutulmaksızın yalnızca gümrük antreposunda uzun süreli depolanıp muhafaza edilmesi
E) İşleme sırasında tamamen veya kısmen tüketilseler dahi, işlem görmüş ürünler içinde bulunmayan ancak bu ürünlerin üretilmesini sağlayan veya kolaylaştıran önceden belirlenmiş bazı eşyanın kullanılması

### S88
4458 sayılı Gümrük Kanununun **108 ila 115 inci maddeleri** uyarınca **dahilde işleme rejiminde** kullanılan kavramlar hakkında aşağıdakilerden hangisi doğrudur?

A) İşleme faaliyetleri sonucunda elde edilen ve belge/izin kapsamındaki ana ihraç ürününe "ikincil işlem görmüş ürün" denir.
B) Şartlı muafiyet sisteminde serbest dolaşımda bulunan eşya kullanılır ve ihracatta ödenmiş vergiler geri verilir.
C) Geri ödeme sisteminde serbest dolaşımda olmayan eşya vergileri teminata bağlanarak geçici ithal edilir.
D) Eşdeğer eşya kullanımında işlem görmüş ürünlerin ithal eşyasından elde edilmesinden önce ihraç edilmesine (önceden ihracat) hiçbir koşulda izin verilmez.
E) İşlem görmüş ürünlerin üretiminde ithal eşyasının yerine kullanılan serbest dolaşımda bulunan eşyaya **eşdeğer eşya**, işleme faaliyeti sonucunda elde edilen asıl ürün dışındaki yan ürünlere ise **ikincil işlem görmüş ürün** denir.

### S89
Serbest dolaşıma girmiş olsaydı **200.000 TL** ithalat vergisine tabi olacak bir iş makinesi, **kısmi muafiyet suretiyle geçici ithalat rejimi** kapsamında Türkiye Gümrük Bölgesinde **4 ay 10 gün** kalacaktır.

4458 sayılı Gümrük Kanununun **133 üncü maddesinin birinci fıkrası** uyarınca (her ay için %3, bir aydan daha az süreler tam ay sayılır) bu makine için tahsil edilecek toplam ithalat vergisi kaç TL'dir?

A) 24.000
B) 26.000
C) 30.000
D) 36.000
E) 60.000

### S90
2009/15481 sayılı Bakanlar Kurulu Kararının **43 ve 44 üncü maddeleri** ile 4458 sayılı Gümrük Kanununun **128 ila 130 uncu maddeleri** uyarınca **geçici ithalat rejimi** hakkında aşağıdakilerden hangisi **söylenemez**?

A) Geçici ithalat rejimi kapsamındaki ticari kullanıma mahsus hava taşıtları dahi izin süresi içerisinde hiçbir suretle bir başka hava yolu şirketine kiralanamaz.
B) Geçici ithalat rejimi kapsamındaki eşya kural olarak kiralanamaz, ödünç verilemez, bir başkasının kullanımına bırakılamaz ve satılamaz.
C) Eşyanın geçici ithalat rejimi altında kalma süresi, özel süreler ve uzatılmış süreler hariç olmak üzere azami yirmi dört aydır.
D) İthal eşyası ile ilgili ayniyet tespitinin mümkün olmadığı hâllerde kural olarak geçici ithalat rejiminin kullanılmasına izin verilmez.
E) Geçici ithalat rejimi, serbest dolaşıma girmemiş eşyanın olağan yıpranma dışında herhangi bir değişikliğe uğramaksızın yeniden ihracına olanak sağlayan rejimdir.

### S91
Gümrük Yönetmeliğinin **3 üncü maddesi**, Geçici İthal Edilen Kara Taşıtlarına İlişkin Tebliğ ve ticari kiralama yoluyla yapılacak geçici ihracat hükümleri birlikte değerlendirildiğinde aşağıdakilerden hangisi doğrudur?

A) Gümrüklerden Geçiş Karnesi (CPD), yalnızca deniz taşıtları için düzenlenen bir taşıma senedidir.
B) Ticari kiralama yoluyla yapılacak geçici ihracatta süre en fazla 6 ay olup hiçbir şekilde uzatılamaz.
C) CPD Karnesi teminat hükmünde olmayıp her girişte ayrıca nakit teminat yatırılması zorunludur.
D) Ticari kiralama yoluyla geçici ihracatta süre uzatımına yalnızca Ticaret Bakanlığı Gümrükler Genel Müdürlüğü yetkilidir.
E) **Gümrüklerden Geçiş Karnesi (CPD)**, ticari ve özel kullanıma mahsus kara taşıtları için ulusal ve uluslararası kefil kuruluşlarca verilen teminat hükmünde belgedir; **ticari kiralama** yoluyla yapılacak geçici ihracatta ise süre GK 168'deki **3 yılı** aşamaz ancak bitiminden önce başvurulması kaydıyla ilgili gümrük müdürlüğünce sözleşme süresi kadar uzatılabilir.

### S92
4458 sayılı Gümrük Kanununun **123 ila 127 nci maddeleri (Gümrük Kontrolü Altında İşleme Rejimi — GKAİR)** ile **135 ila 148 inci maddeleri (Hariçte İşleme Rejimi — HİR)** hakkında aşağıdakilerden hangisi **yanlıştır**?

A) Hariçte işleme rejimi, serbest dolaşımda olmayan eşyanın işlenmek üzere Türkiye Gümrük Bölgesi dışına geçici ihraç edilmesini ve işlem görmüş ürünlerin ihraç vergilerinden muaf olarak çıkışını düzenler.
B) Hariçte işleme rejiminde, tamir amacıyla geçici ihraç edilen eşyanın yerine ikame ürün ithal edilmesine olanak tanıyan usule standart değişim sistemi denir.
C) Gümrük kontrolü altında işleme rejimi, serbest dolaşıma girmemiş eşyanın TGB'de niteliğini veya durumunu değiştiren işlemlere tabi tutulmasından sonra elde edilen ürünlerin kendi tabi olduğu ithalat vergileri üzerinden serbest dolaşıma girmesine imkân tanır.
D) Hariçte işleme rejiminde geçici ihracat eşyasının serbest dolaşımda bulunması esastır.
E) Hariçte işleme rejiminde, üçgen trafik kapsamında geçici ihracat işleminin yapıldığı gümrük idaresinden farklı bir gümrük idaresinden ithalat gerçekleştirilebilir.

### S93
4458 sayılı Gümrük Kanununun **167 nci maddesi** uyarınca gümrük vergilerinden muaf olarak serbest dolaşıma sokulabilecek eşya kapsamında aşağıdakilerden hangisi **yer almaz**?

A) Cumhurbaşkanının zat ve ikametgâhı için gelen eşya
B) Türkiye'de yerleşik bir ticari şirketin yeniden satış amacıyla yurt dışından toplu olarak ithal ettiği lüks tüketim malları
C) Mütekabiliyet esasına göre ithal edilen diplomatik eşya
D) Kriz hâllerinde zarar görenlere gönderilen eşya
E) Eğitim, bilim ve kültürel amaçlı eşya ile bilimsel alet ve cihazlar

### S94
**07.01.2026 tarihli ve 33130 sayılı Resmî Gazete** ile değişik (yürürlük **06.02.2026**) **2009/15481 sayılı Bakanlar Kurulu Kararının 62 nci maddesinin birinci fıkrası** uyarınca; gerçek bir kişiye doktor reçetesi veya sağlık kurulu raporu kapsamında **Avrupa Birliği dışındaki bir ülkeden** hızlı kargo yoluyla gelen, kıymeti **1.000 Avro** olan ve ÖTV Kanunu eki (IV) sayılı listede yer almayan ilaç için tahsil edilecek **tek ve maktu gümrük vergisi** kaç Avro'dur?

A) 200
B) 300
C) 500
D) 600
E) 800

### S95
**2009/15481 sayılı Bakanlar Kurulu Kararının 61 inci maddesi** ve **Ek-9 (Yolcu Beraberi Kişisel Eşya Listesi)** uyarınca, yurt dışından gelen bir yolcunun muafiyet kapsamına ilişkin aşağıdakilerden hangisi **yanlıştır**?

A) 18 yaşından büyük bir yolcu beraberinde en fazla **50 adet puro** getirebilir.
B) 18 yaşından büyük bir yolcu beraberinde en fazla **5 adet cilt bakım ürünü ve makyaj malzemesi** getirebilir.
C) 15 yaşından küçük yolcular için yolcu beraberi hediyelik eşya muafiyet üst sınırı **430 Avro** olarak uygulanır.
D) Ek-9 (A) bölümü kapsamındaki tüketim maddeleri yalnızca yolcu beraberinde getirilebilir; Ek-9 (B) bölümü kapsamındaki eşya ise yolcunun gelişinden 1 ay önce veya 3 ay sonra da getirilebilir.
E) Kolonya, parfüm, lavanta, esans veya losyon için toplam 600 ml'yi aşmamak kaydıyla muafiyet uygulanır (örneğin 3×150 ml parfüm + 100 ml kolonya = 550 ml muaftır).

### S96
**19.11.2026** tarihinde duyurulan **Ticaret Bakanlığı 2026/12 sayılı Genelgesi** ve **2009/15481 sayılı Karar md. 97** (deniz ve hava ulaştırmacılığı gümrük muafiyeti) hakkında aşağıdakilerden hangisi doğrudur?

A) 2014/17 sayılı Genelge yürürlükte bırakılmış, yalnızca eski kodlara ek yapılmıştır.
B) Yolcu taşımacılığında kullanılacak hava taşıtlarında koltuk kapasitesi en az 50 olmak zorundadır.
C) `97DNZ` koduyla ithal edilen eşya için ayrıca `DENTV` kodu da zorunlu olarak birlikte kullanılır.
D) **2014/17 sayılı Genelge mülga edilmiş**, 5 yeni BİLGE muafiyet kodu (`97DNZ`, `BK97A`, `BK97B`, `BK972`, `97AKS`) getirilmiş, `97DNZ` ile `DENTV` kodlarının birlikte kullanılamayacağı düzenlenmiş ve yolcu hava taşıtlarında en az **20 koltuk** şartı teyit edilmiştir.
E) Yük taşımacılığında kullanılacak hava taşıtları için de en az 20 koltuk şartı aranmaktadır.

### S97
4458 sayılı Gümrük Kanununun **156 ncı maddesi** ve Gümrük Yönetmeliğinin **424 üncü maddesi** uyarınca **serbest bölgeler** hakkında aşağıdakilerden hangisi doğrudur?

A) Eşyanın serbest bölgelerde kalabileceği süre en fazla beş yıl olup, serbest bölge statü belgesi bölge müdürlüğünce düzenlenir.
B) Eşyanın serbest bölgelerde kalabileceği süre **sınırsızdır**; Türkiye Gümrük Bölgesinden serbest bölgeye gönderilen veya serbest bölgeden TGB'ye sokulan eşyanın serbest dolaşımda olup olmadığının tevsiki amacıyla ilgilinin talebi üzerine gümrük idaresince **Statü Belgesi** düzenlenir.
C) Serbest bölgeye konulan serbest dolaşımda olmayan eşyaya mutat elleçleme işlemi yapılabilmesi için her defasında Bakanlık izni gerekir.
D) Eşyanın serbest bölgelerde kalabileceği süre en fazla üç yıldır.
E) Serbest bölgede bulunan serbest dolaşımda olmayan eşya hiçbir hâlde dahilde işleme rejimine tabi tutulamaz.

### S98
4458 sayılı Gümrük Kanununun **84 ila 92 nci maddeleri** ve **Gümrük Genel Tebliği (Transit Rejimi) Seri No: 4** uyarınca NCTS sistemindeki referans numaraları hakkında aşağıdakilerden hangisi doğrudur?

A) **GRN**, teminat gümrük idaresince kabul edilen kapsamlı teminat mektubu için sistem tarafından verilen **teminat referans numarası**; **LRN**, transit beyanı verilerinin hareket gümrük idaresine elektronik iletimi üzerine verilen yerel referans numarası; **MRN**, hareket gümrük idaresince kabul edilen beyannameye verilen ana referans numarasıdır.
B) GRN, varış gümrük idaresince transit işleminin kapatılması üzerine verilen ibra numarasıdır.
C) MRN, teminat gümrük idaresince kapsamlı teminata verilen teminat referans numarasıdır.
D) LRN, yalnızca denizyolu taşımacılığında liman işletmesi tarafından verilen konşimento numarasıdır.
E) Transit beyanı her hâlükârda varış gümrük idaresine verilir ve MRN varış idaresince üretilir.

### S99
**Gümrük Genel Tebliği (Gümrük İşlemleri) Seri No: 149** uyarınca menşe ispat ve dolaşım belgelerinin basım, dağıtım, satış ve onayında yetkilendirilen kuruluşlar ile **Gümrük Yönetmeliği md. 34 ve Ek-5** kapsamında **56.01** tarife pozisyonundaki vatka/tekstil ürününün tercihli olmayan menşe kazanma kuralı aşağıdakilerden hangisinde doğru verilmiştir?

A) Yalnızca TOBB ve TİM · İplikten imalat
B) TOBB, TİM ve Gümrük Müşavirleri Dernekleri · Tarife pozisyonu değişikliği
C) TOBB, UND ve Türk Eximbank · Liflerden imalat
D) Yalnızca TOBB ve TESK · İmalatın tamamlanması
E) **TOBB, TESK ve TİM** · **Liflerden imalat**

### S100
4458 sayılı Gümrük Kanununun **9 uncu maddesi (BTB)**, **Gümrük İşlemlerinin Kolaylaştırılması Yönetmeliği (YYS)**, **27.11.2026 tarihli 12025 sayılı CB Kararı** ve **Onaylanmış Kişi Statü Belgesi (OKSB)** düzenlemeleri birlikte değerlendirildiğinde aşağıdakilerden hangisi **yanlıştır**?

A) Bağlayıcı Tarife Bilgisi (BTB), verildiği tarihten itibaren altı yıl süreyle geçerlidir.
B) Yetkilendirilmiş Yükümlü Sertifikası (YYS) sahiplerinin yerinde incelemeye konu koşulları karşılayıp karşılamadığı, sertifikanın düzenlendiği tarihten itibaren her beş yılda bir yerinde izleme ile tespit edilir.
C) Onaylanmış Kişi Statü Belgesi (OKSB) sahipleri, eşyanın belge kontrolüne ve fiziki muayeneye tabi tutulmadan teslim edildiği **yeşil hat** uygulamasından doğrudan yararlanırlar.
D) 27.11.2026 tarihli 12025 sayılı CB Kararı ile AB-Türkiye Gümrük İşbirliği Komitesinin **1/2026 sayılı YYS (AEO) Karşılıklı Tanıma Kararı** onaylanmıştır.
E) AB ile YYS karşılıklı tanıma kolaylıklarından yararlanabilmek için tarafların bildirimini izleyen ay başının gelmesi ve firmaların YYS E-Başvuru Sisteminde veri paylaşım onayı vermesi gerekir.

---

## ÇÖZÜMLÜ CEVAP ANAHTARI

### Hızlı Cevap Tablosu (S1–S100)

| Soru | Cevap | Soru | Cevap | Soru | Cevap | Soru | Cevap | Soru | Cevap |
|---:|:---:|---:|:---:|---:|:---:|---:|:---:|---:|:---:|
| **S1** | B | **S21** | E | **S41** | D | **S61** | C | **S81** | D |
| **S2** | D | **S22** | B | **S42** | E | **S62** | D | **S82** | C |
| **S3** | A | **S23** | A | **S43** | B | **S63** | E | **S83** | A |
| **S4** | E | **S24** | D | **S44** | C | **S64** | A | **S84** | B |
| **S5** | C | **S25** | C | **S45** | A | **S65** | B | **S85** | E |
| **S6** | C | **S26** | A | **S46** | C | **S66** | D | **S86** | B |
| **S7** | B | **S27** | D | **S47** | B | **S67** | E | **S87** | D |
| **S8** | D | **S28** | E | **S48** | E | **S68** | C | **S88** | E |
| **S9** | E | **S29** | B | **S49** | A | **S69** | A | **S89** | C |
| **S10** | A | **S30** | C | **S50** | D | **S70** | B | **S90** | A |
| **S11** | D | **S31** | A | **S51** | B | **S71** | A | **S91** | E |
| **S12** | A | **S32** | C | **S52** | A | **S72** | B | **S92** | A |
| **S13** | C | **S33** | E | **S53** | D | **S73** | C | **S93** | B |
| **S14** | B | **S34** | B | **S54** | E | **S74** | E | **S94** | D |
| **S15** | E | **S35** | D | **S55** | C | **S75** | D | **S95** | C |
| **S16** | C | **S36** | B | **S56** | A | **S76** | E | **S96** | D |
| **S17** | E | **S37** | A | **S57** | C | **S77** | C | **S97** | B |
| **S18** | A | **S38** | D | **S58** | B | **S78** | A | **S98** | A |
| **S19** | D | **S39** | C | **S59** | D | **S79** | B | **S99** | E |
| **S20** | B | **S40** | E | **S60** | E | **S80** | D | **S100** | C |

*(Şık Dağılımı: **20 A · 20 B · 20 C · 20 D · 20 E**)*

---

### Ayrıntılı Çözümler (S1–S50)

**S1 — Cevap: B**
`ev-ler-imiz-den` sözcüğünde yalnızca çekim ekleri (çoğul `-ler`, iyelik `-imiz`, ayrılma hâli `-den`) vardır; yapım eki yoktur. Diğer şıklarda `göz-cü`, `çiz-im`, `doğru-luk`, `tuz-lu` yapım eki almıştır.

**S2 — Cevap: D**
"Yeni mevzuat değişikliklerini eksiksiz öğrenmek **maksadıyla** seminere katıldı." cümlesinde eylemin yapılma amacı belirtilmiştir (**amaç-sonuç**). A ve E neden-sonuç, B koşul-sonuç, C zaman/neden ilişkisi içerir.

**S3 — Cevap: A**
"Son vermek" deyimi içinde **"verdi"** sözcüğü **"sona erdirmek, ortadan kaldırmak"** anlamında kullanılmıştır.

**S4 — Cevap: E**
Parçada renkler, biçimler, koku ve manzara ayrıntılarıyla gözlem gücüne dayanarak okuyucunun zihninde resim çizildiği için ağır basan anlatım biçimi **betimleme**dir.

**S5 — Cevap: C**
A, B, D ve E şıklarında noktalı virgül cümle içinde virgüllerle ayrılmış **tür ve takımları** birbirinden ayırmak için kullanılmıştır. C şıkkında ("At ölür, meydan kalır; yiğit ölür, şan kalır.") ise ögeleri arasında virgül bulunan **sıralı cümleleri** birbirinden ayırma görevindedir.

**S6 — Cevap: C** *(Python doğrulamalı)*
16.20 − 09.45 hesabında 20 dakikadan 45 dakika çıkmayacağı için 1 saat (60 dk) ödünç alınır: 15.80 − 09.45 = **6 saat 35 dakika**.

**S7 — Cevap: B** *(Python doğrulamalı)*
$2^5 = 32$, $3^3 = 27$, $4^2 = 16$, $5^0 = 1$. İşlem: $32 + 27 - 16 + 1 = \mathbf{44}$.

**S8 — Cevap: D** *(Python doğrulamalı)*
Elektronik: $360 \times \frac{1}{4} = 90$; Tekstil: $360 \times \frac{1}{3} = 120$; Kırtasiye: $360 \times \frac{1}{6} = 60$. Toplam $90 + 120 + 60 = 270$ koli. Kalan kozmetik: $360 - 270 = \mathbf{90}$ koli.

**S9 — Cevap: E** *(Python doğrulamalı)*
Kısa kenar $x$, uzun kenar $3x$ olsun. Çevre: $2(x + 3x) = 8x = 96 \Rightarrow x = 12\text{ m}$, uzun kenar $= 36\text{ m}$. Alan: $12 \times 36 = \mathbf{432\text{ m}^2}$.

**S10 — Cevap: A** *(Python doğrulamalı)*
İlk %20 indirim: $2.500 \times 0,80 = 2.000\text{ TL}$. İkinci %10 indirim: $2.000 \times 0,90 = \mathbf{1.800\text{ TL}}$.

**S11 — Cevap: D**
29 Nisan 1916 tarihli **Kut'ül Amare Zaferi**, I. Dünya Savaşı'nda **Irak Cephesi**'nde Halil (Kut) Paşa komutasındaki Osmanlı birliklerince kazanılmıştır.

**S12 — Cevap: A**
**"Manda ve himaye kabul olunamaz."** kararı ilk kez **Erzurum Kongresi**'nde (23 Temmuz – 7 Ağustos 1919) alınmış, Sivas Kongresi'nde ise kesin olarak yeniden teyit edilip tüm yurda mal edilmiştir.

**S13 — Cevap: C**
Lozan Barış Antlaşması ile **kapitülasyonlar** her türlü sonucuyla kesin olarak kaldırılmıştır. Boğazlar Komisyonu 1936 Montrö Sözleşmesiyle, Hatay sorunu 1939'da, Musul sorunu 1926 Ankara Antlaşmasıyla sonuçlanmıştır.

**S14 — Cevap: B**
Türk Tarih Kurumunun kurulması (1931) **Milliyetçilik** ilkesiyle doğrudan ilgilidir; diğer dört şık **Laiklik** ilkesi doğrultusunda gerçekleştirilmiştir.

**S15 — Cevap: E**
Birinci Beş Yıllık Sanayi Planı'nın finansmanı ve sanayi (özellikle dokuma/tekstil) işletmelerinin kurulması amacıyla 1933 yılında **Sümerbank** kurulmuştur.

**S16 — Cevap: C**
1982 Anayasası'na göre **mülkiyet hakkı** (md. 35), "Kişinin Hakları ve Ödevleri" bölümünde düzenlenir; A, B, D ve E şıkları ise "Siyasi Haklar ve Ödevler" (md. 66–74) bölümündedir.

**S17 — Cevap: E**
1982 Anayasası md. 89/3 uyarınca TBMM, Cumhurbaşkanınca geri gönderilen kanunu **üye tamsayısının salt çoğunluğu (301)** ile aynen kabul ederse kanun Cumhurbaşkanınca yayımlanır.

**S18 — Cevap: A**
1982 Anayasası md. 104/17 uyarınca Anayasanın İkinci Kısmının Birinci ve İkinci Bölümlerinde yer alan **temel haklar, kişi hakları ve ödevleri** ile Dördüncü Bölümde yer alan **siyasi haklar ve ödevler** olağan dönem Cumhurbaşkanlığı kararnamesiyle **düzenlenemez** (yalnız Üçüncü Bölümdeki sosyal ve ekonomik haklar düzenlenebilir).

**S19 — Cevap: D**
1982 Anayasası md. 146–147 uyarınca Anayasa Mahkemesi **15 üyeden** oluşur (12'sini Cumhurbaşkanı, 3'ünü TBMM seçer) ve üyeler **12 yıl** için seçilir (bir kimse iki defa seçilemez).

**S20 — Cevap: B**
1982 Anayasası md. 79 uyarınca Yüksek Seçim Kurulu **7 asıl ve 4 yedek üyeden** (altısı Yargıtay, beşi Danıştay Genel Kurullarınca kendi üyeleri arasından seçilir) oluşur; Kurulun kararları **kesindir**, aleyhine başka bir mercie başvurulamaz.

**S21 — Cevap: E**
**GK md. 3/2-a** uyarınca gümrük müdürlükleri, Gümrükler Genel Müdürlüğü, tasfiye işletme müdürlükleri ve gümrük ve dış ticaret bölge müdürlükleri gümrük idaresi kapsamında sayılır; **gümrük saymanlık müdürlükleri** Hazine ve Maliye Bakanlığı taşra teşkilatına bağlı olup gümrük idaresi sayılmaz.

**S22 — Cevap: B**
**GK md. 3/7** uyarınca **"gümrük statüsü"**, eşyanın Türkiye Gümrük Bölgesinde serbest dolaşıma girmiş olup olmadığı yönünden durumunu ifade eder.

**S23 — Cevap: A**
**GK md. 35/A-1** uyarınca TGB'nin karasuları veya hava sahasından gümrük bölgesi içinde **durmaksızın geçen** taşıt araçları ile taşınan eşya için özet beyan verilmez. Özet beyan eşyanın TGB'ye getirilmesinden önce, kural olarak veri işleme tekniğiyle giriş gümrük idaresine verilir (elektronik erişim varsa başka idareye verilmesine veya bildirime izin verilebilir).

**S24 — Cevap: D**
**GY md. 76/3** uyarınca, GK 46/2 sürelerinin (denizyolu 45 gün, diğer yollar 20 gün) uzatımında gerekçe belirtme şartı **"elli günü aşan"** değil **"bir ayı aşan"** süre uzatım taleplerinde aranır! D şıkkı meşhur "50 gün" tuzağını barındırdığı için söylenemez.

**S25 — Cevap: C**
**GK md. 57/1-b** uyarınca, hak sahibinin henüz başvurusu bulunmadığı hâlde eşyanın fikri ve sınaî mülkiyet haklarını ihlal ettiğine dair açık deliller varsa gümrük idaresi hak sahibinin başvuruda bulunabilmesini teminen eşyayı resen **3 iş günü** süreyle alıkoyabilir veya işlemlerini durdurabilir.

**S26 — Cevap: A**
**GK md. 57/5** uyarınca yolcuların kendi kullanımlarına mahsus kişisel eşya ile ticari mahiyette olmayan ve muafiyet sınırları içinde kalan hediyelik eşya için 57 nci madde hükümleri **uygulanmaz** (kapsam dışıdır). B, C, D ve E şıkları GK 57/4–6 ile tam uyumludur.

**S27 — Cevap: D**
**GK md. 61 ve 70–71** uyarınca beyannamenin tescili için eşyanın gümrüğe sunulmuş olması ve beyannamenin 60 ıncı madde şartlarına uygun bulunması gerekir. Tescil tek başına eşyayı serbest dolaşıma sokmaz; tescille vergi/önlem tarihi sabitlenir.

**S28 — Cevap: E**
**GK md. 73/2** uyarınca beyan sahibine eşyanın muayene edileceğinin bildirilmesi, bilgilerin yanlış olduğunun idarece tespiti veya eşyanın teslimi sonrasında düzeltme yapılamaz; ayrıca düzeltme beyanname kapsamı dışındaki başka bir eşyayı kapsayamaz. E şıkkında bu yasakların hiçbiri gerçekleşmediği için aynı eşyaya ilişkin düzeltme talebine izin verilebilir.

**S29 — Cevap: B**
**GK md. 74/2** uyarınca eşyanın TGB'ye getirilmeden serbest dolaşıma girişine ilişkin usul ve esasları belirlemeye **Cumhurbaşkanı** yetkilidir; hava taşıtlarının TGB'ye getirilmeksizin serbest dolaşıma girişinde Sivil Havacılık Genel Müdürlüğünce düzenlenen **Teknik Uygunluk Belgesi** ve Ulaştırma ve Altyapı Bakanlığının uygun görüşü aranır.

**S30 — Cevap: C**
**GY md. 205** uyarınca serbest dolaşıma girişte ticaret politikası önlemleri, İGV ve diğer mali yükümlülüklerin uygulanmasında kural olarak **serbest dolaşıma giriş beyannamesinin tescil tarihi** (**11.03.2027**) esas alınır.

**S31 — Cevap: A**
**GK md. 77** uyarınca nihai kullanım kapsamında serbest dolaşıma giren eşyanın gümrük gözetimi; indirimli/sıfır vergi koşullarının **ortadan kalkması**, ihraç, imha veya başka amaçla kullanım izni üzerine vergilerin ödenmesiyle sona erer. Koşulların **devam etmesi** gümrük gözetimini sona erdirmez.

**S32 — Cevap: C**
**GK md. 79** uyarınca serbest dolaşıma girmiş eşyanın bu statüyü kaybettiği hâllerden biri, serbest dolaşıma giriş beyannamesinin iptal edilmesi ya da GK 213 (kusurlu/sözleşmeye aykırı eşya) gibi hükümlerle vergilerinin geri verilmesi/kaldırılması şartıyla ihraç edilmesidir.

**S33 — Cevap: E**
**04.12.2026 / 33450 R.G.** ile değişik **Sonradan Kontrol ve Riskli İşlemlerin Kontrolü Yönetmeliği** ile eşyanın tesliminden sonra gümrük beyannamesi ve ilgili belgelerin Genel Müdürlük ya da bölge müdürlüğü kontrol şubelerince incelenmesi **"ikincil kontrol"** olarak tanımlanmıştır.

**S34 — Cevap: B**
**04.12.2026 / 33450 R.G.** Yönetmelik değişikliği uyarınca yıllık kontrol programları yalnızca GGM onayıyla değil, Bakan Yardımcısı başkanlığında yılda en az 1 kez toplanan **Sonradan Kontrol Komisyonunun olumlu görüşü ve Bakan onayıyla** yürürlüğe girer. A, C, D ve E şıkları güncel yönetmelikle tam uyumludur.

**S35 — Cevap: D**
**GK md. 14/3** uyarınca posta ile taahhütlü gönderilen yazılı başvurularda postaya verildiği tarih gümrük idaresine verilme tarihi sayılır. (GK 13: belge saklama **5 yıl**; GK 14/1: resmî tatile rastlarsa **ilk iş gününün** mesai saati sonunda biter; GK 14/2: tekabül eden gün yoksa **o ayın son günü** biter.)

**S36 — Cevap: B**
**GK md. 24/1** uyarınca satış bedeli yönteminde Türkiye'ye ihraç amacıyla yapılan satışta fiilen ödenen/ödenecek fiyat esastır; **ihraç ülkesinin iç piyasa fiyatı** GK 24 koşulu olmadığı gibi GK 26/2 uyarınca son yöntemde dahi yasak kıymet esasıdır.

**S37 — Cevap: A**
**GK md. 25–26** uyarınca ikincil yöntemlerin zorunlu sırası: **(1) Aynı eşyanın satış bedeli → (2) Benzer eşyanın satış bedeli → (3) İndirgeme yöntemi → (4) Hesaplanmış kıymet yöntemi → (5) Son yöntem** şeklindedir.

**S38 — Cevap: D**
**GK md. 26/2-b** uyarınca son yöntem uygulanırken *"gümrük idaresinin tespit ettiği iki alternatif kıymetten yüksek olanının esas alınması"* **yasaktır** (kullanılamaz). İndirgeme ile hesaplanmış kıymet yönteminin sırası ise beyan sahibinin yazılı talebi ve idarenin uygun bulmasıyla değiştirilebilir (GK 25/1).

**S39 — Cevap: C** *(Python doğrulamalı)*
**GK md. 27** gereği eklenenler: FOB ($40.000) + yurt dışı navlun ($3.200) + sigorta ($800) + ambalaj ($500) + satış komisyonu ($1.500) = **46.000 $**. **GK md. 27/1-a-i & md. 28** gereği satın alma komisyonu ($1.000) ve ithal sonrası kurulum/montaj gideri ($2.000) gümrük kıymetine **eklenmez**.

**S40 — Cevap: E**
**GK md. 28** uyarınca Türkiye'de çoğaltma hakkı ödemeleri (I), satın alma komisyonları (II) ve Türkiye'de ödenecek ithalat vergileri (IV) fiyattan ayırt edilebilmek şartıyla kıymete **dâhil edilmez**. Giriş limanına kadar taşıma ve sigorta giderleri (III) ise GK 27/1-e gereği kıymete **dâhil edilir**.

**S41 — Cevap: D** *(Python doğrulamalı)*
**GK md. 30** uyarınca yabancı paralar, gümrük yükümlülüğünün başladığı tarihte geçerli **TCMB döviz satış kuru** üzerinden TL'ye çevrilir: $12.500 \times 38,40 = \mathbf{480.000\text{ TL}}$.

**S42 — Cevap: E**
**GY md. 43 ve 55** uyarınca memur/idareci olma, yasal ortaklık, işçi-işveren ilişkisi ve %5 veya daha fazla oy hakkı/hissenin üçüncü kişinin elinde bulunması ilişki hâlidir. Yalnızca aynı sektörde faaliyet gösteren bağımsız iki şirket arasında ilişki kabul edilmez.

**S43 — Cevap: B**
**GY md. 53** uyarınca kıymet unsurları yükümlülük başladıktan sonra belli olacak eşya, sürekli akış hâlindeki eşya vb. istisnai kıymetle beyan edilebilir; tamamlayıcı beyan kıymet unsurlarının tahakkuk ettiği ayı **takip eden ayın 26'ncı günü** akşamına kadar verilir.

**S44 — Cevap: C**
**GK md. 32/1–2** uyarınca brüt ağırlık eşya + tüm ambalaj ve kapların ağırlığıdır; net ağırlık veya sadece ağırlık eşyanın kendi ağırlığıdır. Brüt ağırlık üzerinden vergiye tabi eşya ambalajsız gelirse bulunduğu hâldeki ağırlığı üzerinden vergilendirilir.

**S45 — Cevap: A**
**GK md. 197/2** uyarınca gümrük vergilerinin genel tebliğ zamanaşımı süresi beş yıl değil **üç yıldır** (ceza davası açılmış daha uzun TCK zamanaşımı istisnası saklıdır).

**S46 — Cevap: C** *(Python doğrulamalı)*
**GK md. 198/1** uyarınca 30 gün uzatılan süre için 6183/48 uyarınca tecil faizi alınır. **27.11.2026 / 33443 R.G. Tahsilat C-10** ile güncel yıllık tecil faizi **%29**'dur:
$$\text{Tecil Faizi} = 120.000 \times \frac{29}{100} \times \frac{30}{360} = \mathbf{2.900\text{ TL}}$$
*(Not: 3.840 TL çeldiricisi aylık %3,2 gecikme zammı tuzağıdır.)*

**S47 — Cevap: B**
**27.11.2026 / 33443 R.G.**'de yayımlanan 12028 sayılı CB Kararı ile aylık gecikme zammı %3,7'den **%3,2**'ye, Tahsilat Genel Tebliği (Seri: C Sıra No: 10) ile yıllık tecil faizi %39'dan **%29**'a indirilmiştir.

**S48 — Cevap: E**
**GK md. 211–212** uyarınca genel geri verme/kaldırma başvuru süresi tebliğden itibaren **3 yıl**, beyannamenin iptali hâlinde ise (GK md. 212) **gümrük beyannamesinin iptal edilmesi amacıyla müracaatta bulunulması için öngörülen süreler** (örneğin GY md. 124/2 kapsamındaki yanlışlıkla vergili beyanname iptalinde **3 ay**) içerisindedir — beş yıl değildir.

**S49 — Cevap: A**
**GK md. 213/4** uyarınca kusurlu veya sözleşme hükümlerine aykırı eşyaya ilişkin geri verme veya kaldırma başvurusu, vergilerin yükümlüye tebliği tarihinden itibaren **bir yıl** içinde yapılır.

**S50 — Cevap: D** *(Python doğrulamalı)*
**10.12.2026 / 33456 R.G. — Seri No: 219 Tebliğ (Yürürlük 01.01.2027)** ile GY 500/1 yetki sınırları:
- **6.046.000 TL'ye kadar:** Gümrük Müdürlüğü
- **6.046.000 TL'den 60.587.000 TL'ye kadar:** **Gümrük ve Dış Ticaret Bölge Müdürlüğü**
- **60.587.000 TL üzeri:** Ticaret Bakanlığı
18.500.000 TL tutarı ikinci dilimde yer aldığından yetkili merci **Gümrük ve Dış Ticaret Bölge Müdürlüğü**dür.

### Ayrıntılı Çözümler (S51–S100)

**S51 — Cevap: B**
**GY md. 495/1-ç** uyarınca Hükümetçe belli edilecek Millî Esham ve Tahvilât, teminatın kabul edilmesine en yakın borsa cetvelleri üzerinden %15 fazlasıyla değil **%15 noksanıyla** değerlendirilir. A, C, D ve E şıkları GY 493 ve 495 ile tam uyumludur.

**S52 — Cevap: A**
**GK md. 216/1** Anayasa Mahkemesinin **22.07.2025 tarihli (E.: 2023/165, K.: 2025/165)** kararıyla iptal edilmiştir. Yürürlükteki **GK md. 216/2** uyarınca geri verme kararının tebliğ edildiği tarihten itibaren **dört ay** içinde idarece uygulanmaması hâlinde, ilgilinin talebi üzerine tebliğ tarihinden ödeme tarihine kadar **kanuni faiz** oranında faiz ödenir.

**S53 — Cevap: D**
**2009/15481 sayılı Karar md. 117–120** kapsamında yanlış adrese gönderim, sipariş hatası, gecikmeli teslim ve taşıma aracının açılamaması geri verme/kaldırma özel hâlleridir; eşyanın ticari risk sonucu **alıcı bulamayarak satılamamış olması** bu hâller arasında sayılmamıştır.

**S54 — Cevap: E** *(Python doğrulamalı)*
**GK md. 234/1-a:** Vergi farkı $= 120.000 - 100.000 = 20.000\text{ TL}$. Fark oranı $= \frac{20.000}{100.000} = \%20 > \%5$ olduğundan idarece tespitte vergi farkının **3 katı** ceza alınır: $20.000 \times 3 = \mathbf{60.000\text{ TL}}$. **GK md. 234/3:** İdarece tespit edilmeden önce kendiliğinden bildirimde bu cezanın **%10**'u uygulanır: $60.000 \times 0,10 = \mathbf{6.000\text{ TL}}$.

**S55 — Cevap: C**
**04.12.2026 / 33450 R.G.** Sonradan Kontrol Yönetmeliği değişikliği ile ileri veri analitiğiyle seçilen kişi/işlemlerde denetimin yazıyla bildirilmesinden nihai bilgilendirme yazısının tebliğine kadar geçen süre **GK 234 ve 235 bakımından gümrük idaresince tespit sayılır**. Dolayısıyla bu sürede GK 234/3 kapsamındaki %10 kendiliğinden bildirim indirimi uygulanamaz; C şıkkı yanlıştır.

**S56 — Cevap: A** *(Python doğrulamalı)*
**GK md. 234/4** uyarınca genel yönetim kapsamındaki kamu idareleri için GK 234/1–3 cezaları uygulanmaz, **GK 241/1** hükmü uygulanır. **01.01.2027** yürürlüklü **Seri No: 219 Tebliğ** uyarınca 2027 yılı GK 241/1 tutarı **1.909 TL**'dir (2026 tutarı 1.494 TL idi).

**S57 — Cevap: C** *(Python doğrulamalı)*
**GK md. 235/1-c** uyarınca yeni olduğu beyan edilen eşyanın kullanılmış ve ithalinin izne tabi çıkması hâlinde **gümrüklenmiş değerinin 2 katı** idari para cezası uygulanır. Gümrüklenmiş değer $= \text{CIF} + \text{Gümrük Vergileri} = 250.000 + 50.000 = 300.000\text{ TL}$; Ceza $= 300.000 \times 2 = \mathbf{600.000\text{ TL}}$.

**S58 — Cevap: B** *(Python doğrulamalı)*
**GK md. 239/1** uyarınca ithalat veya ihracat vergilerinden muaf eşyayı gümrük kapıları dışından izinsiz ithal/ihraç eden veya teşebbüs edenlerden ithalatta CIF değerinin, **ihracatta FOB değerinin onda biri** oranında para cezası alınır: $450.000 / 10 = \mathbf{45.000\text{ TL}}$.

**S59 — Cevap: D** *(Python doğrulamalı)*
**10.12.2026 / 33456 R.G. — Seri No: 219 Tebliğ (01.01.2027)** ile GK 241/1 baz tutarı **1.909 TL**'dir. Buna göre 2 katı (GK 241/3-b) $= 2 \times 1.909 = \mathbf{3.818\text{ TL}}$, 4 katı (GK 241/4) $= 4 \times 1.909 = \mathbf{7.636\text{ TL}}$'dir.

**S60 — Cevap: E**
A (GK 241/3-a), B (GK 241/3-b), C (GK 241/3-g) ve D (GK 241/3-e) şıkları GK 241/3 kapsamında **2 kat** usulsüzlük cezası gerektiren hâllerdir. E şıkkındaki basit yazım hatasının süresinde kendiliğinden düzeltilmesi GK 241/3'te sayılan 2 kat ceza hâllerinden biri değildir.

**S61 — Cevap: C**
**GK md. 242** uyarınca itiraz süresi tebliğden itibaren **15 gün**, idarenin karara bağlama süresi **30 gün**dür (yanlış makama süresinde yapılan başvuru geçerlidir). **GK md. 231** uyarınca idari para cezalarının genel zamanaşımı süresi **3 yıl**dır (TCK zamanaşımı istisnası saklıdır).

**S62 — Cevap: D**
**GK md. 244/4** uyarınca gümrük uzlaşma komisyonlarının çalışmaları gizli, **uzlaşma tutanakları kesin** olup, vergi yükümlüsü veya ceza muhatabı üzerinde uzlaşılan hususlar hakkında **dava açamaz ve hiçbir mercie şikâyette bulunamaz**.

**S63 — Cevap: E**
**GK md. 5** uyarınca doğrudan temsil başkasının adına ve hesabına, dolaylı temsil kendi adına fakat başkasının hesabına hareket edilmesidir; temsilci başka kişi adına/hesabına hareket ettiğini beyan etmezse kendi adına ve hesabına hareket ediyor sayılır.

**S64 — Cevap: A**
**GK md. 226** uyarınca gümrük müşavir yardımcılığı **stajyerleri gümrük idarelerinde iş takibi yapamazlar**; gümrük müşavirinin yazılı yetkisi bu yasağı kaldırmaz.

**S65 — Cevap: B**
**GK md. 230** uyarınca gümrük müşavirleri ticari/kanuni defterlerini, vekâletname, sözleşme, yazışma, fatura, makbuz ve masraf belgelerini özel kanunlar saklı kalmak kaydıyla **beş yıl** muhafaza eder. (GY 563/6: tüzel kişiliğe yalnız GM ve GMY ortak olabilir; ortak olan GM gerçek kişi olarak faaliyet yürütemez; AŞ yönetim kurulu üyeleri ortak olmalıdır.)

**S66 — Cevap: D**
**GK Geçici md. 6/7** uyarınca disiplin cezaları bir dava sonucuna bağlı olmaksızın mevzuata aykırılığın gümrük idarelerince tespit edildiği tarihten itibaren beş yıl değil **üç yıl** süreyle uygulanmadığı takdirde zamanaşımına uğrar (adli kovuşturmada TCK zamanaşımı uygulanabilir).

**S67 — Cevap: E**
**GY md. 563/2–3** uyarınca değişiklikler ile işe başlama/ayrılmalar **bir hafta** içinde gümrük müşavirleri derneğine, dernekçe en geç **bir hafta** içinde Bölge Müdürlüğüne bildirilir; değişiklik olmayan hâllerde durum her yılın **ikinci ayı (Şubat)** içinde dernek vasıtasıyla Bölge Müdürlüğüne bildirilir.

**S68 — Cevap: C**
Yetkilendirilmiş Gümrük Müşavirliği Tebliği uyarınca YGM olabilmek için **dolaylı temsil suretiyle gümrük idarelerinde iş takip etmemek ve bu amaçla kurulmuş tüzel kişilere ortak olmamak** şarttır. C şıkkı bunun tam tersini ifade etmektedir.

**S69 — Cevap: A**
**30.12.2025 R.G.** ile güncellenen Asgari Ücret Tarifesi Tebliği md. 5/1-b uyarınca indirim oranı **%20**'dir ve **OKSB** (onaylanmış kişi statü belgesi) bu kapsamdan çıkarılmıştır. Md. 5/1-g uyarınca tarife altında hizmet verilmesi hâlinde her beyanname itibarıyla hem gümrük müşavirine hem yükümlüye ayrı ayrı **GK 241/1** cezası uygulanır.

**S70 — Cevap: B**
**5607 sayılı Kanun md. 3/7–8** yalnızca **kanun gereği** ithali veya ihracı yasak olan eşyayı suç sayar; **genel düzenleyici idari işlemlerle** ithali veya ihracı yasaklanmış eşya 5607 kapsamında suç olmayıp **kabahat** olarak değerlendirilir ve **GK 235**'e göre idari para cezasıyla cezalandırılır.

**S71 — Cevap: A**
**5607 sayılı Kanun md. 3/10–18** uyarınca **akaryakıt, tütün, tütün mamulleri, makaron, yaprak sigara kâğıdı, etil alkol, metanol ve alkollü içkiler** kaçakçılık suçunda ağırlaştırıcı/artırım öngörülen özel eşya grubudur.

**S72 — Cevap: B**
**5607 sayılı Kanun md. 4/2** uyarınca suçun **üç veya daha fazla kişi** tarafından birlikte işlenmesi hâlinde verilecek ceza üç kat değil **yarı oranında** artırılır (iki kat artırım yalnız örgüt faaliyeti içindir — md. 4/1).

**S73 — Cevap: C**
**5607 sayılı Kanun md. 5/2** uyarınca (md. 3/7 hariç) suç konusu eşyanın gümrüklenmiş değerinin iki katı Devlet Hazinesine **soruşturma evresi sona erinceye kadar** ödenirse ceza **yarı oranında**, **kovuşturma evresinde hüküm verilinceye kadar** ödenirse **üçte bir oranında** indirilir.

**S74 — Cevap: E**
**5607 sayılı Kanun md. 12/1–2** uyarınca yükleme/taşıma belgelerinde belirtilerek gelen yasak eşya teminat altında geldiği yere veya başka bir ülkeye iade/sevk edilir; toplum ve çevre sağlığı yönünden tehlikeli ve zararlı eşya ile atık maddeler ise soruşturma başlatılmakla birlikte derhal getirildiği ülkeye iade edilir.

**S75 — Cevap: D**
**18.01.2024 tarihli** Yönetmelik değişikliğiyle Kaçak Akaryakıtın Tasfiyesi Yönetmeliğinde **Hazine ve Maliye Bakanlığı çıkarılmış**, yürütme yetkisi yalnız **Ticaret Bakanı ve İçişleri Bakanı**na bırakılmış; satış yetkisinde de defterdarlık yerine **Yatırım İzleme ve Koordinasyon Başkanlığı (YİKOB)** getirilmiştir. D şıkkı eski kuralı verdiği için yanlıştır.

**S76 — Cevap: E**
**GY md. 329/1-e** uyarınca **F tipi antrepo**, özel şirketlerce işletilen özel antrepo değil **gümrük idarelerince işletilen genel antrepo** tipidir.

**S77 — Cevap: C**
**GK md. 101/1** uyarınca eşyanın antrepo rejimi altında kalış süresi **sınırsızdır**; ancak gümrük idareleri gerek gördüğü hâllerde yeni bir gümrükçe onaylanmış işlem veya kullanım tayin edilmesi için süre belirleyebilir.

**S78 — Cevap: A**
**22.08.2025 R.G.** ile değişik **GY md. 518/2** uyarınca genel antrepo yatırım izni için anonim veya limited şirketin asgari **3 yıldır faaliyette bulunması** ve ödenmiş sermayesinin **1–2. Bölgede 40.000.000 TL**, **3–4. Bölgede 20.000.000 TL**, **5–6. Bölgede 10.000.000 TL** olması şarttır.

**S79 — Cevap: B**
**GY md. 525/10** uyarınca "Hafif Kusur" (3 ay) ve "Orta Kusur" (1 ay) için verilen süreler **en fazla bir kez ve verilen süre kadar uzatılabilir**; ayrıca **"Ağır Kusur"** durumunda antrepoya eşya girişine **izin verilmez**. B şıkkı her iki yönden yanlıştır.

**S80 — Cevap: D** *(Python doğrulamalı)*
**GY md. 527/2 ve 527/5:**
- 1 antrepo (4.500 m²): İlk 1.000 m² $= 3.000.000\text{ TL}$; kalan 3.500 m² için 1.000 m² altı artışlar 1.000 m²'ye tamamlandığından **4 dilim** $\times 1.000.000 = 4.000.000\text{ TL}$ → 1 antrepo $= 7.000.000\text{ TL}$ ($\le 40.000.000\text{ TL}$ tavanı).
- 5 antrepo toplamı $= 5 \times 7.000.000 = 35.000.000\text{ TL}$.
- 5 ve üzeri antrepoda yaygın götürü teminat oranı **%75**: $35.000.000 \times 0,75 = \mathbf{26.250.000\text{ TL}}$.

**S81 — Cevap: D**
**GY md. 516/2–3** uyarınca geçici depolama yerinde **plan değişikliği gerektirmeyen** talepler Gümrük Müdürlüğünün görüşüyle **Bölge Müdürlüğünce** sonuçlandırılıp Bakanlığa bilgi verilir; **plan değişikliği gerektiren** talepler ile aynı bölge içindeki başka bir gümrük müdürlüğüne bağlanma talepleri ise Bölge Müdürlüğünün görüşüyle **Bakanlıkça** sonuçlandırılır.

**S82 — Cevap: C**
**GK md. 151** uyarınca ihraç eşyası tescildeki durum ve niteliğini gümrük kontrolünden çıkarken aynen koruyup TGB'yi terk ederse fiilen ihraç edilmiş sayılır; **GY md. 416/1-b** uyarınca deniz ve hava yoluyla çıkışlarda eşyanın yüklendiği **deniz veya hava taşıtının hareket ettiği tarih** TGB'yi terk tarihi kabul edilir.

**S83 — Cevap: A**
**GK md. 168/2** uyarınca geri gelen eşya muafiyeti; (a) aynen ihraç edildiği durumda olması hâli hariç **hariçte işleme rejimi** çerçevesinde ihraç edilen eşyaya ve (b) ihracı bir **dış ticaret önlemine** konu olan eşyaya **uygulanmaz**.

**S84 — Cevap: B**
**GY md. 417/3** uyarınca geçici depolama yerlerine konulmaksızın ihraç edilecek eşyanın beyanname kapatma süresi **iki ay**dır; bu süre **gümrük müdürlüklerince** makul sebeplerle en çok **iki ay** uzatılabilir, süresinde tamamlanmayan beyannameler iptal edilir.

**S85 — Cevap: E**
**GY md. 415/2** uyarınca sözlü beyan formu, özel fatura/kumanya listesi, ATA ve CPD Karneleri ile Form 302 belgesi ihracat beyannamesi yerine kullanılabilir. **Proforma fatura** teklif belgesi niteliğinde olup gümrük beyannamesi yerine geçmez.

**S86 — Cevap: B**
**GY Ek-14** rejim kodlarında ilk 2 hane talep edilen rejimi (`10`: kesin ihracat), son 2 hane önceki rejimi gösterir:
- **1040:** **Muafiyete tabi olmadan** serbest dolaşım ile eş zamanlı yurt içi kullanıma giren eşyanın kesin ihracatı (`40`: muafiyetsiz SDGR + yurt içi kullanım).
- **1023:** **İhraç edildiği şekli ile geri gelmek üzere geçici ihraç edilen** eşyanın kesin ihracatı (`23`: geri gelmek üzere geçici ihracat; `1021` ise HİR sonrası kesin ihracattır).

**S87 — Cevap: D**
**GK md. 108/3** uyarınca işleme faaliyetleri montaj/kurma/birleştirme, işleme, tamir/yenileme ve üretimde tüketilen yardımcı eşya kullanımını kapsar; eşyanın hiçbir işleme tabi tutulmaksızın yalnızca antrepoda depolanması DİR işleme faaliyeti değildir.

**S88 — Cevap: E**
**GK md. 108 ve 114** uyarınca **eşdeğer eşya**, işlem görmüş ürünlerin imalinde ithal eşyasının yerine kullanılan serbest dolaşımda bulunan eşyadır; **ikincil işlem görmüş ürün**, işleme faaliyeti sonucu elde edilen asıl işlem görmüş ürün dışındaki yan ürünlerdir. (Şartlı muafiyette serbest dolaşımda olmayan eşya, geri ödemede serbest dolaşımda bulunan eşya kullanılır.)

**S89 — Cevap: C** *(Python doğrulamalı)*
**GK md. 133/1** uyarınca kısmi muafiyet suretiyle geçici ithalatta her ay için serbest dolaşıma giriş vergilerinin **%3**'ü alınır ve **bir aydan daha az süreler tam ay** sayılır. 4 ay 10 gün → **5 tam ay**:
$$200.000 \times 0,03 \times 5 = \mathbf{30.000\text{ TL}}$$

**S90 — Cevap: A**
**2009/15481 sayılı Karar md. 43/2** uyarınca genel kiralama yasağına istisna olarak **ticari kullanıma mahsus hava taşıtları**, izin süresi içerisinde **bir başka hava yolu şirketine kiralanabilir** (rejim ihlalinde gümrük idaresine karşı izin hak sahibi sorumludur). A şıkkı bu istisnayı inkâr ettiği için söylenemez.

**S91 — Cevap: E**
**GY md. 3/1-ğ** uyarınca **CPD (Gümrüklerden Geçiş Karnesi)** ticari ve özel kullanıma mahsus kara taşıtları için ulusal/uluslararası kefil kuruluşlarca verilen teminat hükmünde belgedir. Ticari kiralama yoluyla geçici ihracatta süre **GK 168'deki 3 yılı** aşamaz ancak bitiminden önce başvurulmak kaydıyla ilgili **gümrük müdürlüğünce** sözleşme süresi kadar uzatılabilir.

**S92 — Cevap: A**
**GK md. 135/1** uyarınca **hariçte işleme rejimi**, serbest dolaşımda olmayan eşyanın değil **serbest dolaşımda bulunan eşyanın** işlenmek üzere TGB dışına geçici ihracını ve elde edilen işlem görmüş ürünlerin ithalat vergilerinden tam veya kısmi muafiyetle yeniden serbest dolaşıma girişini düzenler.

**S93 — Cevap: B**
**GK md. 167** kamu yararı, diplomatik mütekabiliyet, eğitim-bilim-kültür, kriz yardımı, zat/kişisel kullanım vb. muafiyetleri düzenler; yurt içinde yeniden satış amacıyla toplu ticari lüks tüketim ithalatı GK 167 muafiyeti kapsamında yer almaz.

**S94 — Cevap: D** *(Python doğrulamalı)*
**07.01.2026 / 33130 R.G. (Yürürlük 06.02.2026)** ile değişik **2009/15481 Karar md. 62/1** uyarınca 30 Avro genel limiti kaldırılmış; gerçek kişiye reçete/sağlık kurulu raporuyla gelen **1.500 Avro**'yu aşmayan ilaç ve takviye edici gıdalarda AB'den gelenlere **%30**, **diğer ülkelerden gelenlere %60** (ÖTV IV kapsamındaysa ilave +%20) tek ve maktu vergi uygulanır:
$$1.000 \times 0,60 = \mathbf{600\text{ Avro}}$$

**S95 — Cevap: C** *(Python doğrulamalı)*
**2009/15481 sayılı Karar md. 61/1** uyarınca yolcu beraberi hediyelik eşya muafiyeti genel olarak 430 Avro olmakla birlikte, **15 yaşından küçük yolcular için 150 Avro** olarak uygulanır. A (puro 50), B (cilt bakım/makyaj 5), D (B bölümü 1 ay önce / 3 ay sonra) ve E ($3 \times 150 + 100 = 550\text{ ml} \le 600\text{ ml}$) doğrudur.

**S96 — Cevap: D**
**19.11.2026** duyurulu **Genelge 2026/12** ile **2014/17 sayılı Genelge mülga edilmiş**, 5 yeni BİLGE muafiyet kodu (`97DNZ`, `BK97A`, `BK97B`, `BK972`, `97AKS`) getirilmiş, `97DNZ` ile `DENTV` kodlarının birlikte kullanılamayacağı düzenlenmiş ve yolcu hava taşıtlarında en az **20 koltuk** şartı teyit edilmiştir (yük hava taşıtlarında koltuk sınırı yoktur).

**S97 — Cevap: B**
**GK md. 156** uyarınca eşyanın serbest bölgelerde kalabileceği süre **sınırsızdır**; **GY md. 424** uyarınca eşyanın serbest dolaşımda olup olmadığının tevsiki amacıyla ilgilinin talebi üzerine gümrük idaresince **Statü Belgesi** düzenlenir.

**S98 — Cevap: A**
**GGT (Transit Rejimi) Seri No: 4** uyarınca: **GRN** teminat gümrük idaresince kabul edilen kapsamlı teminat mektubu için verilen teminat referans numarası, **LRN** hareket gümrük idaresine elektronik iletimde verilen yerel referans numarası, **MRN** ise hareket gümrük idaresince kabul edilen beyannameye verilen ana referans numarasıdır.

**S99 — Cevap: E**
**GGT (Gümrük İşlemleri) Seri No: 149** uyarınca menşe ispat ve dolaşım belgelerinin basım, dağıtım, satış ve onayında **TOBB, TESK ve TİM** yetkilidir. **GY md. 34 ve Ek-5** uyarınca **56.01** tarife pozisyonundaki ürünler için tercihli olmayan menşe kazanma kuralı **"liflerden imalat"**tır.

**S100 — Cevap: C**
**Onaylanmış Kişi Statü Belgesi (OKSB)** sahiplerinde **yeşil hat uygulaması yoktur** (mavi hat vardır; yeşil hat YYS sahiplerine özgüdür). Diğer dört şık yürürlükteki mevzuatla (GK 9 BTB 6 yıl; GİKY md. 160 her 5 yılda bir yerinde izleme; 27.11.2026 CBK 12025 AB-Türkiye 1/2026 YYS Karşılıklı Tanıma Kararı + veri paylaşım onayı) tam uyumludur.
