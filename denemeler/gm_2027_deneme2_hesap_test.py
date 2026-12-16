# -*- coding: utf-8 -*-
"""
2027 Güncel GM Deneme Sınavı #2 — Bölüm 3 Hesaplama Bloğu (Soru 51–62)
Tüm Hesaplama Sorularının Python Decimal Doğrulama Betiği

Çalıştırma:
    python calisma\\denemeler\\gm_2027_deneme2_hesap_test.py
"""

from decimal import Decimal
import math
import sys

# Windows konsolunda UTF-8 çıktıyı garantiye al
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def s51_cbk_12131_motorin_kdvk_21c():
    """S51: CBK 12131 (16.12.2026) 15.000 L motorin (16,0166 TL/L) + KDVK 21/ç teminat dahil KDV hesabı."""
    miktar_l = Decimal("15000")
    otv_birim = Decimal("16.0166")            # CBK 12131 (R.G. 16.12.2026 / 33462)
    cif = Decimal("480000")
    gv_orani = Decimal("0.05")
    kdv_orani = Decimal("0.20")

    gv = cif * gv_orani                       # 24.000 TL
    teminat_otv = miktar_l * otv_birim        # 240.249,00 TL
    kdv_matrahi = cif + gv + teminat_otv      # 744.249,00 TL (KDVK md. 21/ç)
    kdv = kdv_matrahi * kdv_orani             # 148.849,80 TL

    siklar = {
        "A": Decimal("100800.00"),   # Eski kural (teminatlı ÖTV hariç): (480k+24k)×0,20
        "B": Decimal("148849.80"),   # DOĞRU
        "C": Decimal("144049.80"),   # GV KDV matrahına katılmamış: (480k+240.249)×0,20
        "D": Decimal("136800.00"),   # Eski 12,0000 TL/L motorin ÖTV tuzağı: (504k+180k)×0,20
        "E": Decimal("149633.10"),   # 95 oktan benzin 16,2777 TL/L ile karıştırma: (504k+244.165,50)×0,20
    }
    return {
        "no": "S51",
        "konu": "CBK 12131 (16.12.2026) 15.000 L Motorin (16,0166 TL/L) + KDVK 21/ç KDV Hesabı",
        "sonuc": kdv,
        "dogru_sik": "B",
        "siklar": siklar,
        "detay": f"GV={gv:,.2f}, Teminat ÖTV={teminat_otv:,.2f}, KDV Matrahı={kdv_matrahi:,.2f}, KDV={kdv:,.2f} TL",
    }


def s52_cbk_12129_bira_otv():
    """S52: CBK 12129 (13.12.2026) bira (17,8270 TL/L-alkol derecesi AMV vs %63 nispi) ÖTV hesabı."""
    sise_sayisi = Decimal("2000")
    sise_litre = Decimal("0.75")              # 75 cl = 0,75 L
    toplam_litre = sise_sayisi * sise_litre   # 1.500 L
    alkol_derecesi = Decimal("4")             # %4 (4°)
    cif = Decimal("140000")
    gv = cif * Decimal("0.10")                # 14.000 TL
    ardiye_kdvsiz = Decimal("6000")
    otv_matrahi = cif + gv + ardiye_kdvsiz    # 160.000 TL

    nispi_otv = otv_matrahi * Decimal("0.63")                      # 100.800,00 TL
    amv_otv = toplam_litre * alkol_derecesi * Decimal("17.8270")   # 106.962,00 TL
    odenecek_otv = max(nispi_otv, amv_otv)                         # 106.962,00 TL

    siklar = {
        "A": Decimal("26740.50"),    # Alkol derecesi 4 ile çarpılmamış (1.500×17,8270)
        "B": Decimal("86962.20"),    # Eski 14,4937 TL AMV tuzağı (6.000×14,4937)
        "C": Decimal("100800.00"),   # Yalnız nispi ÖTV (%63×160.000)
        "D": Decimal("106962.00"),   # DOĞRU (AMV > Nispi)
        "E": Decimal("207762.00"),   # Nispi + AMV toplanmış
    }
    return {
        "no": "S52",
        "konu": "CBK 12129 (13.12.2026) Bira (17,8270 TL AMV vs %63 Nispi) ÖTV Hesabı",
        "sonuc": odenecek_otv,
        "dogru_sik": "D",
        "siklar": siklar,
        "detay": f"ÖTV Matrahı={otv_matrahi:,.2f}, Nispi={nispi_otv:,.2f}, AMV (1.500×4×17,8270)={amv_otv:,.2f} → ÖTV={odenecek_otv:,.2f} TL",
    }


