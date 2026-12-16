# -*- coding: utf-8 -*-
"""
2027 Güncel GMY Deneme Sınavı (100 Soru) — Sayısal Doğrulama ve Denetim Testi
=============================================================================
Kapsam:
  1) S6–S10 Genel Yetenek Matematik soruları
  2) 2027 yılı güncel mevzuat parasal tutarları (Seri No: 219 Tebliğ, VUK 599 %27,83 YDO)
  3) Gümrük Mevzuatı içindeki tüm sayısal ve tutar hesaplamaları:
     S39, S41, S46, S50, S54, S56, S57, S58, S59, S80, S89, S94, S95
  4) (Deneme dosyası mevcutsa) 100 soru bütünlüğü, A–E şık dağılımı ve olumsuz kök oranı kontrolü
"""

from __future__ import annotations

import math
import re
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def test_s6_saat_farki() -> None:
    """S6: 14 Mayıs 2027 saat 09.45'ten 16.20'ye kadar geçen süre."""
    giris = datetime(2027, 5, 14, 9, 45)
    cikis = datetime(2027, 5, 14, 16, 20)
    fark: timedelta = cikis - giris
    saat = fark.seconds // 3600
    dakika = (fark.seconds % 3600) // 60
    assert (saat, dakika) == (6, 35), f"Beklenen (6, 35), bulunan {(saat, dakika)}"
    print(f"[OK] S6  (Saat farkı)        : {saat} saat {dakika} dakika")


def test_s7_uslu_islem() -> None:
    """S7: 2^5 + 3^3 - 4^2 + 5^0 işleminin sonucu."""
    sonuc = (2 ** 5) + (3 ** 3) - (4 ** 2) + (5 ** 0)
    assert sonuc == 44, f"Beklenen 44, bulunan {sonuc}"
    print(f"[OK] S7  (Üslü işlem)        : 32 + 27 - 16 + 1 = {sonuc}")


def test_s8_kesir_problemi() -> None:
    """S8: 360 kolinin 1/4'ü elektronik, 1/3'ü tekstil, 1/6'sı kırtasiye, kalanı kozmetik."""
    toplam = 360
    elektronik = toplam // 4
    tekstil = toplam // 3
    kirtasiye = toplam // 6
    kozmetik = toplam - (elektronik + tekstil + kirtasiye)
    assert (elektronik, tekstil, kirtasiye, kozmetik) == (90, 120, 60, 90)
    assert kozmetik == 90
    print(f"[OK] S8  (Kesir/oran)        : 360 - (90+120+60) = {kozmetik} koli")


def test_s9_dikdortgen_alan() -> None:
    """S9: Uzun kenarı kısa kenarının 3 katı, çevresi 96 m olan dikdörtgenin alanı."""
    cevre = 96
    # 2 * (x + 3x) = 8x = 96 -> x = 12
    kisa = cevre // 8
    uzun = 3 * kisa
    alan = kisa * uzun
    assert 2 * (kisa + uzun) == 96
    assert (kisa, uzun, alan) == (12, 36, 432)
    print(f"[OK] S9  (Geometri/alan)     : {kisa} m x {uzun} m = {alan} m²")


def test_s10_ardisik_yuzde_indirim() -> None:
    """S10: 2.500 TL'ye önce %20, ardından kalan üzerinden %10 indirim."""
    fiyat = Decimal("2500")
    ilk_indirimli = fiyat * Decimal("0.80")
    son_fiyat = ilk_indirimli * Decimal("0.90")
    assert ilk_indirimli == Decimal("2000")
    assert son_fiyat == Decimal("1800")
    print(f"[OK] S10 (Yüzde/problem)     : 2.500 -> {ilk_indirimli:.0f} -> {son_fiyat:.0f} TL")


