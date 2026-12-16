# -*- coding: utf-8 -*-
"""
2027 Güncel GM Deneme Sınavı — Bölüm 2 (Soru 51–62)
Tüm Hesaplama Sorularının Python Doğrulama Scripti

Çalıştırma:
    python calisma\\bolum_b\\denemeler\\gm_2027_hesap_test.py
"""

from decimal import Decimal
import math
import sys

# Windows konsolunda UTF-8 çıktıyı garantiye al
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def s51_kdvk_21c_otv_i():
    """S51: KDVK md. 21/ç (24.07.2025 / 7555 s.K.) — ÖTV(I) teminatlı eşyada KDV ve toplam tahsilat."""
    cif = Decimal("40000")
    miktar_litre = Decimal("3000")
    gv_orani = Decimal("0.10")
    otv_maktu = Decimal("12")
    kdv_orani = Decimal("0.20")

    gv = cif * gv_orani                               # 4.000 TL
    teminat_otv = miktar_litre * otv_maktu            # 36.000 TL (teminata bağlanır, nakden tahsil edilmez)
    kdv_matrahi = cif + gv + teminat_otv              # 80.000 TL (KDVK md. 21/ç)
    kdv = kdv_matrahi * kdv_orani                     # 16.000 TL
    tahsil_toplam = gv + kdv                          # 20.000 TL

    siklar = {
        "A": (Decimal("8800"), Decimal("12800")),     # Eski kural (teminatlı ÖTV hariç)
        "B": (Decimal("16000"), Decimal("56000")),    # Teminatlı ÖTV tahsilata eklenmiş
        "C": (Decimal("16000"), Decimal("20000")),    # DOĞRU
        "D": (Decimal("15200"), Decimal("19200")),    # GV KDV matrahına katılmamış
        "E": (Decimal("8000"), Decimal("12000")),     # Yalnız CIF × %20
    }
    return {
        "no": "S51",
        "konu": "KDVK md. 21/ç — ÖTV (I) Teminatlı Eşyada KDV ve Toplam Tahsilat",
        "sonuc": (kdv, tahsil_toplam),
        "dogru_sik": "C",
        "siklar": siklar,
        "detay": f"GV={gv:,.0f} TL, Teminat ÖTV={teminat_otv:,.0f} TL, KDV Matrahı={kdv_matrahi:,.0f} TL, KDV={kdv:,.0f} TL, Tahsil={tahsil_toplam:,.0f} TL",
    }


def s52_gumruk_kiymeti():
    """S52: GK 27–28 + GY 51/9 (%3 emsal sigorta) + satış/satın alma komisyonu + ardiye (bağlı 1/2)."""
    kur = Decimal("10")
    fob = Decimal("200") * Decimal("100") * kur       # 200.000 TL
    navlun = Decimal("1500") * kur                    # 15.000 TL
    emsal_sigorta = fob * Decimal("0.03")             # 6.000 TL (GY md. 51/9)
    satis_komisyonu = Decimal("400") * kur            # 4.000 TL (GK md. 27/1-a-i DAHİL)
    # Hariç unsurlar (GK md. 27/4, 28):
    # satın alma komisyonu (5.000 TL), toplam ardiye (8.000 TL), KDV'li ekspertiz (3.000 TL), tescil sonrası fazla çalışma (2.000 TL)

    gk = fob + navlun + emsal_sigorta + satis_komisyonu  # 225.000 TL
    siklar = {
        "A": Decimal("219000"),   # %3 emsal sigorta unutulmuş
        "B": Decimal("225000"),   # DOĞRU
        "C": Decimal("230000"),   # Satın alma komisyonu (+5.000) eklenmiş
        "D": Decimal("221000"),   # Satış komisyonu (-4.000) unutulmuş
        "E": Decimal("230500"),   # Tescil öncesi ardiye (+5.500) eklenmiş
    }
    return {
        "no": "S52",
        "konu": "GK 27–28 & GY 51/9 (%3 Emsal Sigorta) — Gümrük Kıymeti (Bağlı 1/2)",
        "sonuc": gk,
        "dogru_sik": "B",
        "siklar": siklar,
        "detay": f"FOB={fob:,.0f} + Navlun={navlun:,.0f} + Emsal Sigorta(%3)={emsal_sigorta:,.0f} + Satış Kom.={satis_komisyonu:,.0f} = {gk:,.0f} TL",
    }