def s53_exw_gumruk_kiymeti():
    """S53: EXW → Gümrük Kıymeti (GK 27 eklentiler + GK 28 satın alma komisyonu / TR içi boşaltma-montaj hariç)."""
    kur = Decimal("40")
    exw = Decimal("50000")
    ihracat_ulkesi_nakliye_yukleme = Decimal("2500")   # GK 27/1-e DAHİL
    uluslararasi_navlun = Decimal("4000")              # GK 27/1-e DAHİL
    sigorta = Decimal("500")                           # GK 27/1-e DAHİL
    kap_ambalaj = Decimal("1200")                      # GK 27/1-a-ii DAHİL
    yurtdisi_muhendislik = Decimal("1800")             # GK 27/1-b-iv DAHİL
    # Hariç: satın alma komisyonu (2.000 USD, GK 27/4), TR içi nakliye ve depo boşaltma (1.500 USD, GK 28/1-a),
    #        TR'de ithal sonrası montaj (1.000 USD, GK 28/1-b)

    gk_usd = exw + ihracat_ulkesi_nakliye_yukleme + uluslararasi_navlun + sigorta + kap_ambalaj + yurtdisi_muhendislik
    gk_tl = gk_usd * kur                               # 60.000 × 40 = 2.400.000 TL

    siklar = {
        "A": Decimal("2400000"),   # DOĞRU (60.000 × 40)
        "B": Decimal("2480000"),   # Satın alma komisyonu (+2.000 USD) eklenmiş
        "C": Decimal("2460000"),   # TR içi nakliye ve depo boşaltma (+1.500 USD) eklenmiş
        "D": Decimal("2328000"),   # Yurt dışı mühendislik (-1.800 USD) hariç bırakılmış
        "E": Decimal("2580000"),   # Tüm hariç giderler (+4.500 USD) eklenmiş
    }
    return {
        "no": "S53",
        "konu": "EXW → Gümrük Kıymeti (GK md. 27 Eklentiler & GK md. 28 Hariç Unsurlar)",
        "sonuc": gk_tl,
        "dogru_sik": "A",
        "siklar": siklar,
        "detay": f"GK_USD={gk_usd:,.0f} USD × {kur} TL = {gk_tl:,.0f} TL",
    }


def s54_gy51_emsal_navlun_sigorta():
    """S54: GY md. 51/9 emsal navlun (%10) + emsal sigorta (%3) ile CIF, GV ve KDV hesabı."""
    fob = Decimal("400000")
    emsal_navlun = fob * Decimal("0.10")      # 40.000 TL
    emsal_sigorta = fob * Decimal("0.03")     # 12.000 TL (FOB üzerinden %3!)
    cif = fob + emsal_navlun + emsal_sigorta  # 452.000 TL
    gv = cif * Decimal("0.10")                # 45.200 TL
    kdv = (cif + gv) * Decimal("0.20")        # 99.440 TL

    siklar = {
        "A": (Decimal("453200"), Decimal("99704")),   # Sigorta (FOB+navlun)×%3=13.200 tuzağı
        "B": (Decimal("440000"), Decimal("96800")),   # Emsal sigorta %3 unutulmuş
        "C": (Decimal("452000"), Decimal("90400")),   # GV KDV matrahına dahil edilmemiş
        "D": (Decimal("412000"), Decimal("90640")),   # Emsal navlun %10 unutulmuş
        "E": (Decimal("452000"), Decimal("99440")),   # DOĞRU
    }
    return {
        "no": "S54",
        "konu": "GY md. 51/9 Emsal Navlun (%10) + Emsal Sigorta (%3) ile CIF ve KDV Hesabı",
        "sonuc": (cif, kdv),
        "dogru_sik": "E",
        "siklar": siklar,
        "detay": f"FOB={fob:,.0f} + Navlun={emsal_navlun:,.0f} + Sigorta={emsal_sigorta:,.0f} = CIF {cif:,.0f} TL; GV={gv:,.0f}, KDV={kdv:,.0f} TL",
    }