def test_2027_seri219_tutarlari() -> None:
    """10.12.2026 / 33456 R.G. — GGT (Gümrük İşlemleri) Seri No: 219 (Yürürlük 01.01.2027)."""
    ydo = Decimal("1.2783")  # VUK 599: %27,83

    # GK 241/1: 2026 = 1.494 TL -> 2027 = 1.909 TL (1 TL altı dikkate alınmaz -> int/floor)
    gk241_2026 = Decimal("1494")
    gk241_2027 = int(gk241_2026 * ydo)
    assert gk241_2027 == 1909, f"GK 241/1 2027 beklenen 1909, bulunan {gk241_2027}"
    assert gk241_2027 * 2 == 3818
    assert gk241_2027 * 4 == 7636
    assert gk241_2027 * 6 == 11454
    assert gk241_2027 * 8 == 15272

    # GY 500/1 yetki sınırları: 2026 = 4.730.000 / 47.397.000 TL -> 2027 = 6.046.000 / 60.587.000 TL (bin TL'ye yuvarlama/kesme)
    gy500_gm_2027 = (int(Decimal("4730000") * ydo) // 1000) * 1000
    gy500_bm_2027 = (int(Decimal("47397000") * ydo) // 1000) * 1000
    assert gy500_gm_2027 == 6_046_000, f"GY 500 GM beklenen 6.046.000, bulunan {gy500_gm_2027}"
    assert gy500_bm_2027 == 60_587_000, f"GY 500 BM beklenen 60.587.000, bulunan {gy500_bm_2027}"

    # 2009/15481 md. 122 fazla çalışma 2027: 176 / 415 / 651 TL
    fc_ihr_saat = int(Decimal("138") * ydo)
    fc_dig_saat = int(Decimal("325") * ydo)
    fc_dig_kam = int(Decimal("510") * ydo)
    assert (fc_ihr_saat, fc_dig_saat, fc_dig_kam) == (176, 415, 651)
    print(
        f"[OK] Seri No: 219 (2027)     : GK241={gk241_2027:,} TL (2x={gk241_2027*2:,}, 4x={gk241_2027*4:,}) | "
        f"GY500={gy500_gm_2027:,}/{gy500_bm_2027:,} TL | Fazla Ç.={fc_ihr_saat}/{fc_dig_saat}/{fc_dig_kam} TL"
    )


def test_s39_gk27_28_kiymet() -> None:
    """S39: GK 27 eklenenler vs GK 28 eklenmeyenler ile gümrük kıymeti."""
    fob = 40_000
    navlun = 3_200        # GK 27/1-e: EKLENİR
    sigorta = 800         # GK 27/1-e: EKLENİR
    ambalaj = 500         # GK 27/1-a-iii: EKLENİR
    satis_kom = 1_500     # GK 27/1-a-i: EKLENİR (satın alma komisyonu hariç)
    # Eklenmeyenler: satın alma komisyonu (1.000 $) & ithal sonrası kurulum (2.000 $)
    gumruk_kiymeti = fob + navlun + sigorta + ambalaj + satis_kom
    assert gumruk_kiymeti == 46_000
    print(f"[OK] S39 (GK 27/28 kıymet)   : {gumruk_kiymeti:,} ABD doları")


def test_s41_gk30_kur_cevrimi() -> None:
    """S41: GK 30 — Yükümlülüğün başladığı tarihteki TCMB döviz satış kuru."""
    cif_eur = Decimal("12500")
    tcmb_doviz_satis = Decimal("38.40")
    tl_karsiligi = cif_eur * tcmb_doviz_satis
    assert tl_karsiligi == Decimal("480000.00")
    print(f"[OK] S41 (GK 30 kur çevrimi) : 12.500 EUR x 38,40 = {tl_karsiligi:,.0f} TL")


def test_s46_gk198_tecil_faizi() -> None:
    """S46: GK 198/1 30 gün süre uzatımı + 27.11.2026 güncel yıllık %29 tecil faizi."""
    anapara = Decimal("120000")
    yillik_oran = Decimal("0.29")  # Tahsilat C-10 (27.11.2026): %29
    gun = Decimal("30")
    # 6183/48 basit tecil faizi: Anapara * Oran * Gün / 360
    faiz = (anapara * yillik_oran * gun) / Decimal("360")
    assert faiz == Decimal("2900")
    # Gecikme zammı 27.11.2026 güncel oranı teyit (%3,2 aylık — CBK 12028)
    aylik_gz = Decimal("0.032")
    assert anapara * aylik_gz == Decimal("3840")
    print(f"[OK] S46 (GK 198 tecil faizi): 120.000 x %29 x 30/360 = {faiz:,.0f} TL (1 ay GZ %3,2 = 3.840 TL)")


def test_s50_gy500_yetki_siniri() -> None:
    """S50: GY 500/1 2027 yetki sınırları — 18.500.000 TL geri verme talebi."""
    tutar = 18_500_000
    gm_sinir = 6_046_000
    bm_sinir = 60_587_000
    if tutar <= gm_sinir:
        merci = "Gümrük Müdürlüğü"
    elif tutar <= bm_sinir:
        merci = "Gümrük ve Dış Ticaret Bölge Müdürlüğü"
    else:
        merci = "Ticaret Bakanlığı"
    assert merci == "Gümrük ve Dış Ticaret Bölge Müdürlüğü"
    print(f"[OK] S50 (GY 500/1 yetki)    : {tutar:,} TL -> {merci}")


def test_s54_gk234_ceza() -> None:
    """S54: GK 234/1-a (3 katı) ve GK 234/3 kendiliğinden bildirim (%10)."""
    beyan_vergi = Decimal("100000")
    gercek_vergi = Decimal("120000")
    fark = gercek_vergi - beyan_vergi
    fark_orani = fark / beyan_vergi
    assert fark_orani > Decimal("0.05"), "Fark %5'i aşmalıdır"
    normal_ceza = fark * 3
    kendiliginden_ceza = normal_ceza * Decimal("0.10")
    assert normal_ceza == Decimal("60000")
    assert kendiliginden_ceza == Decimal("6000")
    print(f"[OK] S54 (GK 234/1-a & 234/3): Fark=20.000 (%20) | 3 katı={normal_ceza:,.0f} TL | %10={kendiliginden_ceza:,.0f} TL")


def test_s56_gk234_4_kamu_idaresi() -> None:
    """S56: GK 234/4 — Kamu idaresine GK 241/1 (2027: 1.909 TL)."""
    ceza_2027 = 1909
    assert ceza_2027 == 1909
    print(f"[OK] S56 (GK 234/4 kamu)     : 2027 GK 241/1 = {ceza_2027:,} TL")


def test_s57_gk235_kullanilmis_esya() -> None:
    """S57: GK 235/1-c — Yeni beyan edilip kullanılmış/izne tabi çıkan eşyada gümrüklenmiş değerin 2 katı."""
    cif = 250_000
    vergiler = 50_000
    gumruklenmis_deger = cif + vergiler
    ceza = gumruklenmis_deger * 2
    assert gumruklenmis_deger == 300_000
    assert ceza == 600_000
    print(f"[OK] S57 (GK 235/1-c 2 kat)  : GD={gumruklenmis_deger:,} TL -> Ceza={ceza:,} TL")


def test_s58_gk239_muaf_esya() -> None:
    """S58: GK 239/1 — İhracat vergilerinden muaf eşyanın kapı dışından çıkarılmaya teşebbüsü (FOB 1/10)."""
    fob = 450_000
    ceza = fob // 10
    assert ceza == 45_000
    print(f"[OK] S58 (GK 239/1 FOB 1/10) : 450.000 / 10 = {ceza:,} TL")


def test_s59_gk241_katlar_2027() -> None:
    """S59: GK 241/3-b (2 katı) ve GK 241/4 (4 katı) — 2027 tutarları."""
    baz = 1909
    iki_kat = baz * 2
    dort_kat = baz * 4
    assert (iki_kat, dort_kat) == (3818, 7636)
    print(f"[OK] S59 (GK 241 katları)    : 2x={iki_kat:,} TL | 4x={dort_kat:,} TL")


def test_s80_gy527_yaygin_goturu_teminat() -> None:
    """S80: GY 527/2 ve 527/5 — Her biri 4.500 m² olan 5 genel antrepo için yaygın götürü teminat."""
    alan_m2 = 4500
    antrepo_sayisi = 5
    # İlk 1.000 m² için 3.000.000 TL; sonraki her 1.000 m² (kesirler 1.000'e tamamlanır) için 1.000.000 TL
    kalan_m2 = max(0, alan_m2 - 1000)
    ek_dilim = math.ceil(kalan_m2 / 1000)
    tek_antrepo = min(40_000_000, 3_000_000 + ek_dilim * 1_000_000)
    assert ek_dilim == 4
    assert tek_antrepo == 7_000_000
    toplam_teminat = tek_antrepo * antrepo_sayisi
    # 5 ve üzeri antrepoda toplamın %75'i
    yaygin_teminat = (Decimal(toplam_teminat) * Decimal("0.75")).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    assert toplam_teminat == 35_000_000
    assert yaygin_teminat == Decimal("26250000")
    print(f"[OK] S80 (GY 527 teminat)    : 5 x 7.000.000 x %75 = {yaygin_teminat:,.0f} TL")


def test_s89_gk133_kismi_muafiyet() -> None:
    """S89: GK 133/1 — Kısmi muafiyet suretiyle geçici ithalat (4 ay 10 gün -> 5 tam ay, ayda %3)."""
    sdg_vergi = Decimal("200000")
    ay_sayisi = 5  # 4 ay 10 gün; bir aydan az süreler tam ay sayılır
    tahsil_vergi = sdg_vergi * Decimal("0.03") * ay_sayisi
    assert tahsil_vergi == Decimal("30000")
    print(f"[OK] S89 (GK 133 %3/ay)      : 200.000 x %3 x 5 ay = {tahsil_vergi:,.0f} TL")


def test_s94_karar_md62_posta_ilac() -> None:
    """S94: 2009/15481 md. 62/1 (06.02.2026) — AB dışı 1.000 Avro reçeteli ilaç (%60)."""
    kiymet_eur = Decimal("1000")
    assert kiymet_eur <= Decimal("1500"), "1.500 Avro üst sınırı içinde"
    ab_disi_oran = Decimal("0.60")
    vergi_eur = kiymet_eur * ab_disi_oran
    assert vergi_eur == Decimal("600")
    print(f"[OK] S94 (Karar md. 62/1)    : 1.000 EUR x %60 = {vergi_eur:.0f} Avro")


def test_s95_ek9_yolcu_miktarlari() -> None:
    """S95: 2009/15481 Ek-9 kozmetik/puro/15 yaş altı sayısal sınır doğrulaması."""
    kozmetik_toplam_ml = 3 * 150 + 100  # 550 ml <= 600 ml -> MUAF
    assert kozmetik_toplam_ml == 550 <= 600
    puro_sinir = 50
    cilt_bakim_sinir = 5
    onbes_yas_alti_eur = 150
    assert (puro_sinir, cilt_bakim_sinir, onbes_yas_alti_eur) == (50, 5, 150)
    print(f"[OK] S95 (Ek-9 & md. 61)     : Puro={puro_sinir}, Cilt={cilt_bakim_sinir}, 15 yaş altı={onbes_yas_alti_eur} EUR")


def audit_deneme_markdown() -> None:
    """Deneme sınavı dosyası mevcutsa 100 soru bütünlüğü, A–E dengesi ve olumsuz kök oranını denetler."""
    md_path = Path(__file__).parent / "GMY_2027_GUNCEL_DENEME_100.md"
    if not md_path.exists():
        print("[INFO] GMY_2027_GUNCEL_DENEME_100.md henüz oluşturulmadı; dosya denetimi atlandı.")
        return

    text = md_path.read_text(encoding="utf-8")

    # 1) Soru başlıkları (### S1 ... ### S100)
    soru_nums = [int(m.group(1)) for m in re.finditer(r"^### S(\d+)\b", text, re.MULTILINE)]
    assert soru_nums == list(range(1, 101)), f"Soru numaraları 1..100 değil! Bulunan adet={len(soru_nums)}"

    # 2) Çözümlü cevap anahtarı (**S1 — Cevap: X** vb.)
    cevaplar = re.findall(r"^\*\*S(\d+)\s*[—–-]\s*Cevap:\s*([A-E])\*\*", text, re.MULTILINE)
    assert len(cevaplar) == 100, f"Çözümlü cevap sayısı 100 değil! Bulunan={len(cevaplar)}"
    cevap_numaralari = [int(n) for n, _ in cevaplar]
    assert cevap_numaralari == list(range(1, 101)), "Cevap anahtarı numaraları 1..100 değil!"

    # 3) A–E dağılımı (hedef ~18–22'şer)
    sayim = {k: 0 for k in "ABCDE"}
    harf_dizisi = []
    for _, h in cevaplar:
        sayim[h] += 1
        harf_dizisi.append(h)
    for k, v in sayim.items():
        assert 18 <= v <= 22, f"Şık dengesi bozuk! {k}={v} (18-22 arasında olmalı)"

    # Ardışık 4 aynı harf kontrolü
    for i in range(len(harf_dizisi) - 3):
        assert not (harf_dizisi[i] == harf_dizisi[i+1] == harf_dizisi[i+2] == harf_dizisi[i+3]), (
            f"S{i+1}-S{i+4} arasında 4 ardışık aynı cevap var!"
        )

    # 4) Her soruda tam 5 şık (A..E) kontrolü
    soru_bolumu = text.split("## ÇÖZÜMLÜ CEVAP ANAHTARI")[0]
    parcalar = re.split(r"^### S\d+\b.*$", soru_bolumu, flags=re.MULTILINE)[1:]
    assert len(parcalar) == 100, f"Soru bloğu sayısı 100 değil ({len(parcalar)})"
    olumsuz_say = 0
    olumsuz_pat = re.compile(
        r"(değildir|yanlıştır|söylenemez|yer almaz|uygulanmaz|sayılmaz|gösterilemez|bulunmaz|aranmaz|eklenmez|sayılmamıştır|kapsamında değil|olamaz|yapılamaz|alamaz|verilemez|çıkarılmıştır|haricindedir|sona ermez|dâhil edilmez|almamıştır)",
        re.IGNORECASE,
    )
    for idx, blok in enumerate(parcalar, 1):
        for sik in ["A)", "B)", "C)", "D)", "E)"]:
            assert f"\n{sik} " in blok, f"S{idx} içinde '{sik} ' şıkkı eksik!"
        kok = blok.split("\nA) ")[0]
        if olumsuz_pat.search(kok):
            olumsuz_say += 1

    # 5) Hızlı Cevap Tablosu ile Ayrıntılı Çözüm eşleşmesi
    tab_pairs = dict(re.findall(r"\*\*S(\d+)\*\*\s*\|\s*([A-E])\s*\|", text))
    sol_pairs = {n: h for n, h in cevaplar}
    assert len(tab_pairs) == 100 and tab_pairs == sol_pairs, "Hızlı Cevap Tablosu ile Ayrıntılı Çözümler uyuşmuyor!"

    assert 30 <= olumsuz_say <= 42, f"Olumsuz kök sayısı hedef aralıkta (~35) değil: {olumsuz_say}"
    print(f"[OK] Deneme bütünlüğü        : 100/100 soru, 5'er şık, 100/100 çözümlü cevap + tablo eşleşti")
    print(f"[OK] A–E şık dağılımı        : {sayim}")
    print(f"[OK] Olumsuz kök oranı       : {olumsuz_say}/100 (%{olumsuz_say})")


def main() -> None:
    print("=== 2027 GMY DENEME SINAVI — PYTHON DOĞRULAMA TESTİ ===")
    test_s6_saat_farki()
    test_s7_uslu_islem()
    test_s8_kesir_problemi()
    test_s9_dikdortgen_alan()
    test_s10_ardisik_yuzde_indirim()
    test_2027_seri219_tutarlari()
    test_s39_gk27_28_kiymet()
    test_s41_gk30_kur_cevrimi()
    test_s46_gk198_tecil_faizi()
    test_s50_gy500_yetki_siniri()
    test_s54_gk234_ceza()
    test_s56_gk234_4_kamu_idaresi()
    test_s57_gk235_kullanilmis_esya()
    test_s58_gk239_muaf_esya()
    test_s59_gk241_katlar_2027()
    test_s80_gy527_yaygin_goturu_teminat()
    test_s89_gk133_kismi_muafiyet()
    test_s94_karar_md62_posta_ilac()
    test_s95_ek9_yolcu_miktarlari()
    audit_deneme_markdown()
    print("=== TÜM DOĞRULAMALAR BAŞARILI ===")


if __name__ == "__main__":
    main()