def s53_kdv_matrahi():
    """S53: S52'ye bağlı KDV matrahı (GV + EMY + satın alma komisyonu + tescil öncesi ardiye)."""
    kur = Decimal("10")
    gk = s52_gumruk_kiymeti()["sonuc"]                # 225.000 TL
    gv = gk * Decimal("0.08")                         # 18.000 TL
    emy = Decimal("200") * Decimal("1.5") * kur       # 3.000 TL
    satin_alma_kom = Decimal("500") * kur             # 5.000 TL (KDVK 21/c DAHİL)
    toplam_ardiye = Decimal("8000")
    tescil_sonrasi_ardiye = Decimal("2500")
    tescil_oncesi_ardiye = toplam_ardiye - tescil_sonrasi_ardiye  # 5.500 TL (KDV istisnalı → KDVK 21/c DAHİL)
    # Hariç: KDV'si yurt içinde ödenen ekspertiz (3.000), tescil sonrası ardiye (2.500), tescil sonrası fazla çalışma (2.000)

    kdv_matrahi = gk + gv + emy + satin_alma_kom + tescil_oncesi_ardiye  # 256.500 TL
    siklar = {
        "A": Decimal("246000"),   # Satın alma komisyonu ve tescil öncesi ardiye hariç
        "B": Decimal("251500"),   # Satın alma komisyonu hariç
        "C": Decimal("259000"),   # Tescil sonrası ardiye de dahil (+2.500)
        "D": Decimal("256500"),   # DOĞRU
        "E": Decimal("259500"),   # KDV'li ekspertiz (+3.000) de dahil
    }
    return {
        "no": "S53",
        "konu": "KDVK md. 21 — EMY, Satın Alma Komisyonu ve Tescil Öncesi Ardiye ile KDV Matrahı (Bağlı 2/2)",
        "sonuc": kdv_matrahi,
        "dogru_sik": "D",
        "siklar": siklar,
        "detay": f"GK={gk:,.0f} + GV={gv:,.0f} + EMY={emy:,.0f} + Satın Alma={satin_alma_kom:,.0f} + Tescil Önc. Ardiye={tescil_oncesi_ardiye:,.0f} = {kdv_matrahi:,.0f} TL",
    }


def s54_royalti_kalip_gumruklenmis_deger():
    """S54: Royalti/lisans + bedelsiz kalıp + pazarlama/TR çoğaltma hariç → Gümrüklenmiş Değer."""
    cif = Decimal("300000")
    kalip = Decimal("30000")                          # GK 27/1-b-ii DAHİL
    royalti = Decimal("20000")                        # GK 27/1-c DAHİL (satış koşulu)
    # Hariç: TR çoğaltma hakkı (15.000 TL, GK 27/5-a), alıcının kendi hesabına pazarlama (25.000 TL, GK 24/3-b)

    gk = cif + kalip + royalti                        # 350.000 TL
    gv = gk * Decimal("0.10")                         # 35.000 TL
    igv = gk * Decimal("0.10")                        # 35.000 TL
    kdv_matrahi = gk + gv + igv                       # 420.000 TL
    kdv = kdv_matrahi * Decimal("0.20")               # 84.000 TL
    toplam_vergi = gv + igv + kdv                     # 154.000 TL
    gumruklenmis_deger = gk + toplam_vergi            # 504.000 TL

    siklar = {
        "A": Decimal("432000"),   # Sadece CIF (300.000) esas alınmış
        "B": Decimal("475200"),   # Royalti hariç (GK=330.000)
        "C": Decimal("525600"),   # TR çoğaltma hakkı dahil (GK=365.000)
        "D": Decimal("540000"),   # Pazarlama gideri dahil (GK=375.000)
        "E": Decimal("504000"),   # DOĞRU
    }
    return {
        "no": "S54",
        "konu": "Royalti/Lisans + Bedelsiz Kalıp + Pazarlama Hariç → Gümrüklenmiş Değer",
        "sonuc": gumruklenmis_deger,
        "dogru_sik": "E",
        "siklar": siklar,
        "detay": f"GK={gk:,.0f} + GV={gv:,.0f} + İGV={igv:,.0f} + KDV={kdv:,.0f} = Gümrüklenmiş Değer {gumruklenmis_deger:,.0f} TL",
    }