def _antrepo_m2(alan_m2: int) -> Decimal:
    if alan_m2 <= 1000:
        ham = Decimal("3000000")
    else:
        ham = Decimal("3000000") + Decimal(math.ceil((alan_m2 - 1000) / 1000)) * Decimal("1000000")
    return min(ham, Decimal("40000000"))


def _antrepo_m3(hacim_m3: int) -> Decimal:
    if hacim_m3 <= 2000:
        ham = Decimal("3000000")
    else:
        ham = Decimal("3000000") + Decimal(math.ceil((hacim_m3 - 2000) / 2000)) * Decimal("1000000")
    return min(ham, Decimal("40000000"))


def s55_gy527_yaygin_goturu_6_antrepo():
    """S55: GY md. 527 yaygın götürü teminat (6 antrepo %25 indirim + 40M tek antrepo tavanı)."""
    t1 = _antrepo_m2(45200)   # Ham 48M → tavan 40.000.000 TL
    t2 = _antrepo_m2(9400)    # 3M + 9×1M = 12.000.000 TL
    t3 = _antrepo_m2(3000)    # 3M + 2×1M = 5.000.000 TL
    t4 = _antrepo_m3(9500)    # 3M + 4×1M = 7.000.000 TL
    t5 = _antrepo_m3(2000)    # 3.000.000 TL
    t6 = _antrepo_m2(2100)    # 3M + 2×1M = 5.000.000 TL (1.200 m² saha alanı hariç!)

    toplam = t1 + t2 + t3 + t4 + t5 + t6         # 72.000.000 TL
    yaygin = toplam * Decimal("0.75")            # 54.000.000 TL (6 antrepo ≥ 5 → %25 indirim)

    siklar = {
        "A": Decimal("30000000"),   # 40M tavanı toplama uygulama hatası (40M×%75)
        "B": Decimal("53250000"),   # Antrepo 6 (2.100 m²) yukarı tamamlama unutulmuş (71M×%75)
        "C": Decimal("54000000"),   # DOĞRU (72M×%75)
        "D": Decimal("60000000"),   # Antrepo 1'e 40M tavan uygulanmamış (80M×%75)
        "E": Decimal("72000000"),   # 5+ antrepo %25 indirimi uygulanmamış
    }
    return {
        "no": "S55",
        "konu": "GY md. 527 Yaygın Götürü Teminat (6 Antrepo %25 İndirim + 40M Tek Antrepo Tavanı)",
        "sonuc": yaygin,
        "dogru_sik": "C",
        "siklar": siklar,
        "detay": f"T1..T6 = {t1:,.0f}+{t2:,.0f}+{t3:,.0f}+{t4:,.0f}+{t5:,.0f}+{t6:,.0f} = {toplam:,.0f} × %75 = {yaygin:,.0f} TL",
    }


def s56_gy333_4_ozel_antrepo_devir():
    """S56: GK 241/1 (2027 GGT 219 = 1.909 TL) — GY 333/4 özel antrepoda devir 5 iş günü aşımı (iki tarafa ayrı ayrı 3 gün)."""
    baz_2027 = Decimal("1909")
    gecikme_gun = Decimal("3")
    taraf_sayisi = Decimal("2")               # Antrepo işleticisi + devralan ayrı ayrı
    toplam_ceza = baz_2027 * gecikme_gun * taraf_sayisi  # 11.454 TL

    siklar = {
        "A": Decimal("1909"),    # Tek işlem/tek ceza tuzağı
        "B": Decimal("3818"),    # İki tarafa 1'er kez ceza (2×1.909)
        "C": Decimal("5727"),    # Yalnız tek tarafa 3 gün (3×1.909)
        "D": Decimal("8964"),    # 2026 yılı tutarı 1.494 TL ile (6×1.494)
        "E": Decimal("11454"),   # DOĞRU (2×3×1.909)
    }
    return {
        "no": "S56",
        "konu": "GY md. 333/4 & GK md. 241/1 (2027: 1.909 TL) — Özel Antrepoda Devir 5 İş Günü Aşımı",
        "sonuc": toplam_ceza,
        "dogru_sik": "E",
        "siklar": siklar,
        "detay": f"2 taraf × 3 gün × 1.909 TL = {toplam_ceza:,.0f} TL",
    }


def s57_ggt219_2027_fazla_calisma():
    """S57: 2027 Fazla çalışma ücreti (GGT 219: saat ihracat 176 / diğer 415; kamyon ihracat 415 / diğer 651)."""
    saat_ihr = Decimal("5") * Decimal("176")       # 880 TL
    saat_diger = Decimal("4") * Decimal("415")     # 1.660 TL
    kamyon_ihr = Decimal("3") * Decimal("415")     # 1.245 TL
    kamyon_diger = Decimal("2") * Decimal("651")   # 1.302 TL
    toplam = saat_ihr + saat_diger + kamyon_ihr + kamyon_diger  # 5.087 TL

    siklar = {
        "A": Decimal("5087"),   # DOĞRU
        "B": Decimal("3985"),   # 2026 eski tutarları (5×138 + 4×325 + 3×325 + 2×510)
        "C": Decimal("4615"),   # Kamyon diğer 651 yerine 415 alınmış
        "D": Decimal("5565"),   # Saat ihracat ile kamyon ihracat tutarları yer değiştirilmiş
        "E": Decimal("6282"),   # İhracat saatliği 415 TL alınmış
    }
    return {
        "no": "S57",
        "konu": "2027 Fazla Çalışma Ücreti Hesabı (GGT Seri No: 219 — 15481 md. 122)",
        "sonuc": toplam,
        "dogru_sik": "A",
        "siklar": siklar,
        "detay": f"5×176 ({saat_ihr}) + 4×415 ({saat_diger}) + 3×415 ({kamyon_ihr}) + 2×651 ({kamyon_diger}) = {toplam:,.0f} TL",
    }


def s58_gk133_kismi_muafiyet():
    """S58: Kısmi muafiyet geçici ithalat aylık %3 vergi & teminat hesabı (GK 133 + GY 385/2)."""
    cif = Decimal("500000")
    gv = cif * Decimal("0.10")                # 50.000 TL
    kdv = (cif + gv) * Decimal("0.20")        # 110.000 TL
    toplam_vergi = gv + kdv                   # 160.000 TL
    # Süre: 4 ay 12 gün → bir aydan az süre tam ay sayılır = 5 ay (GK md. 133/1)
    ay_sayisi = Decimal("5")
    odenecek_vergi = toplam_vergi * Decimal("0.03") * ay_sayisi   # 24.000 TL
    teminat = toplam_vergi - odenecek_vergi                       # 136.000 TL (GY md. 385/2)

    siklar = {
        "A": (Decimal("19200"), Decimal("140800")),   # Ay kesri dikkate alınmamış (4 ay)
        "B": (Decimal("22500"), Decimal("127500")),   # KDV matrahında GV unutulmuş (150k baz)
        "C": (Decimal("24000"), Decimal("136000")),   # DOĞRU
        "D": (Decimal("7500"), Decimal("42500")),     # Sadece GV üzerinden (50k baz)
        "E": (Decimal("24000"), Decimal("160000")),   # Teminattan ödenen vergi düşülmemiş
    }
    return {
        "no": "S58",
        "konu": "GK md. 133 & GY md. 385/2 — Kısmi Muafiyet Geçici İthalat (%3/Ay Vergi & Teminat)",
        "sonuc": (odenecek_vergi, teminat),
        "dogru_sik": "C",
        "siklar": siklar,
        "detay": f"Toplam Vergi={toplam_vergi:,.0f} TL; 4 ay 12 gün→5 ay; Ödenecek=%15={odenecek_vergi:,.0f} TL; Teminat={teminat:,.0f} TL",
    }