def s55_gk_234_3_kendiliginden_bildirim():
    """S55: GK 234/1-b + 234/3 kendiliğinden bildirim (%10 indirimli ceza)."""
    beyan_edilmeyen = Decimal("400000")
    ek_gv = beyan_edilmeyen * Decimal("0.05")         # 20.000 TL
    ek_igv = beyan_edilmeyen * Decimal("0.15")        # 60.000 TL
    ek_kdv = (beyan_edilmeyen + ek_gv + ek_igv) * Decimal("0.20")  # 96.000 TL
    ek_vergi = ek_gv + ek_igv + ek_kdv                # 176.000 TL
    ceza_tam = ek_vergi * Decimal("3")                # 528.000 TL
    ceza_234_3 = max(ceza_tam * Decimal("0.10"), Decimal("1909"))  # 52.800 TL

    siklar = {
        "A": (Decimal("176000"), Decimal("52800")),   # DOĞRU (%10)
        "B": (Decimal("176000"), Decimal("79200")),   # Eski %15 tuzağı
        "C": (Decimal("176000"), Decimal("528000")),  # İndirim uygulanmamış
        "D": (Decimal("160000"), Decimal("48000")),   # Ek KDV matrahında GV+İGV unutulmuş
        "E": (Decimal("176000"), Decimal("17600")),   # 3 kat almadan %10
    }
    return {
        "no": "S55",
        "konu": "GK md. 234/1-b & 234/3 — Kendiliğinden Bildirim (%10 İndirimli Ceza)",
        "sonuc": (ek_vergi, ceza_234_3),
        "dogru_sik": "A",
        "siklar": siklar,
        "detay": f"Ek GV={ek_gv:,.0f}, Ek İGV={ek_igv:,.0f}, Ek KDV={ek_kdv:,.0f}, Ek Vergi={ek_vergi:,.0f} TL, Ceza(%10)={ceza_234_3:,.0f} TL",
    }


def s56_sonradan_kontrol_ileri_veri_analitigi():
    """S56: 04.12.2026 Sonradan Kontrol Yönetmeliği — İleri veri analitiğinde kendiliğinden bildirim indirimi UYGULANAMAZ."""
    noksan_kiymet = Decimal("250000")
    ek_gv = noksan_kiymet * Decimal("0.10")           # 25.000 TL
    ek_kdv = (noksan_kiymet + ek_gv) * Decimal("0.20")  # 55.000 TL
    vergi_farki = ek_gv + ek_kdv                      # 80.000 TL
    # 04.12.2026 / 33450 R.G.: İleri veri analitiği ile seçilen firmada bildirim→nihai yazı arası tespit sayılır → GK 234/3 (%10) UYGULANAMAZ!
    ceza = vergi_farki * Decimal("3")                 # 240.000 TL

    siklar = {
        "A": Decimal("24000"),    # GK 234/3 (%10) uygulanmış tuzağı
        "B": Decimal("36000"),    # Eski %15 uygulanmış
        "C": Decimal("40000"),    # Vergi farkının yarısı (GK 234/2 tuzağı)
        "D": Decimal("240000"),   # DOĞRU (tam 3 kat)
        "E": Decimal("225000"),   # Ek KDV'de GV unutulmuş ((25k+50k)×3)
    }
    return {
        "no": "S56",
        "konu": "04.12.2026 Sonradan Kontrol Yön. — İleri Veri Analitiğinde GK 234/3 İndirim Yasağı",
        "sonuc": ceza,
        "dogru_sik": "D",
        "siklar": siklar,
        "detay": f"Ek GV={ek_gv:,.0f}, Ek KDV={ek_kdv:,.0f}, Vergi Farkı={vergi_farki:,.0f} TL → İndirimsiz 3 Kat Ceza={ceza:,.0f} TL",
    }