def s59_gk234_1a_ileri_veri_analitigi():
    """S59: GK 234/1-a tarife farkı (>%5) vs 04.12.2026 ileri veri analitiği (GK 234/3 %10 indirimi uygulanmaz)."""
    cif = Decimal("600000")
    kdv_orani = Decimal("0.20")

    beyan_gv = cif * Decimal("0.04")                           # 24.000 TL
    beyan_kdv = (cif + beyan_gv) * kdv_orani                   # 124.800 TL
    beyan_toplam = beyan_gv + beyan_kdv                        # 148.800 TL

    gercek_gv = cif * Decimal("0.10")                          # 60.000 TL
    gercek_kdv = (cif + gercek_gv) * kdv_orani                 # 132.000 TL
    gercek_toplam = gercek_gv + gercek_kdv                     # 192.000 TL

    vergi_farki = gercek_toplam - beyan_toplam                 # 43.200 TL
    oran_farki = vergi_farki / beyan_toplam                    # %29,03 > %5 → GK 234/1-a
    assert oran_farki > Decimal("0.05")

    # 04.12.2026 / 33450 R.G. Sonradan Kontrol Yön.: ileri veri analitiğinde bildirim→nihai yazı arası tespit sayılır → %10 indirim YOK
    ceza = vergi_farki * Decimal("3")                          # 129.600 TL

    siklar = {
        "A": Decimal("12960"),    # GK 234/3 (%10) indirimi uygulanmış tuzağı
        "B": Decimal("129600"),   # DOĞRU (3 kat tam ceza)
        "C": Decimal("108000"),   # Ek KDV farkı 7.200 TL unutulmuş (36.000×3)
        "D": Decimal("21600"),    # Vergi farkının yarısı (GK 234/2 tuzağı)
        "E": Decimal("19440"),    # Eski %15 indirim tuzağı (129.600×0,15)
    }
    return {
        "no": "S59",
        "konu": "GK md. 234/1-a (Tarife >%5 Fark) + 04.12.2026 İleri Veri Analitiği Ceza Hesabı",
        "sonuc": ceza,
        "dogru_sik": "B",
        "siklar": siklar,
        "detay": f"Beyan={beyan_toplam:,.0f}, Gerçek={gercek_toplam:,.0f}, Fark={vergi_farki:,.0f} (%{oran_farki*100:.2f}>%5) → Tam 3 Kat={ceza:,.0f} TL",
    }


def s60_mal_mukabili_kkdf_gv_otv_kdv():
    """S60: Vadeli (mal mukabili) KKDF %6 + GV %10 + ÖTV (IV) %20 + KDV %20 zincirleme vergi hesabı."""
    cif = Decimal("250000")
    gv = cif * Decimal("0.10")                                 # 25.000 TL
    kkdf = cif * Decimal("0.06")                               # 15.000 TL (mal mukabili fatura bedeli × %6)
    otv_matrahi = cif + gv + kkdf                              # 290.000 TL
    otv = otv_matrahi * Decimal("0.20")                        # 58.000 TL
    kdv_matrahi = otv_matrahi + otv                            # 348.000 TL
    kdv = kdv_matrahi * Decimal("0.20")                        # 69.600 TL
    toplam_vergi = gv + kkdf + otv + kdv                       # 167.600 TL

    siklar = {
        "A": Decimal("146000"),   # KKDF %6 hiç hesaplanmamış (25k+55k+66k)
        "B": Decimal("161000"),   # KKDF hesaplanmış ama ÖTV ve KDV matrahına katılmamış (25k+15k+55k+66k)
        "C": Decimal("164000"),   # KKDF yalnız KDV matrahına katılmış, ÖTV matrahına katılmamış (25k+15k+55k+69k)
        "D": Decimal("167600"),   # DOĞRU
        "E": Decimal("169760"),   # KKDF gümrük kıymetine eklenip GV matrahına katılmış tuzağı
    }
    return {
        "no": "S60",
        "konu": "Mal Mukabili KKDF %6 + GV %10 + ÖTV (IV) %20 + KDV %20 Zincirleme Vergi Hesabı",
        "sonuc": toplam_vergi,
        "dogru_sik": "D",
        "siklar": siklar,
        "detay": f"GV={gv:,.0f} + KKDF={kkdf:,.0f} + ÖTV={otv:,.0f} + KDV={kdv:,.0f} = Toplam {toplam_vergi:,.0f} TL",
    }