def _antrepo_teminat_m2(alan_m2: int) -> Decimal:
    """GY md. 527/2-a,b,ç uyarınca m² esaslı antrepo götürü teminatı (tek antrepo 40M tavanlı)."""
    if alan_m2 <= 1000:
        ham = Decimal("3000000")
    else:
        ek_dilim = math.ceil((alan_m2 - 1000) / 1000)
        ham = Decimal("3000000") + Decimal(ek_dilim) * Decimal("1000000")
    return min(ham, Decimal("40000000"))


def _antrepo_teminat_m3(hacim_m3: int) -> Decimal:
    """GY md. 527/2-a,c,ç uyarınca m³ esaslı tank antrepo götürü teminatı (tek antrepo 40M tavanlı)."""
    if hacim_m3 <= 2000:
        ham = Decimal("3000000")
    else:
        ek_dilim = math.ceil((hacim_m3 - 2000) / 2000)
        ham = Decimal("3000000") + Decimal(ek_dilim) * Decimal("1000000")
    return min(ham, Decimal("40000000"))


def s57_gy_527_yaygin_goturu_teminat():
    """S57: GY 527/2 + 527/2-ç + 527/5 yaygın götürü teminat (5 antrepo %25 indirim + tek antrepo 40M tavanı)."""
    t1 = _antrepo_teminat_m2(42500)   # Ham 45M → tek antrepo tavanı 40.000.000 TL
    t2 = _antrepo_teminat_m2(8200)    # 3M + 8×1M = 11.000.000 TL
    t3 = _antrepo_teminat_m2(4700)    # 3M + 4×1M = 7.000.000 TL
    t4 = _antrepo_teminat_m3(13000)   # 3M + 6×1M = 9.000.000 TL
    t5 = _antrepo_teminat_m2(950)     # 950 m² (500 m² saha hariç!) → 3.000.000 TL

    toplam_ikinci_fikra = t1 + t2 + t3 + t4 + t5      # 70.000.000 TL
    yaygin_teminat = toplam_ikinci_fikra * Decimal("0.75")  # 52.500.000 TL (5+ antrepo: %75)

    siklar = {
        "A": Decimal("30000000"),  # Toplama 40M tavan uygulama hatası (40M × %75)
        "B": Decimal("52500000"),  # DOĞRU (70M × %75)
        "C": Decimal("56250000"),  # Antrepo 1'e 40M tavan uygulanmadan (75M × %75)
        "D": Decimal("70000000"),  # 5+ antrepo %25 indirimi uygulanmadan
        "E": Decimal("53250000"),  # Antrepo 5'e 500 m² saha dahil edilerek (71M × %75)
    }
    return {
        "no": "S57",
        "konu": "GY md. 527/2, 527/2-ç & 527/5 — 5 Antrepo Yaygın Götürü Teminat (40M Tek Antrepo Tavanı)",
        "sonuc": yaygin_teminat,
        "dogru_sik": "B",
        "siklar": siklar,
        "detay": f"T1={t1:,.0f} + T2={t2:,.0f} + T3={t3:,.0f} + T4={t4:,.0f} + T5={t5:,.0f} = {toplam_ikinci_fikra:,.0f} × %75 = {yaygin_teminat:,.0f} TL",
    }


def s58_tek_ve_maktu_vergi_md62():
    """S58: 2009/15481 md. 62 (07.01.2026 / 33130 R.G.) — AB %30 vs Çin %60 + ÖTV IV +%20."""
    ab_gonderi = Decimal("600")
    cin_gonderi = Decimal("500")

    ab_vergi = ab_gonderi * Decimal("0.30")           # 180 Avro
    cin_vergi = cin_gonderi * (Decimal("0.60") + Decimal("0.20"))  # 400 Avro
    toplam = ab_vergi + cin_vergi                     # 580 Avro

    siklar = {
        "A": Decimal("430"),  # Çin için eski %30+%20=%50 (180+250)
        "B": Decimal("480"),  # ÖTV IV +%20 unutulmuş (180+300)
        "C": Decimal("580"),  # DOĞRU (180+400)
        "D": Decimal("700"),  # AB gönderisine de +%20 uygulanmış (300+400)
        "E": Decimal("330"),  # Çin %30 ve ÖTV IV unutulmuş (180+150)
    }
    return {
        "no": "S58",
        "konu": "2009/15481 md. 62 (06.02.2026 Güncel) — 1.500 Avro İlaç/Takviye Tek ve Maktu Vergi",
        "sonuc": toplam,
        "dogru_sik": "C",
        "siklar": siklar,
        "detay": f"AB (600×%30)={ab_vergi} Avro + Çin+ÖTV IV (500×%80)={cin_vergi} Avro = {toplam} Avro",
    }


def s59_otv_iii_bira_2026_aralik():
    """S59: ÖTV (III-A) Bira — CB Kararı 12129 (13.12.2026): 17,8270 TL asgari maktu vs %63 nispi."""
    kutu_sayisi = Decimal("2000")
    kutu_litre = Decimal("0.5")
    toplam_litre = kutu_sayisi * kutu_litre           # 1.000 litre
    alkol_derecesi = Decimal("5")
    otv_matrahi = Decimal("120000")
    nispi_oran = Decimal("0.63")
    amv_birim = Decimal("17.8270")                    # CB Kararı 12129 (13.12.2026 / 33459 R.G.)

    nispi_otv = otv_matrahi * nispi_oran              # 75.600 TL
    amv_otv = alkol_derecesi * amv_birim * toplam_litre  # 89.135 TL
    odenecek_otv = max(nispi_otv, amv_otv)            # 89.135 TL

    siklar = {
        "A": Decimal("75600"),     # Yalnız nispi (%63)
        "B": Decimal("17827"),     # Alkol derecesi (5) ile çarpılmamış
        "C": Decimal("44567.50"),  # Litre yarıya bölünmüş
        "D": Decimal("164735"),    # Nispi + AMV toplanmış
        "E": Decimal("89135"),     # DOĞRU
    }
    return {
        "no": "S59",
        "konu": "ÖTV (III-A) Bira — CB Kararı 12129 (13.12.2026): 17,8270 TL AMV vs %63 Nispi",
        "sonuc": odenecek_otv,
        "dogru_sik": "E",
        "siklar": siklar,
        "detay": f"Nispi={nispi_otv:,.2f} TL vs AMV (5×17,8270×1.000)={amv_otv:,.2f} TL → Büyük olan={odenecek_otv:,.2f} TL",
    }