def s61_cbk_12117_pet_cips_korunma():
    """S61: CBK 12117 (11.12.2026 / yür. 13.12.2026) PET cips korunma önlemi (0,048 $/kg EMY) + GV + KDV hesabı."""
    kur = Decimal("40")
    miktar_kg = Decimal("25000")
    cif_usd = Decimal("30000")
    cif_tl = cif_usd * kur                                     # 1.200.000 TL
    gv = cif_tl * Decimal("0.065")                             # 78.000 TL (%6,5)
    emy_tl = miktar_kg * Decimal("0.048") * kur                # 1.200 USD × 40 = 48.000 TL
    kdv_matrahi = cif_tl + gv + emy_tl                         # 1.326.000 TL
    kdv = kdv_matrahi * Decimal("0.20")                        # 265.200 TL
    toplam_vergi = gv + emy_tl + kdv                           # 391.200 TL

    siklar = {
        "A": Decimal("333600"),   # EMY korunma önlemi hiç hesaplanmamış (78k+255,6k)
        "B": Decimal("381600"),   # EMY KDV matrahına dahil edilmemiş (78k+48k+255,6k)
        "C": Decimal("375600"),   # GV KDV matrahına dahil edilmemiş (78k+48k+249,6k)
        "D": Decimal("394944"),   # EMY GV matrahına eklenmiş tuzağı
        "E": Decimal("391200"),   # DOĞRU
    }
    return {
        "no": "S61",
        "konu": "CBK 12117 (13.12.2026) PET Cips Korunma Önlemi (0,048 $/kg EMY) + GV + KDV Hesabı",
        "sonuc": toplam_vergi,
        "dogru_sik": "E",
        "siklar": siklar,
        "detay": f"CIF={cif_tl:,.0f}, GV={gv:,.0f}, EMY={emy_tl:,.0f}, KDV={kdv:,.0f} → Toplam={toplam_vergi:,.0f} TL",
    }


def s62_15481_md63_yolcu_430_fazlasi():
    """S62: 2009/15481 md. 63 yolcu beraberi hediyelik 430 € fazlasında AB dışı %60 + ÖTV IV +%20."""
    kiymet = Decimal("1180")
    muafiyet = Decimal("430")                                  # 15 yaş ve üzeri yolcu (md. 61)
    vergilendirilecek = kiymet - muafiyet                      # 750 Avro (≤ 1.500 Avro)
    oran = Decimal("0.60") + Decimal("0.20")                   # AB dışı %60 + ÖTV IV +%20 = %80
    vergi = vergilendirilecek * oran                           # 600 Avro

    siklar = {
        "A": Decimal("600"),   # DOĞRU (750 × %80)
        "B": Decimal("450"),   # ÖTV IV ilave %20 unutulmuş (750 × %60)
        "C": Decimal("944"),   # 430 Avro muafiyet düşülmemiş (1.180 × %80)
        "D": Decimal("375"),   # AB oranı %30 + %20 = %50 uygulanmış (750 × %50)
        "E": Decimal("824"),   # 15 yaş altı 150 Avro muafiyet düşülmüş (1.030 × %80)
    }
    return {
        "no": "S62",
        "konu": "2009/15481 md. 63 — Yolcu Beraberi Hediyelik 430 € Fazlası (AB Dışı %60 + ÖTV IV +%20)",
        "sonuc": vergi,
        "dogru_sik": "A",
        "siklar": siklar,
        "detay": f"(1.180 − 430) = {vergilendirilecek} Avro × %80 = {vergi} Avro",
    }


def main():
    testler = [
        s51_cbk_12131_motorin_kdvk_21c,
        s52_cbk_12129_bira_otv,
        s53_exw_gumruk_kiymeti,
        s54_gy51_emsal_navlun_sigorta,
        s55_gy527_yaygin_goturu_6_antrepo,
        s56_gy333_4_ozel_antrepo_devir,
        s57_ggt219_2027_fazla_calisma,
        s58_gk133_kismi_muafiyet,
        s59_gk234_1a_ileri_veri_analitigi,
        s60_mal_mukabili_kkdf_gv_otv_kdv,
        s61_cbk_12117_pet_cips_korunma,
        s62_15481_md63_yolcu_430_fazlasi,
    ]

    basarili = 0
    print("=" * 84)
    print("2027 GÜNCEL GM DENEME SINAVI #2 — HESAPLAMA BLOĞU (S51–S62) PYTHON DOĞRULAMA RAPORU")
    print("=" * 84)

    for fn in testler:
        r = fn()
        dogru_sik = r["dogru_sik"]
        sik_degeri = r["siklar"][dogru_sik]
        sonuc = r["sonuc"]

        eslesme_ok = (sonuc == sik_degeri)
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

    print("=" * 84)
    print(f"SONUÇ: {basarili}/{len(testler)} TAMAM")
    print("=" * 84)
    if basarili != len(testler):
        sys.exit(1)


if __name__ == "__main__":
    main()