def s60_min_max_nispi_vergi():
    """S60: Min–Max maktulu nispi gümrük vergisi (3 kalem: Max, Min, Nispi)."""
    def kalem_gv(adet, kiymet, oran, mn, mx):
        nispi = kiymet * oran
        alt = adet * mn
        ust = adet * mx
        return min(max(nispi, alt), ust)

    k1 = kalem_gv(Decimal("400"), Decimal("6000"), Decimal("0.15"), Decimal("1.50"), Decimal("1.80"))  # 900 → Max 720
    k2 = kalem_gv(Decimal("500"), Decimal("2000"), Decimal("0.10"), Decimal("0.60"), Decimal("1.00"))  # 200 → Min 300
    k3 = kalem_gv(Decimal("200"), Decimal("3000"), Decimal("0.10"), Decimal("1.00"), Decimal("2.00"))  # 300 → Nispi 300
    toplam = k1 + k2 + k3  # 1.320 Avro

    siklar = {
        "A": Decimal("1320"),  # DOĞRU (720+300+300)
        "B": Decimal("1400"),  # Yalnız nispi (900+200+300)
        "C": Decimal("1100"),  # Yalnız min (600+300+200)
        "D": Decimal("1620"),  # Yalnız max (720+500+400)
        "E": Decimal("1500"),  # Min uygulanıp Max unutulmuş (900+300+300)
    }
    return {
        "no": "S60",
        "konu": "İRK Min–Max Maktulu Nispi Gümrük Vergisi Karşılaştırması (3 Kalem)",
        "sonuc": toplam,
        "dogru_sik": "A",
        "siklar": siklar,
        "detay": f"K1(Max)={k1} + K2(Min)={k2} + K3(Nispi)={k3} = {toplam} Avro",
    }


def s61_eksik_kiymet_gk_234_2_dir():
    """S61: DİR kapsamında eksik kıymet beyanı cezası (GK 234/2 — vergi farkının yarısı + maktu EMY değişmez)."""
    adet = Decimal("500")
    beyan_kiymet = adet * Decimal("40")               # 20.000 TL
    gercek_kiymet = adet * Decimal("100")             # 50.000 TL
    gv_orani = Decimal("0.10")
    emy_maktu = adet * Decimal("4")                   # 2.000 TL (kıymet değişiminden etkilenmez!)
    kdv_orani = Decimal("0.20")

    beyan_gv = beyan_kiymet * gv_orani                # 2.000 TL
    beyan_kdv = (beyan_kiymet + beyan_gv + emy_maktu) * kdv_orani  # 4.800 TL
    beyan_toplam = beyan_gv + emy_maktu + beyan_kdv   # 8.800 TL

    gercek_gv = gercek_kiymet * gv_orani              # 5.000 TL
    gercek_kdv = (gercek_kiymet + gercek_gv + emy_maktu) * kdv_orani  # 11.400 TL
    gercek_toplam = gercek_gv + emy_maktu + gercek_kdv  # 18.400 TL

    vergi_farki = gercek_toplam - beyan_toplam        # 9.600 TL
    ceza_234_2 = vergi_farki / Decimal("2")           # 4.800 TL (GK md. 234/2: DİR → yarısı)

    siklar = {
        "A": Decimal("28800"),  # GK 234/1-b gibi 3 kat alınmış
        "B": Decimal("4800"),   # DOĞRU (GK 234/2: vergi farkının yarısı)
        "C": Decimal("9600"),   # Vergi farkının 1 katı
        "D": Decimal("2880"),   # 3 kat × %10 tuzağı
        "E": Decimal("4500"),   # KDV farkında GV unutulmuş
    }
    return {
        "no": "S61",
        "konu": "GK md. 234/2 — DİR Kapsamında Eksik Kıymet Beyanı & Maktu EMY Cezası",
        "sonuc": ceza_234_2,
        "dogru_sik": "B",
        "siklar": siklar,
        "detay": f"Beyan Vergi={beyan_toplam:,.0f}, Gerçek Vergi={gercek_toplam:,.0f}, Fark={vergi_farki:,.0f} TL → GK 234/2 (1/2)={ceza_234_2:,.0f} TL",
    }


def s62_gk_241_2027_usulsuzluk():
    """S62: GK 241 (2027 — GGT Seri No: 219: 1.909 TL) — GK 234/4 kamu idaresi (1×) + 241/3-b (2×) + 241/4-f (4×)."""
    baz_2027 = Decimal("1909")
    fiil_1_kamu = baz_2027 * Decimal("1")             # 1.909 TL (GK 234/4 → GK 241/1)
    fiil_2_iliski = baz_2027 * Decimal("2")           # 3.818 TL (GK 241/3-b)
    fiil_3_ellecleme = baz_2027 * Decimal("4")        # 7.636 TL (GK 241/4-f)
    toplam = fiil_1_kamu + fiil_2_iliski + fiil_3_ellecleme  # 13.363 TL

    siklar = {
        "A": Decimal("10458"),  # 2026 tutarı (1.494 × 7)
        "B": Decimal("8337"),   # 2025 tutarı (1.191 × 7)
        "C": Decimal("11454"),  # Kamu idaresi cezasız sanılmış (1.909 × 6)
        "D": Decimal("13363"),  # DOĞRU (1.909 + 3.818 + 7.636)
        "E": Decimal("15272"),  # 8 kat hesaplanmış (1.909 × 8)
    }
    return {
        "no": "S62",
        "konu": "GK md. 241 & 234/4 (2027 — GGT Seri No: 219: 1.909 TL) Usulsüzlük Cezaları Toplamı",
        "sonuc": toplam,
        "dogru_sik": "D",
        "siklar": siklar,
        "detay": f"1×1.909 ({fiil_1_kamu:,.0f}) + 2×1.909 ({fiil_2_iliski:,.0f}) + 4×1.909 ({fiil_3_ellecleme:,.0f}) = {toplam:,.0f} TL",
    }


def main():
    testler = [
        s51_kdvk_21c_otv_i,
        s52_gumruk_kiymeti,
        s53_kdv_matrahi,
        s54_royalti_kalip_gumruklenmis_deger,
        s55_gk_234_3_kendiliginden_bildirim,
        s56_sonradan_kontrol_ileri_veri_analitigi,
        s57_gy_527_yaygin_goturu_teminat,
        s58_tek_ve_maktu_vergi_md62,
        s59_otv_iii_bira_2026_aralik,
        s60_min_max_nispi_vergi,
        s61_eksik_kiymet_gk_234_2_dir,
        s62_gk_241_2027_usulsuzluk,
    ]

    basarili = 0
    print("=" * 80)
    print("2027 GÜNCEL GM DENEME SINAVI — BÖLÜM 2 (S51–S62) PYTHON DOĞRULAMA RAPORU")
    print("=" * 80)

    for fn in testler:
        r = fn()
        dogru_sik = r["dogru_sik"]
        sik_degeri = r["siklar"][dogru_sik]
        sonuc = r["sonuc"]

        # 1) Sonucun doğru şıkla birebir eşleşmesi
        eslesme_ok = (sonuc == sik_degeri)
        # 2) Tüm şıkların birbirinden benzersiz olması (çakışan çeldirici olmaması)
        benzersiz_ok = (len(set(r["siklar"].values())) == 5)

        if eslesme_ok and benzersiz_ok:
            basarili += 1
            durum = "TAMAM"
        else:
            durum = "HATA"

        print(f"[{durum}] {r['no']} ({dogru_sik}) | {r['konu']}")
        print(f"        {r['detay']}")
        if not eslesme_ok:
            print(f"        !! EŞLEŞME HATASI: hesap={sonuc}, şık({dogru_sik})={sik_degeri}")
        if not benzersiz_ok:
            print(f"        !! ÇAKIŞAN ŞIK HATASI: {r['siklar']}")

    print("=" * 80)
    print(f"SONUÇ: {basarili}/{len(testler)} TAMAM")
    print("=" * 80)
    if basarili != len(testler):
        sys.exit(1)


if __name__ == "__main__":
    main()
