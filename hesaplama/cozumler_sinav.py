# -*- coding: utf-8 -*-
r"""2021–2026 GM ve GMY sınavlarındaki tüm aritmetik hesap sorularının Python çözümleri
ve resmî cevap doğrulama koşucusu.

Çalıştırma:
    python calisma\hesaplama\cozumler_sinav.py
    python calisma\hesaplama\cozumler_sinav.py --ayrinti
"""
from __future__ import annotations
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hesap_cekirdek import SORULAR, HESAP_DEGIL, KALIPLAR, soru, hesap_degil, coz, fmt, kos


# =============================================================================
# GM 2021–2022
# =============================================================================
# =============================================================================
# GM 2021 (20 Kasım 2021) — Aritmetik Hesap Soruları (S81–S90)
# =============================================================================

@soru("GM-2021-081", konu="Yazılım yüklü CD ithalatında GV ve KDV toplamı", resmi="A",
      siklar={"A": 182.98, "B": 181.98, "C": 198.98, "D": 299.98, "E": 282.80},
      birim="USD", tol=0.01, kalip=["KIYMET_UNSUR", "KDV_MATRAH"])
def gm_2021_081():
    """CD üzerine kaydedilmiş bilgisayar yazılımında faturada ayrı gösterilen taşıyıcı ortam (10 USD) ve yazılım (1.000 USD) için GV (%10) + KDV (%18) toplamı."""
    tasiyici_ortam = 10.0         # USD (GY md. 54/1 gereği gümrük kıymeti)
    yazilim = 1_000.0             # USD (GV matrahı hariç, KDVK md. 21/c gereği KDV matrahına dahil)
    gv_orani = 0.10
    kdv_orani = 0.18

    gk = tasiyici_ortam
    gv = gk * gv_orani
    kdv_matrahi = gk + gv + yazilim
    kdv = kdv_matrahi * kdv_orani
    toplam = round(gv + kdv, 2)

    alt_sadece_kdv = round(kdv, 2)
    alt_yazilim_gk_dahil = round((tasiyici_ortam + yazilim) * gv_orani + ((tasiyici_ortam + yazilim) * (1 + gv_orani)) * kdv_orani, 2)
    return {
        "ana": toplam,
        "ara": {"Gümrük kıymeti (CD)": gk, "GV": gv, "KDV matrahı": kdv_matrahi, "KDV": round(kdv, 2)},
        "alternatifler": {
            "sadece KDV (GV unutulursa)": alt_sadece_kdv,
            "yazılım da GK'ya eklenirse": alt_yazilim_gk_dahil,
        },
    }


@soru("GM-2021-082", konu="Ödenmeyen Kültür Fonunun doğurduğu ÖTV/KDV farkı ve uzlaşma tutarı", resmi="B",
      siklar={"A": 22_080, "B": 22_944, "C": 24_000, "D": 46_944, "E": 94_944},
      birim="TL", kalip=["OTV_NISPI", "KDV_MATRAH", "CEZA_234", "UZLASMA", "DOVIZ"])
def gm_2021_082():
    """100.000 USD ithalatta (kur 8 TL) Kültür Fonu (%3) ödenmemiştir; GV %0, ÖTV %5, KDV %18 iken uzlaşmaya konu edilebilecek toplam tutar."""
    cif_usd = 100_000
    kur = 8
    kf_orani = 0.03
    otv_orani = 0.05
    kdv_orani = 0.18

    cif_tl = cif_usd * kur
    kultur_fonu = cif_tl * kf_orani                     # 24.000 TL — gümrük vergisi sayılmaz, uzlaşmaya girmez (GUY md. 6/1)
    fark_otv = kultur_fonu * otv_orani                  # 1.200 TL
    fark_kdv = (kultur_fonu + fark_otv) * kdv_orani     # 4.536 TL
    fark_vergi = fark_otv + fark_kdv                    # 5.736 TL
    ceza_234 = fark_vergi * 3                           # 17.208 TL (GK md. 234/1-b)
    uzlasma_toplam = fark_vergi + ceza_234              # 22.944 TL

    return {
        "ana": uzlasma_toplam,
        "ara": {
            "CIF (TL)": cif_tl,
            "Kültür Fonu (uzlaşma dışı)": kultur_fonu,
            "Fark ÖTV": fark_otv,
            "Fark KDV": fark_kdv,
            "Ek tahakkuk (ÖTV+KDV)": fark_vergi,
            "GK 234 cezası (3 kat)": ceza_234,
        },
        "alternatifler": {
            "Kültür Fonu aslı da uzlaşmaya dahil edilirse": uzlasma_toplam + kultur_fonu,
            "Kültür Fonu için de 3 kat ceza hesaplanırsa (aslı kuruma)": uzlasma_toplam + kultur_fonu * 3,
            "fark ÖTV, KDV matrahına katılmazsa ((%5+%18)×4)": kultur_fonu * (otv_orani + kdv_orani) * 4,
        },
    }


@soru("GM-2021-083", konu="Beyan edilmeyen lisans ödemesinde zamanaşımı, GK 234 cezası ve peşin ödeme indirimi", resmi="A",
      siklar={"A": 143_338, "B": 176_416, "C": 189_826, "D": 196_000, "E": 233_632},
      birim="TL", kalip=["ZAMANASIMI", "KDV_MATRAH", "CEZA_234", "PESIN_ODEME", "DOVIZ"])
def gm_2021_083():
    """01.07.2021 sonradan kontrolde Nisan 2018/2019/2020 lisans ödemeleri (12k@4, 10k@5, 14k@7 TL) tespit edilmiştir. GV %10, KDV %18; kanun yoluna başvurmadan ödenecek toplam tutar."""
    lisans_2018_tl = 12_000 * 4   # 48.000 TL — Nisan 2018 → 01.07.2021'de 3 yıllık zamanaşımına uğramış (GK md. 197/2)
    lisans_2019_tl = 10_000 * 5   # 50.000 TL — zamanaşımı içinde
    lisans_2020_tl = 14_000 * 7   # 98.000 TL — zamanaşımı içinde
    gv_orani = 0.10
    kdv_orani = 0.18
    pesin_odeme_orani = 0.75      # 5326 s. Kabahatler Kanunu md. 17/6 (%25 indirim → 3/4 tahsil)

    eksik_kiymet = lisans_2019_tl + lisans_2020_tl
    eksik_gv = eksik_kiymet * gv_orani
    eksik_kdv = (eksik_kiymet + eksik_gv) * kdv_orani
    eksik_vergi = eksik_gv + eksik_kdv
    ceza_tam = eksik_vergi * 3
    ceza_indirimli = ceza_tam * pesin_odeme_orani
    toplam = eksik_vergi + ceza_indirimli

    tum_kiymet = lisans_2018_tl + eksik_kiymet
    tum_vergi = tum_kiymet * (gv_orani + (1 + gv_orani) * kdv_orani)
    return {
        "ana": toplam,
        "ara": {
            "2018 (zamanaşımı, hariç)": lisans_2018_tl,
            "Eksik kıymet (2019+2020)": eksik_kiymet,
            "Eksik GV": eksik_gv,
            "Eksik KDV": eksik_kdv,
            "Toplam eksik vergi": eksik_vergi,
            "GK 234 cezası (tam)": ceza_tam,
            "Peşin indirimli ceza (3/4)": ceza_indirimli,
        },
        "alternatifler": {
            "peşin ödeme indirimi uygulanmazsa": eksik_vergi + ceza_tam,
            "2018 zamanaşımı unutulur, peşin indirim uygulanırsa": tum_vergi + tum_vergi * 3 * pesin_odeme_orani,
            "2018 dahil ve peşin indirim yok": tum_vergi * 4,
        },
    }


@soru("GM-2021-084", konu="Gümrük kıymeti: avans, lisans, bedelsiz aksam, satın alma komisyonu, ilk dizayn", resmi="C",
      siklar={"A": 248_000, "B": 253_000, "C": 328_000, "D": 333_000, "E": 334_000},
      birim="TL", kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2021_084():
    """CIF makine ithalatında avans (10k), bakiye (20k), sözleşme gereği lisans (1k), bedelsiz aksam (10k) dahil; satın alma komisyonu (5k), ilk dizayn (5k), pazarlama (1k), satış koşulu olmayan tekrar satış hakkı (5k) hariç. Kur=8 TL."""
    kur = 8
    avans = 10_000                  # DAHİL (GK 24/3-a)
    mal_bedeli_bakiye = 20_000      # DAHİL (GK 24/1, CIF İstanbul)
    lisans_proses = 1_000           # DAHİL (GK 27/1-c, satış sözleşmesi gereği)
    bedelsiz_aksam = 10_000         # DAHİL (GK 27/1-b-i, Hindistan'dan alınıp üreticiye gönderilen)
    # Hariç unsurlar:
    satin_alma_kom = 5_000          # HARİÇ (GK 27/4, 28/1-e)
    ilk_dizayn = 5_000              # HARİÇ (GY 51/2: araştırma ve ilk dizayn taslak giderleri)
    pazarlama = 1_000               # HARİÇ (GK 24/3-b)
    tekrar_satis_hakki = 5_000      # HARİÇ (GK 27/5-b: satışından bağımsız)

    gk_usd = avans + mal_bedeli_bakiye + lisans_proses + bedelsiz_aksam
    gk_tl = gk_usd * kur
    return {
        "ana": gk_tl,
        "ara": {"Gümrük kıymeti (USD)": gk_usd, "Gümrük kıymeti (TL)": gk_tl},
        "alternatifler": {
            "bedelsiz aksam unutulursa": (gk_usd - bedelsiz_aksam) * kur,
        },
    }


@soru("GM-2021-085", konu="EXW ithalatta gümrük kıymeti: iç nakliye, yükleme demurajı, satıcı garantisi", resmi="B",
      siklar={"A": 210_000, "B": 214_000, "C": 218_800, "D": 220_000, "E": 221_000},
      birim="TL", kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2021_085():
    """EXW 1.000×25 USD elektronik alet ithalatında ihraç limanına taşıma (500), yükleme demurajı (750) ve sözleşme gereği satıcı garantisi (500) dahil; TR demurajı/boşaltma/iç nakliye/banka/ithalat sonrası bakım hariç. Kur=8 TL."""
    kur = 8
    exw_bedel = 1_000 * 25          # 25.000 USD DAHİL (GK 24/1)
    ihrac_liman_nakliye = 500       # DAHİL (GK 27/1-e)
    yukleme_demuraj = 750           # DAHİL (GK 27/1-e, 2009/32 Genelge)
    satici_garanti = 500            # DAHİL (GK 24/3-a: satış sözleşmesi uyarınca satıcıya ödenen garanti bedeli)
    # Hariç unsurlar:
    banka_masrafi_tl = 200          # HARİÇ
    mersin_demuraj = 600            # HARİÇ (varış sonrası, GK 28/1-a, 2009/32 Genelge)
    mersin_bosaltma = 500           # HARİÇ (varış sonrası)
    mersin_ankara_tl = 1_000        # HARİÇ (GK 28/1-a)
    ithalat_sonrasi_bakim = 1_000   # HARİÇ (GK 28/1-b)

    gk_usd = exw_bedel + ihrac_liman_nakliye + yukleme_demuraj + satici_garanti
    gk_tl = gk_usd * kur
    return {
        "ana": gk_tl,
        "ara": {"Gümrük kıymeti (USD)": gk_usd, "Gümrük kıymeti (TL)": gk_tl},
        "alternatifler": {
            "satıcı garantisi hariç tutulursa": (gk_usd - satici_garanti) * kur,
            "Mersin demurajı da eklenirse": (gk_usd + mersin_demuraj) * kur,
            "yükleme demurajı yerine Mersin boşaltma+bakım": (gk_usd + mersin_bosaltma + 250) * kur,
        },
    }


@soru("GM-2021-086", konu="Hesaplanmış kıymet yöntemi (malzeme, genel gider, %15 kâr, bedelsiz fiş)", resmi="D",
      siklar={"A": 26_335, "B": 27_900, "C": 30_760, "D": 31_335, "E": 32_085},
      birim="USD", kalip=["KIYMET_YONTEM", "KIYMET_UNSUR"])
def gm_2021_086():
    """10.000 elektrikli matkap için hesaplanmış kıymet (GK 25/2-d, GY 49): üretici maliyetleri + genel giderler + yurt dışı nakliye/sigorta üzerine %15 kâr + ithalatçının bedelsiz sağladığı fiş (5.000 USD)."""
    ithal_malzeme = 10_000
    yerli_malzeme = 8_000
    fabrika_sabit = 1_000
    uretim_ucret = 2_000
    dis_paketleme = 700
    satis_masraf = 400
    idari_masraf = 100
    ihrac_ulke_tasima = 100
    yurtdisi_nakliye_sigorta = 600
    bedelsiz_fis = 5_000            # İthalatçı tarafından ücretsiz sağlanan (GK 27/1-b-i); üretici kâr matrahına girmez
    yurtici_tasima = 1_000          # HARİÇ (GK 28/1-a)

    cif_maliyet = (ithal_malzeme + yerli_malzeme + fabrika_sabit + uretim_ucret
                   + dis_paketleme + satis_masraf + idari_masraf
                   + ihrac_ulke_tasima + yurtdisi_nakliye_sigorta)   # 22.900 USD
    kar = cif_maliyet * 0.15                                         # 3.435 USD
    gk = cif_maliyet + kar + bedelsiz_fis                            # 31.335 USD

    return {
        "ana": gk,
        "ara": {"Üretici CIF maliyeti": cif_maliyet, "%15 kâr": kar, "Bedelsiz elektrik fişi": bedelsiz_fis},
        "alternatifler": {
            "bedelsiz fiş unutulursa": cif_maliyet + kar,
            "kâr eklenmeden bedelsiz fiş eklenirse": cif_maliyet + bedelsiz_fis,
            "bedelsiz fişe de %15 kâr uygulanırsa": (cif_maliyet + bedelsiz_fis) * 1.15,
        },
    }


@soru("GM-2021-087", konu="Kısmen peşin kısmen mal mukabili ithalatta KDV matrahı (GV, KKDF, ÖTV)", resmi="C",
      siklar={"A": 108_000, "B": 123_072, "C": 123_552, "D": 124_848, "E": 131_274},
      birim="TL", kalip=["KDV_MATRAH", "OTV_NISPI", "KKDF", "DOVIZ"])
def gm_2021_087():
    """CIF 10.000 USD kolalı gazoz (2.000 USD peşin @8,50 TL, 8.000 USD mal mukabili; tescil kuru 8 TL). GV %9,6, KKDF %6, ÖTV %35, KDV %8. KDV matrahı (TL)."""
    cif_usd = 10_000
    pesin_usd = 2_000
    vadeli_usd = cif_usd - pesin_usd
    kur_tescil = 8.0                # GK md. 30: yükümlülüğün başladığı (tescil) tarihindeki kur esas alınır
    gv_orani = 0.096
    kkdf_orani = 0.06
    otv_orani = 0.35

    cif_tl = cif_usd * kur_tescil               # 80.000 TL
    gv = cif_tl * gv_orani                      # 7.680 TL
    kkdf = (vadeli_usd * kur_tescil) * kkdf_orani  # 3.840 TL (yalnız vadeli kısım)
    otv_matrahi = cif_tl + gv + kkdf            # 91.520 TL
    otv = otv_matrahi * otv_orani               # 32.032 TL
    kdv_matrahi = otv_matrahi + otv             # 123.552 TL

    kkdf_tum = cif_tl * kkdf_orani
    alt_tum_kkdf = (cif_tl + gv + kkdf_tum) * (1 + otv_orani)
    return {
        "ana": kdv_matrahi,
        "ara": {"CIF (TL)": cif_tl, "GV": gv, "KKDF (vadeli 8k USD)": kkdf, "ÖTV matrahı": otv_matrahi, "ÖTV": otv},
        "alternatifler": {
            "KKDF tüm CIF'e uygulanırsa": alt_tum_kkdf,
            "KKDF hariç tutulursa": (cif_tl + gv) * (1 + otv_orani),
        },
    }


@soru("GM-2021-088", konu="Aynı eşyanın satış bedeli yönteminde miktar düzeltmesi", resmi="C",
      siklar={"A": 4_000, "B": 5_000, "C": 6_000, "D": 7_000, "E": 9_000},
      birim="USD", kalip=["KIYMET_YONTEM"])
def gm_2021_088():
    """İlişkili toptancıya 2.000 adet×2 USD satış reddedilmiş; emsal toptan 3.000 adet×2,5 USD. Fiyat listesi toptan <2.500 adet için 3 USD, >=2.500 adet 2,5 USD; perakende 3,5 USD. Aynı eşya yöntemine göre kıymet."""
    adet = 2_000
    liste_toptan_2500_alti = 3.0    # GY md. 46/2: aynı ticari düzey (toptancı), miktar farkı fiyat listesiyle düzeltilir
    gk = adet * liste_toptan_2500_alti
    return {
        "ana": gk,
        "ara": {"Miktar": adet, "Düzeltilmiş toptancı birim fiyatı": liste_toptan_2500_alti},
        "alternatifler": {
            "beyan edilen ilişkili fiyat": adet * 2.0,
            "miktar düzeltmesi yapılmazsa (2,5 USD)": adet * 2.5,
            "perakende fiyatı alınırsa (3,5 USD)": adet * 3.5,
        },
    }


@soru("GM-2021-089", konu="Gümrük kıymeti: dolaylı ödeme, hudut nakliyesi, satış koşulu eğitim ve lisans", resmi="A",
      siklar={"A": 2_552_000, "B": 2_552_600, "C": 2_556_000, "D": 2_592_000, "E": 3_376_000},
      birim="TL", kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2021_089():
    """3 makine×100k USD CIF Amsterdam; Amsterdam-Kapıkule 4,5k, satıcı borcu 9k, ihraç demurajı 0,5k, teslimattan önce satış koşulu eğitim 2k, sözleşme gereği yazılım lisansı 3k dahil. Kur=8 TL."""
    kur = 8
    makine_cif_amsterdam = 3 * 100_000  # 300.000 USD DAHİL
    amsterdam_kapikule = 4_500          # DAHİL (GK 27/1-e, GY 43/1-e: kara sınır hudut gümrüğüne kadar)
    satici_borcu_ustlenme = 9_000       # DAHİL (GK 24/3-a: dolaylı ödeme)
    ihrac_liman_demuraj = 500           # DAHİL (GK 27/1-e, 2009/32 Genelge)
    egitim_teslimat_oncesi = 2_000      # DAHİL (GK 24/3-a: teslimattan önce + satış sözleşmesi koşulu)
    yazilim_lisans = 3_000              # DAHİL (GK 27/1-c, GY 56: sözleşmede hüküm var)
    # Hariç unsurlar:
    kapikule_istanbul = 500             # HARİÇ (GK 28/1-a)
    temettu = 100_000                   # HARİÇ (eşya ile ilgisiz)
    huzur_hakki = 3_000                 # HARİÇ (eşya ile ilgisiz)
    montaj_ithalat_sonrasi = 5_000      # HARİÇ (GK 28/1-b)
    tr_demuraj = 500                    # HARİÇ (GK 28/1-a, 2009/32 Genelge)

    gk_usd = (makine_cif_amsterdam + amsterdam_kapikule + satici_borcu_ustlenme
              + ihrac_liman_demuraj + egitim_teslimat_oncesi + yazilim_lisans)  # 319.000 USD
    gk_tl = gk_usd * kur                                                        # 2.552.000 TL
    return {
        "ana": gk_tl,
        "ara": {"Gümrük kıymeti (USD)": gk_usd, "Gümrük kıymeti (TL)": gk_tl},
        "alternatifler": {
            "Kapıkule-İstanbul nakliye veya TR demuraj eklenirse": (gk_usd + 500) * kur,
            "ithalat sonrası montaj eklenirse": (gk_usd + montaj_ithalat_sonrasi) * kur,
        },
    }


@soru("GM-2021-090", konu="İthalatta KDV matrahı: varış demurajı, tescil öncesi ardiye ve fazla mesai", resmi="B",
      siklar={"A": 2_556_600, "B": 2_556_700, "C": 2_556_900, "D": 2_557_100, "E": 2_557_400},
      birim="TL", kalip=["KDV_MATRAH", "DOVIZ"])
def gm_2021_090():
    """S89 verileriyle (diğer vergiler ihmal): GK (2.552.000) + TR boşaltma limanı demurajı (500 USD×8=4.000) + tescil öncesi ardiye (600) + tescil öncesi fazla mesai (100). KDV dahil tahlil (100), müşavirlik (500) ve tescil sonrası ardiye (400) hariç."""
    kur = 8
    gk_tl = 2_552_000
    tr_demuraj_tl = 500 * kur       # 4.000 TL DAHİL (2009/32 Genelge, KDVK 21/c)
    ardiye_tescil_oncesi = 600      # DAHİL (KDVK 21/c)
    fazla_mesai_tescil_oncesi = 100 # DAHİL (KDVK 21/b-c)
    # Hariç unsurlar:
    ardiye_tescil_sonrasi = 400     # HARİÇ (tescil sonrası)
    tahlil_kdv_dahil = 100          # HARİÇ (zaten KDV'li)
    musavirlik_kdv_dahil = 500      # HARİÇ (zaten KDV'li)

    kdv_matrahi = gk_tl + tr_demuraj_tl + ardiye_tescil_oncesi + fazla_mesai_tescil_oncesi
    return {
        "ana": kdv_matrahi,
        "ara": {
            "Gümrük kıymeti": gk_tl,
            "TR demuraj": tr_demuraj_tl,
            "Tescil öncesi ardiye": ardiye_tescil_oncesi,
            "Tescil öncesi fazla mesai": fazla_mesai_tescil_oncesi,
        },
        "alternatifler": {
            "fazla mesai hariç tutulursa": kdv_matrahi - fazla_mesai_tescil_oncesi,
            "tescil sonrası ardiye de eklenirse": kdv_matrahi + ardiye_tescil_sonrasi,
        },
    }


# =============================================================================
# GM 2022 (13 Kasım 2022) — Aritmetik Hesap Soruları (S41, S89–S100)
# =============================================================================

@soru("GM-2022-041", konu="Antrepo götürü teminatı (alan esaslı kademeli hesap, GY 527/2)", resmi="C",
      siklar={"A": 4_500_000, "B": 4_600_000, "C": 5_000_000, "D": 5_500_000, "E": 6_500_000},
      birim="TL", kalip=["TEMINAT"])
def gm_2022_041():
    """10.000 m² saha içinde 2.200 m² açık + 6.000 m² kapalı = 8.200 m² antrepo alanı için götürü teminat. Sınav tarihindeki (2022) GY 527/2 tutarları: ilk 1.000 m² 1.000.000 TL + sonraki her 1.000 m² (yukarı tamamlanır) 500.000 TL. (Güncel GY 527/2: 3M + 8×1M = 11.000.000 TL.)"""
    acik_alan = 2_200
    kapali_alan = 6_000
    antrepo_alani = acik_alan + kapali_alan               # 8.200 m² (sahanın tamamı olan 10.000 m² değil)
    ilave_dilim = math.ceil((antrepo_alani - 1_000) / 1_000)  # ceil(7.2) = 8 dilim (1.000 m² altı 1.000'e tamamlanır)

    # 2022 sınav tarihindeki GY md. 527/2 tutarları (GM-2022-068-A ile de teyitli):
    taban_2022 = 1_000_000
    artis_2022 = 500_000
    teminat_2022 = taban_2022 + ilave_dilim * artis_2022  # 5.000.000 TL

    # Güncel GY md. 527/2 tutarları (GUMRUK_MEVZUATI_TUMU.md:24519-24525):
    taban_guncel = 3_000_000
    artis_guncel = 1_000_000
    teminat_guncel = taban_guncel + ilave_dilim * artis_guncel  # 11.000.000 TL

    return {
        "ana": teminat_2022,
        "ara": {
            "Antrepo alanı (m²)": antrepo_alani,
            "İlk 1.000 m² sonrası dilim (yukarı yuvarlı)": ilave_dilim,
            "2022 GY 527/2 tutarı": teminat_2022,
            "Güncel GY 527/2 tutarı": teminat_guncel,
        },
        "alternatifler": {
            "güncel GY 527/2 (3.000.000 + 8×1.000.000)": teminat_guncel,
            "küsurat 1.000 m²'ye tamamlanmazsa (7,2 dilim)": taban_2022 + 7.2 * artis_2022,
            "aşağı yuvarlanırsa (7 dilim)": taban_2022 + 7 * artis_2022,
            "10.000 m² saha tamamı alınırsa (9 dilim)": taban_2022 + 9 * artis_2022,
        },
    }


@soru("GM-2022-089", konu="Gümrük kıymeti: dahili vergi düşümü, dolaylı ödeme, satış komisyonu, eğitim çelişkisi", resmi="A",
      siklar={"A": 105_500, "B": 106_000, "C": 106_500, "D": 108_500, "E": 111_500},
      birim="TL", kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2022_089():
    """EXW 80k USD (-1k ihraç dahili vergisi), +20k satıcı borcu, +500 iç nakliye, +900 navlun, +100 sigorta, +3k satış kom., +500 ihraç demurajı, +1k sözleşme çerçevesinde eğitim, +1,5k bedelsiz kumanda paneli. Kur=1 TL. (Resmî cevap A=105.500 eğitimi hariç tutmuştur.)"""
    kur = 1
    esya_bedeli = 80_000
    ihrac_dahili_vergisi = 1_000    # DÜŞÜLÜR (GY md. 45/1-g: faturada ayrı + alıcı lehine düzeltme)
    satici_borcu = 20_000           # DAHİL (GK 24/3-a)
    fabrika_liman = 500             # DAHİL (GK 27/1-e)
    navlun = 900                    # DAHİL (GK 27/1-e)
    sigorta = 100                   # DAHİL (GK 27/1-e)
    satis_komisyonu = 3_000         # DAHİL (GK 27/1-a-i)
    ihrac_demuraj = 500             # DAHİL (GK 27/1-e, 2009/32 Genelge)
    egitim_sozlesme = 1_000         # DAHİL (GK 24/3-a: sözleşme koşulları çerçevesinde satıcıya ödenmiş; 'ithalattan sonra' kaydı yok)
    kumanda_paneli = 1_500          # DAHİL (GK 27/1-b-i: Japonya'dan alınıp bedelsiz gönderilen)
    # Hariç unsurlar:
    montaj_ithalat_sonrasi = 5_000  # HARİÇ (GK 28/1-b)
    tr_demuraj = 500                # HARİÇ (GK 28/1-a)

    gk_egitim_dahil = (esya_bedeli - ihrac_dahili_vergisi + satici_borcu + fabrika_liman
                       + navlun + sigorta + satis_komisyonu + ihrac_demuraj
                       + egitim_sozlesme + kumanda_paneli) * kur     # 106.500 TL (şık C)
    gk_egitim_haric = gk_egitim_dahil - egitim_sozlesme * kur        # 105.500 TL (şık A — Resmî)

    return {
        "ana": gk_egitim_dahil,
        "ara": {
            "Net eşya bedeli (80k-1k)": esya_bedeli - ihrac_dahili_vergisi,
            "GK (eğitim dahil, GK 24/3-a)": gk_egitim_dahil,
            "GK (eğitim hariç, GK 28/1-b yorumu)": gk_egitim_haric,
        },
        "alternatifler": {
            "eğitim GK 28/1-b teknik yardım sayılarak hariç tutulursa": gk_egitim_haric,
            "eğitim hariç + TR demuraj eklenirse": gk_egitim_haric + tr_demuraj * kur,
            "eğitim dahil + montaj eklenirse": gk_egitim_dahil + montaj_ithalat_sonrasi * kur,
        },
    }


@soru("GM-2022-090", konu="İthalatta KDV matrahı (S89 devamı: TR demuraj, ardiye, fazla mesai)", resmi="A",
      siklar={"A": 107_000, "B": 107_500, "C": 107_700, "D": 108_000, "E": 110_000},
      birim="TL", kalip=["KDV_MATRAH"])
def gm_2022_090():
    """S89 devamı (diğer vergiler ihmal): GK + TR demuraj (500) + tescile kadar ardiye (500) + tescil öncesi fazla mesai (500). S89'daki eğitim farkından dolayı 108.000 (D) vs Resmî 107.000 (A)."""
    gk_egitim_dahil = 106_500
    gk_egitim_haric = 105_500
    tr_demuraj = 500                # DAHİL (2009/32 Genelge, KDVK 21/c)
    ardiye_tescil_oncesi = 500      # DAHİL (KDVK 21/c; tescil sonrası 500 TL hariç)
    fazla_mesai_tescil_oncesi = 500 # DAHİL (KDVK 21/b-c)
    # Hariç: tescil sonrası ardiye (500), gümrük müşaviri (1.000), Ankara nakliye (5.000)

    yurtici_vergisiz = tr_demuraj + ardiye_tescil_oncesi + fazla_mesai_tescil_oncesi  # 1.500 TL
    kdv_matrahi_ana = gk_egitim_dahil + yurtici_vergisiz            # 108.000 TL (şık D)
    kdv_matrahi_resmi = gk_egitim_haric + yurtici_vergisiz          # 107.000 TL (şık A — Resmî)

    return {
        "ana": kdv_matrahi_ana,
        "ara": {
            "GK (S89 ana çözüm)": gk_egitim_dahil,
            "KDVK 21/c eklemeleri (demuraj+ardiye+mesai)": yurtici_vergisiz,
        },
        "alternatifler": {
            "S89 resmî GK (105.500) esas alınıp eğitim KDV'ye de katılmazsa": kdv_matrahi_resmi,
            "S89 resmî GK (105.500) + tescil sonrası ardiye (500) eklenirse": kdv_matrahi_resmi + 500,
        },
    }


@soru("GM-2022-091", konu="Bedelsiz kullanılmış araç ithalatında KDV, diplomatik indirim ve amortisman", resmi="B",
      siklar={"A": 27_000, "B": 31_500, "C": 32_400, "D": 35_000, "E": 36_000},
      birim="EUR", kalip=["KULLANILMIS_TASIT", "KIYMET_UNSUR"])
def gm_2022_091():
    """2020 model/2020 alış, 2022 ithalat; %10 KDV dahil 55.000 EUR, %10 diplomatik indirim (faturada ayrı). Vergilere esas kıymet (EUR)."""
    kdv_dahil_fiyat = 55_000
    kdv_orani = 0.10
    diplomatik_indirim = 0.10
    # Model yılı = alış yılı (2020), ithalat 2022 → 2020: %0, 2021: %20, 2022: %10 (normal amortisman toplam %30)
    amortisman_orani = 0.20 + 0.10

    kdvsiz_fiyat = kdv_dahil_fiyat / (1 + kdv_orani)        # 50.000 EUR
    net_alis_fiyati = kdvsiz_fiyat * (1 - diplomatik_indirim)  # 45.000 EUR
    vergiye_esas_kiymet = net_alis_fiyati * (1 - amortisman_orani)  # 31.500 EUR

    return {
        "ana": vergiye_esas_kiymet,
        "ara": {
            "KDV hariç fiyat": kdvsiz_fiyat,
            "Diplomatik indirim sonrası": net_alis_fiyati,
            "Toplam amortisman (%20+%10)": net_alis_fiyati * amortisman_orani,
        },
        "alternatifler": {
            "azalan bakiye amortisman (%20 sonra kalanın %10'u)": net_alis_fiyati * 0.80 * 0.90,
            "diplomatik indirim düşülmezse": kdvsiz_fiyat * (1 - amortisman_orani),
            "2020 yılına da amortisman uygulanırsa (%40)": net_alis_fiyati * 0.60,
        },
    }


@soru("GM-2022-092", konu="Gümrük kıymeti: FOB + navlun + sigorta; çoğaltma hakkı, montaj ve reklam hariç", resmi="A",
      siklar={"A": 509_000, "B": 510_000, "C": 519_000, "D": 520_000, "E": 525_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2022_092():
    """FOB 500k + navlun 8k + sigorta 1k dahil; Türkiye'de çoğaltma hakkı (10k), ithalat sonrası montaj (1k) ve kendi adına pazarlama/reklam (5k) hariç."""
    fob = 500_000
    navlun = 8_000                  # DAHİL (GK 27/1-e)
    sigorta = 1_000                 # DAHİL (GK 27/1-e)
    # Hariç unsurlar:
    cogaltma_royalti = 10_000       # HARİÇ (GK 27/5-a, 28/1-d)
    montaj_sonrasi = 1_000          # HARİÇ (GK 28/1-b)
    pazarlama_reklam = 5_000        # HARİÇ (GK 24/3-b)

    gk = fob + navlun + sigorta
    return {
        "ana": gk,
        "ara": {"CIF / Gümrük kıymeti": gk},
        "alternatifler": {
            "montaj eklenirse": gk + montaj_sonrasi,
            "çoğaltma hakkı eklenirse": gk + cogaltma_royalti,
        },
    }


@soru("GM-2022-093", konu="Sigara ithalatında ÖTV III (B) cetveli hesabı (nispi, asgari maktu, maktu)", resmi="E",
      siklar={"A": 7_200, "B": 16_000, "C": 16_900, "D": 18_000, "E": 18_900},
      birim="TL", kalip=["OTV_NISPI", "OTV_MAKTU"])
def gm_2022_093():
    """1.000 paket (20'li = 20.000 dal) sigara; CIF 8.000 TL, perakende satış fiyatı 30 TL/paket, GV %50, nispi ÖTV %60, AMV 0,80 TL/dal, MV 0,90 TL/paket. Toplam ÖTV."""
    paket = 1_000
    paket_ici_adet = 20
    toplam_dal = paket * paket_ici_adet     # 20.000 dal
    perakende_fiyat = 30.0                  # TL/paket (ÖTVK md. 11/4: III-B matrahı perakende satış fiyatıdır)
    nispi_oran = 0.60
    amv_birim = 0.80                        # TL/dal
    mv_birim = 0.90                         # TL/paket (20'li)

    perakende_toplam = paket * perakende_fiyat          # 30.000 TL
    nispi_otv = perakende_toplam * nispi_oran           # 18.000 TL
    asgari_maktu_otv = toplam_dal * amv_birim           # 16.000 TL
    maktu_otv = paket * mv_birim                        # 900 TL
    # ÖTVK md. 11/5: maktu vergi + max(nispi, asgari maktu)
    toplam_otv = max(nispi_otv, asgari_maktu_otv) + maktu_otv  # 18.900 TL

    return {
        "ana": toplam_otv,
        "ara": {
            "Perakende satış toplamı": perakende_toplam,
            "Nispi ÖTV (%60)": nispi_otv,
            "Asgari maktu ÖTV (20.000×0,80)": asgari_maktu_otv,
            "Maktu ÖTV (1.000×0,90)": maktu_otv,
        },
        "alternatifler": {
            "maktu vergi unutulursa": max(nispi_otv, asgari_maktu_otv),
            "asgari maktu + maktu alınırsa": asgari_maktu_otv + maktu_otv,
            "CIF+GV üzerinden nispi alınırsa": (8_000 * 1.50) * nispi_oran,
        },
    }


@soru("GM-2022-094", konu="ÖTV ve KDV toplamı: yardım, satın alma komisyonu, Türkiye'de alınan plan çelişkisi", resmi="D",
      siklar={"A": 420_000, "B": 452_000, "C": 455_200, "D": 466_200, "E": 471_200},
      birim="TL", kalip=["KIYMET_UNSUR", "OTV_NISPI", "KDV_MATRAH", "DOVIZ"])
def gm_2022_094():
    """CIF 90k + Çin'den bedelsiz malzeme 10k = GK 100k USD (1M TL); Türkiye'de dahili vergileri ödenmiş 5k USD plan, Çin'de 1k USD satın alma komisyonu, 1k TL KDV dahil müşavirlik. GV %10, ÖTV %20, KDV %10, kur=10 TL."""
    kur = 10
    cif_tl = 90_000 * kur               # 900.000 TL
    bedelsiz_malzeme_tl = 10_000 * kur  # 100.000 TL — GK 27/1-b-i DAHİL
    tr_plan_tl = 5_000 * kur            # 50.000 TL — GK 27/1-b-iv HARİÇ (TR'de yapıldı); dahili vergileri ödendi → KDVK 21/c & ÖTVK 11/3 HARİÇ
    satin_alma_kom_tl = 1_000 * kur     # 10.000 TL — GK 28/1-e HARİÇ; yurt dışı vergilendirilmemiş gider → KDVK 21/c & ÖTVK 11/3 DAHİL
    gv_orani = 0.10
    otv_orani = 0.20
    kdv_orani = 0.10

    # Mevzuata uygun ana çözüm (ÖTVK md. 11/3 = "hesaplanacak ÖTV hariç, KDV matrahını oluşturan unsurlar"):
    gk = cif_tl + bedelsiz_malzeme_tl                   # 1.000.000 TL
    gv = gk * gv_orani                                  # 100.000 TL
    otv_matrahi = gk + gv + satin_alma_kom_tl           # 1.110.000 TL
    otv = otv_matrahi * otv_orani                       # 222.000 TL
    kdv_matrahi = otv_matrahi + otv                     # 1.332.000 TL
    kdv = kdv_matrahi * kdv_orani                       # 133.200 TL
    toplam_ana = gv + otv + kdv                         # 455.200 TL (şık C)

    # Resmî cevabı (D = 466.200 TL) üreten yorum: TR planı ÖTV matrahına dahil, KDV matrahına hariç!
    otv_resmi = (gk + gv + satin_alma_kom_tl + tr_plan_tl) * otv_orani  # 1.160.000 × 0,20 = 232.000 TL
    kdv_resmi = (gk + gv + satin_alma_kom_tl + otv_resmi) * kdv_orani   # 1.342.000 × 0,10 = 134.200 TL
    toplam_resmi_yorum = gv + otv_resmi + kdv_resmi                     # 466.200 TL (şık D)

    # Diğer alternatifler:
    otv_komsuz = (gk + gv) * otv_orani
    toplam_komsuz = gv + otv_komsuz + (gk + gv + otv_komsuz) * kdv_orani  # 452.000 TL (şık B)
    otv_plan_ikisinde = otv_resmi
    toplam_plan_ikisinde = gv + otv_plan_ikisinde + (gk + gv + satin_alma_kom_tl + tr_plan_tl + otv_plan_ikisinde) * kdv_orani  # 471.200 TL (şık E)

    return {
        "ana": toplam_ana,
        "ara": {
            "Gümrük kıymeti": gk,
            "GV (%10)": gv,
            "ÖTV matrahı (ana)": otv_matrahi,
            "ÖTV (ana)": otv,
            "KDV matrahı (ana)": kdv_matrahi,
            "KDV (ana)": kdv,
        },
        "alternatifler": {
            "TR planı ÖTV matrahına dahil, KDV matrahına hariç (resmî yorum)": toplam_resmi_yorum,
            "satın alma komisyonu da ÖTV/KDV matrahına girmezse": toplam_komsuz,
            "TR planı hem ÖTV hem KDV matrahına girerse": toplam_plan_ikisinde,
        },
    }


@soru("GM-2022-095", konu="Noksan KDV beyanında kendiliğinden bildirim indirimi (GK 234/1-b ve 234/3)", resmi="C",
      siklar={"A": "GK 241/1", "B": 1_000, "C": 3_000, "D": 4_500, "E": 30_000},
      birim="TL", kalip=["CEZA_234", "EKSIK_KIYMET_CEZA", "PISMANLIK_INDIRIM"])
def gm_2022_095():
    """Kıymet yanlış beyanı nedeniyle 10.000 TL noksan KDV ödenmiş; idare tespiti olmadan yükümlüce bildirilmiş (GK 234/3 → %10)."""
    noksan_kdv = 10_000
    ceza_tam = noksan_kdv * 3               # 30.000 TL (GK md. 234/1-b, KDVK md. 51)
    ceza_bildirim = ceza_tam * 0.10         # 3.000 TL (GK md. 234/3: %10 nispetinde)
    return {
        "ana": ceza_bildirim,
        "ara": {"Noksan KDV": noksan_kdv, "GK 234/1-b tam ceza (3 kat)": ceza_tam, "GK 234/3 (%10)": ceza_bildirim},
        "alternatifler": {
            "kendiliğinden bildirim indirimi uygulanmazsa": ceza_tam,
            "KDV farkının %10'u alınırsa (3 kat unutulursa)": noksan_kdv * 0.10,
        },
    }


@soru("GM-2022-096", konu="Gümrük kıymeti: bedelsiz aksam ve üreticiye taşıma bedeli (assist)", resmi="D",
      siklar={"A": 56_000, "B": 56_500, "C": 59_000, "D": 60_000, "E": 60_500},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2022_096():
    """100 TV × FOB 500 + 5k navlun/sigorta + 4k Çin aksamı + 1k aksamın Japonya'ya taşınması dahil; 500 USD TR reklamı hariç."""
    fob = 100 * 500                 # 50.000 USD
    navlun_sigorta = 5_000          # DAHİL (GK 27/1-e)
    aksam_cin = 4_000               # DAHİL (GK 27/1-b-i)
    aksam_tasima = 1_000            # DAHİL (GK 27/1-b-i, GY Ek-8: üreticiye teslim maliyeti)
    reklam_tr = 500                 # HARİÇ (GK 24/3-b)

    gk = fob + navlun_sigorta + aksam_cin + aksam_tasima
    return {
        "ana": gk,
        "ara": {"FOB": fob, "CIF": fob + navlun_sigorta, "Yardım (aksam+taşıma)": aksam_cin + aksam_tasima},
        "alternatifler": {
            "aksam taşıma gideri unutulursa": gk - aksam_tasima,
            "TR reklamı eklenirse": gk + reklam_tr,
        },
    }


@soru("GM-2022-097", konu="Viski ithalatında ÖTV III (A) cetveli hesabı (saf alkol litresi × AMV vs nispi)", resmi="B",
      siklar={"A": 50, "B": 180, "C": 230, "D": 240, "E": 450},
      birim="TL", kalip=["OTV_NISPI", "OTV_MAKTU", "DOVIZ"])
def gm_2022_097():
    """22.08 tarife pozisyonlu %40 alkollü, 0,75 L, CIF 10 USD (kur 10 TL) 1 şişe viski. Nispi ÖTV %50, AMV 600 TL/L (saf alkol). Diğer vergiler hariç."""
    cif_tl = 10 * 10                # 100 TL
    hacim_l = 0.75
    alkol_orani = 0.40
    nispi_oran = 0.50
    amv_litre = 600.0               # TL / saf alkol litresi

    nispi_otv = cif_tl * nispi_oran                     # 50 TL
    asgari_maktu = hacim_l * alkol_orani * amv_litre    # 0,30 × 600 = 180 TL
    otv = max(nispi_otv, asgari_maktu)                  # ÖTVK md. 11/5: III-A cetveli → max(nispi, AMV)

    return {
        "ana": otv,
        "ara": {"CIF (TL)": cif_tl, "Nispi ÖTV (%50)": nispi_otv, "Saf alkol (L)": hacim_l * alkol_orani, "AMV": asgari_maktu},
        "alternatifler": {
            "nispi ve AMV toplanırsa": nispi_otv + asgari_maktu,
            "0,75 L unutulursa (0,40×600)": alkol_orani * amv_litre,
            "alkol oranı unutulursa (0,75×600)": hacim_l * amv_litre,
        },
    }


@soru("GM-2022-098", konu="Gümrük kıymeti: satış koşulu patent royaltisi vs montaj ve TR üretim royaltisi", resmi="B",
      siklar={"A": 750, "B": 850, "C": 1_350, "D": 1_750, "E": 2_350},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2022_098():
    """10 demonte makine CIF 750 USD + satıcının talep ettiği adet başı 10 USD patent royaltisi (100 USD) dahil; ithalat sonrası montaj teknisyeni (500) ve TR'de üretim plan/tasarım royaltisi (1.000) hariç."""
    cif = 750
    adet = 10
    royalti_patent = adet * 10      # 100 USD DAHİL (GK 27/1-c, GY 56/4: satıcı 3. kişiye ödenmesini talep etmiş)
    montaj_teknisyen = 500          # HARİÇ (GK 28/1-b: ithalattan sonra montaj/teknik yardım)
    tr_uretim_royalti = 1_000       # HARİÇ (GK 27/5-a, 28/1-d: Türkiye'de çoğaltma/üretim hakkı)

    gk = cif + royalti_patent
    return {
        "ana": gk,
        "ara": {"CIF": cif, "Patent royaltisi (10×10)": royalti_patent},
        "alternatifler": {
            "montaj teknisyeni eklenirse": gk + montaj_teknisyen,
            "TR üretim royaltisi eklenirse": gk + tr_uretim_royalti,
        },
    }


@soru("GM-2022-099", konu="Saat ithalatında min/max maktu sınırlı Gümrük Vergisi ve İGV toplamı", resmi="C",
      siklar={"A": 1_000, "B": 1_450, "C": 2_500, "D": 5_000, "E": 6_500},
      birim="EUR", kalip=["MIN_MAX", "IGV"])
def gm_2022_099():
    """5.000 adet saat × 2 EUR = 10.000 EUR; GV %4,5 MIN 0,3 EUR/adet MAX 0,8 EUR/adet; İGV %10. Toplam GV + İGV (EUR)."""
    adet = 5_000
    kiymet = adet * 2               # 10.000 EUR
    gv_nispi = kiymet * 0.045       # 450 EUR
    gv_min = adet * 0.30            # 1.500 EUR
    gv_max = adet * 0.80            # 4.000 EUR
    gv = min(max(gv_nispi, gv_min), gv_max)  # 1.500 EUR (nispi < min → min uygulanır)
    igv = kiymet * 0.10             # 1.000 EUR
    toplam = gv + igv               # 2.500 EUR

    return {
        "ana": toplam,
        "ara": {"Kıymet": kiymet, "Nispi GV (%4,5)": gv_nispi, "Min GV": gv_min, "Max GV": gv_max, "Uygulanan GV": gv, "İGV (%10)": igv},
        "alternatifler": {
            "min sınır unutulup nispi GV + İGV alınırsa": gv_nispi + igv,
            "max GV + İGV alınırsa": gv_max + igv,
        },
    }


@soru("GM-2022-100", konu="Gümrük kıymeti: satış koşulu marka ve dağıtım/tekrar satış lisansı vs çoğaltma hakkı", resmi="D",
      siklar={"A": 5_000, "B": 6_000, "C": 7_000, "D": 8_000, "E": 13_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2022_100():
    """1.000 çanta × CIF 5 USD; satış koşullarına göre 2 USD/adet marka lisansı + 1 USD/adet dağıtım/tekrar satış lisansı dahil; 5.000 USD çoğaltma hakkı hariç."""
    adet = 1_000
    cif = adet * 5                  # 5.000 USD
    marka_lisans = adet * 2         # 2.000 USD DAHİL (GK 27/1-c, GY 56/3-a)
    dagitim_lisans = adet * 1       # 1.000 USD DAHİL (GK 27/5-b mefhum-u muhalifi: satış koşulu olduğu için dahil)
    cogaltma_hakki = 5_000          # HARİÇ (GK 27/5-a, 28/1-d)

    gk = cif + marka_lisans + dagitim_lisans
    return {
        "ana": gk,
        "ara": {"CIF": cif, "Marka lisansı": marka_lisans, "Dağıtım/tekrar satış lisansı": dagitim_lisans},
        "alternatifler": {
            "dağıtım lisansı hariç tutulursa": cif + marka_lisans,
            "çoğaltma hakkı da eklenirse": gk + cogaltma_hakki,
        },
    }


# =============================================================================
# HESAP_DEGIL — Salt bilgi soruları (ORAN-TUTAR / MATRAH kalıplı adaylar)
# =============================================================================

hesap_degil("GM-2021-018", "OKSB özel koşulu asgari işçi sayısı (30); salt mevzuat bilgisi, aritmetik yok")
hesap_degil("GM-2021-022", "Geri gelen eşyada özel amaçlı kullanım vergi oranı kuralı; salt bilgi, aritmetik yok")
hesap_degil("GM-2021-071", "Kısmi muafiyet suretiyle geçici ithalatta aylık %3 oranı; salt bilgi, aritmetik yok")
hesap_degil("GM-2022-005", "KKDF kesintisinde esas alınacak kur türü (TCMB döviz alış kuru); salt bilgi, aritmetik yok")
hesap_degil("GM-2022-050", "Altından mamul ziynet ve sikke altınlarda KDV özel matrah tanımı (KDVK md. 23/e); salt bilgi, aritmetik yok")
hesap_degil("GM-2022-057", "ÖTV III (A) cetveli vergileme yöntemi tanımı (ÖTVK md. 11/5); salt bilgi, aritmetik yok")


# =============================================================================
# GM 2023–2024
# =============================================================================
# =============================================================================
# GM 2023 (5 Kasım 2023)
# =============================================================================

@soru("GM-2023-068", konu="Uzlaşılan idari para cezasında peşin ödeme indirimi", resmi="E",
      siklar={"A": 6_000, "B": 18_000, "C": 40_000, "D": 45_000, "E": 60_000},
      birim="TL", kalip=["UZLASMA", "PESIN_ODEME"])
def gm_2023_068():
    """Uzlaşma sonucu 60.000 TL İPC üzerinde uzlaşılmış; Kabahatler Kanunu peşin ödeme indirimi talep edilmiştir."""
    uzlasilan_ceza = 60_000
    # GK md. 244/6 ve Gümrük Uzlaşma Yönetmeliği md. 23/1 uyarınca uzlaşılan cezalarda
    # 5326 sayılı Kabahatler Kanunu md. 17/6 kapsamındaki %25 peşin ödeme indiriminden yararlanılamaz.
    odenecek = uzlasilan_ceza
    pesin_indirim_uygulansaydi = uzlasilan_ceza * 0.75
    return {
        "ana": odenecek,
        "ara": {"Uzlaşılan ceza": uzlasilan_ceza, "Peşin ödeme indirimi": 0},
        "alternatifler": {
            "5326 s.K. 17/6 %25 peşin ödeme indirimi uygulansaydı": pesin_indirim_uygulansaydi,
        },
    }


@soru("GM-2023-069", konu="Başka idare tespitinden sonra GK 234/3 talebi ve kıymet farkı cezası", resmi="E",
      siklar={"A": 7_500, "B": 11_250, "C": 12_500, "D": 25_000, "E": 75_000},
      birim="TL", kalip=["CEZA_234", "EKSIK_KIYMET_CEZA", "PISMANLIK_INDIRIM"])
def gm_2023_069():
    """(X) idaresinde 25.000 TL eksik vergi tespit edildikten sonra aynı işlemin diğer yarısı için (Y) idaresine GK 234/3 başvurusu yapılmıştır."""
    eksik_vergi = 25_000
    # 22.09.2014/2888552 sayılı GGM yazısı gereği son 6 ay içinde başka bir gümrük idaresince
    # aynı konudaki aykırılık tespit edilmişse GK md. 234/3 (%10) indirimi uygulanmaz;
    # GK md. 234/1-b gereği vergi farkının 3 katı idari para cezası tatbik edilir.
    ceza_3_kat = eksik_vergi * 3
    ceza_234_3 = ceza_3_kat * 0.10
    ceza_yarisi = eksik_vergi * 0.50
    return {
        "ana": ceza_3_kat,
        "ara": {"Eksik gümrük vergisi": eksik_vergi, "GK 234/1-b ceza katsayısı": 3},
        "alternatifler": {
            "GK 234/3 (%10) indirimi uygulansaydı": ceza_234_3,
            "GK 234/1-c (yarısı) uygulansaydı": ceza_yarisi,
            "1 kat ceza uygulansaydı": eksik_vergi,
        },
    }


@soru("GM-2023-072", konu="EXW tıbbi cihaz ithalatında gümrük kıymeti (kur baskı hatası notlu)", resmi="A",
      siklar={"A": 5_070_000, "B": 5_080_000, "C": 5_085_000, "D": 5_100_000, "E": 5_105_000},
      birim="TL", kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2023_072():
    """EXW 500.000 USD tıbbi cihaz + fabrika-liman nakliye, bağımsız test, navlun-sigorta, antrepo ardiye ve yurt içi nakliye."""
    # Kitapçıkta '1 ABD Doları = 1 TL' yazsa da tüm şıklar (5.070.000-5.105.000 TL) 1 USD = 10 TL kuruyla üretilmiştir (baskı hatası).
    kur = 10
    exw_bedel = 500_000           # USD - GK 24
    fabrika_liman = 2_000         # USD - GK 27/1-e (giriş limanına kadar taşıma)
    bagimsiz_test = 1_000         # USD - sözleşmeden bağımsız, satış koşulu değil -> kıymete HARİÇ
    navlun_sigorta = 5_000        # USD - GK 27/1-e
    ardiye_tescil_oncesi = 1_500  # USD - giriş limanı sonrası -> kıymete HARİÇ
    ardiye_tescil_sonrasi = 500   # USD - giriş limanı sonrası -> kıymete HARİÇ
    yurt_ici_nakliye = 5_000      # TL - GK 28/1-a -> kıymete HARİÇ

    gk_usd = exw_bedel + fabrika_liman + navlun_sigorta
    gk_tl = gk_usd * kur
    return {
        "ana": gk_tl,
        "ara": {
            "Gümrük kıymeti (USD)": gk_usd,
            "Uygulanan kur (şıklara göre)": kur,
            "Gümrük kıymeti (TL)": gk_tl,
        },
        "alternatifler": {
            "kitapçıktaki baskı hatası kuruyla (1 USD = 1 TL)": gk_usd * 1,
            "bağımsız test ücreti (1.000 USD) eklenseydi": (gk_usd + bagimsiz_test) * kur,
            "tescil öncesi ardiye (1.500 USD) eklenseydi": (gk_usd + ardiye_tescil_oncesi) * kur,
            "test + tüm ardiye (3.000 USD) eklenseydi": (gk_usd + bagimsiz_test + ardiye_tescil_oncesi + ardiye_tescil_sonrasi) * kur,
            "test + tüm ardiye + yurt içi nakliye eklenseydi": (gk_usd + bagimsiz_test + ardiye_tescil_oncesi + ardiye_tescil_sonrasi) * kur + yurt_ici_nakliye,
        },
    }


@soru("GM-2023-073", konu="S72 devamı ithalatta KDV matrahı (kur baskı hatası notlu)", resmi="D",
      siklar={"A": 5_070_000, "B": 5_080_000, "C": 5_085_000, "D": 5_095_000, "E": 5_150_000},
      birim="TL", kalip=["KDV_MATRAH", "KIYMET_UNSUR", "DOVIZ"])
def gm_2023_073():
    """S72 verilerine göre (diğer vergiler ihmal) ithalatta KDV matrahı."""
    kur = 10  # Kitapçıktaki '1 USD = 1 TL' ifadesi baskı hatası; tüm şıklar 1 USD = 10 TL kuruyla hesaplanmış.
    gk_usd = 500_000 + 2_000 + 5_000  # 507.000 USD
    bagimsiz_test = 1_000             # USD - teslimden/tescilden önce yurt dışında ödenen vergilendirilmeyen gider (KDVK 21/c -> DAHİL)
    ardiye_tescil_oncesi = 1_500      # USD - tescil öncesi antrepo ardiyesi (KDVK 21/c -> DAHİL)
    ardiye_tescil_sonrasi = 500       # USD - tescil sonrası -> HARİÇ
    yurt_ici_nakliye = 5_000          # TL - tescil sonrası -> HARİÇ

    kdv_matrah_usd = gk_usd + bagimsiz_test + ardiye_tescil_oncesi
    kdv_matrah_tl = kdv_matrah_usd * kur
    return {
        "ana": kdv_matrah_tl,
        "ara": {
            "Gümrük kıymeti (TL)": gk_usd * kur,
            "Bağımsız test ücreti (TL)": bagimsiz_test * kur,
            "Tescil öncesi ardiye (TL)": ardiye_tescil_oncesi * kur,
        },
        "alternatifler": {
            "kitapçıktaki baskı hatası kuruyla (1 USD = 1 TL)": kdv_matrah_usd * 1,
            "bağımsız test ücreti (1.000 USD) hariç tutulsaydı": (gk_usd + ardiye_tescil_oncesi) * kur,
            "tescil öncesi ardiye hariç, yalnız test eklenseydi": (gk_usd + bagimsiz_test) * kur,
        },
    }


@soru("GM-2023-074", konu="Kendi kendini taşıyan kuru yük gemisinin gümrük kıymeti", resmi="D",
      siklar={"A": 5_000_000, "B": 5_100_000, "C": 5_130_000, "D": 5_131_000, "E": 5_141_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2023_074():
    """Güney Kore'den 5.000.000 USD'ye alınan ve kendi gücüyle getirilen geminin gümrük kıymeti."""
    gemi_bedeli = 5_000_000
    bakim_servis = 10_000   # Yolculuk öncesi bakım-servis: 2008/24 Genelge kapsamı dışında -> HARİÇ
    akaryakit = 100_000     # 2008/24 Genelge -> nakliye gideri olarak DAHİL
    liman_hizmeti = 1_000   # 2008/24 Genelge -> nakliye gideri olarak DAHİL
    personel = 30_000       # 2008/24 Genelge -> nakliye gideri olarak DAHİL

    gk = gemi_bedeli + akaryakit + liman_hizmeti + personel
    return {
        "ana": gk,
        "ara": {
            "Gemi bedeli": gemi_bedeli,
            "Nakliye sayılan giderler (akaryakıt + liman + personel)": akaryakit + liman_hizmeti + personel,
        },
        "alternatifler": {
            "bakım ve servis (10.000 USD) de eklenseydi": gk + bakim_servis,
            "liman hizmeti (1.000 USD) hariç tutulsaydı": gemi_bedeli + akaryakit + personel,
        },
    }


@soru("GM-2023-075", konu="Serbest bölgeden ithalatta ayrı gösterilen depolama masrafı (GK 161)", resmi="B",
      siklar={"A": 13_500, "B": 14_500, "C": 15_000, "D": 15_500, "E": 16_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2023_075():
    """(A) 10.000 EXW + 3.000 navlun + 500 komisyon ile serbest bölgeye getirip (B)'ye 15.500 USD'ye (1.000 USD depolama ayrı gösterilmiş) satmıştır."""
    # (B)'nin Türkiye'ye ithali için esas satış bedeli (A)->(B) satış faturasıdır (15.500 USD).
    # GK md. 161/1: Serbest bölgede depolanma ve muhafaza masrafı fiyattan ayrı gösterildiği takdirde gümrük kıymetine dahil edilmez.
    # (A)'nın Tayvan'daki satın alma komisyonu (500 USD) zaten (A)'nın maliyetidir ve satın alma komisyonu niteliğindedir.
    satis_fiyati = 15_500
    serbest_bolge_depolama = 1_000
    a_satin_alma_komisyonu = 500
    a_ilk_maliyet = 10_000 + 3_000 + a_satin_alma_komisyonu

    gk = satis_fiyati - serbest_bolge_depolama
    return {
        "ana": gk,
        "ara": {"Serbest bölge satış faturası": satis_fiyati, "Ayrı gösterilen depolama düşümü (GK 161/1)": serbest_bolge_depolama},
        "alternatifler": {
            "depolama düşülmeseydi": satis_fiyati,
            "A'nın Tayvan alış maliyeti (10.000+3.000+500) esas alınsaydı": a_ilk_maliyet,
            "depolama düşülüp 500 komisyon eklenseydi": gk + a_satin_alma_komisyonu,
        },
    }


@soru("GM-2023-076", konu="Gözetim kıymetli ithalatta vergiler dahil toplam ödeme", resmi="C",
      siklar={"A": 1_250, "B": 1_254, "C": 1_270, "D": 1_300, "E": 1_320},
      birim="TL", kalip=["KDV_MATRAH", "KIYMET_UNSUR"])
def gm_2023_076():
    """10 adet CIF 95 USD mal satın alınmış; gözetim gereği 100 USD/adet (1.000 USD) beyan edilmiş. %10 GV, %20 KDV; 1 USD = 1 TL."""
    kur = 1
    adet = 10
    gercek_odeme = adet * 95 * kur     # 950 TL (satıcıya fiilen ödenen tutar)
    beyan_gk = adet * 100 * kur        # 1.000 TL (gözetim kıymeti üzerinden vergi matrahı)
    gv_orani = 0.10
    kdv_orani = 0.20

    gv = beyan_gk * gv_orani           # 100 TL
    kdv_matrahi = beyan_gk + gv        # 1.100 TL
    kdv = kdv_matrahi * kdv_orani      # 220 TL
    toplam_odeme = gercek_odeme + gv + kdv

    return {
        "ana": toplam_odeme,
        "ara": {"Satıcıya ödenen bedel": gercek_odeme, "GV": gv, "KDV matrahı": kdv_matrahi, "KDV": kdv},
        "alternatifler": {
            "mal bedeli de 1.000 TL alınsaydı (gümrüklenmiş değer)": beyan_gk + gv + kdv,
            "vergiler gerçek fatura (950 TL) üzerinden hesaplansaydı": gercek_odeme + gercek_odeme * 0.10 + gercek_odeme * 1.10 * 0.20,
        },
    }


@soru("GM-2023-077", konu="Tekstil makineleri ithalatında yardımlar, yazılım ve montaj (GK 27-28)", resmi="A",
      siklar={"A": 5_032_000, "B": 5_033_000, "C": 5_037_000, "D": 5_042_000, "E": 5_047_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2023_077():
    """100 adet tekstil makinesi CIF 5.000.000 USD + alıcı katkıları, Türkiye/Hindistan yazılımları, reklam, montaj ve test."""
    fatura_cif = 5_000_000
    girdi_alici_payi = 30_000 / 2   # 15.000 USD - A'nın Z'ye ödediği üretim girdisi payı (GK 24/3-a, 27/1-b-i -> DAHİL)
    kontrol_paneli = 10_000         # Tayvan'dan bedelsiz sağlanan aksam (GK 27/1-b-i -> DAHİL)
    tr_yazilim = 10_000             # Türkiye'deki (B) firmasından: GK 27/1-b-iv yalnız Türkiye DIŞINDA yapılanlar -> HARİÇ
    hindistan_donanim = 7_000       # A'nın karşıladığı teknik donanım (GK 27/1-b-i -> DAHİL)
    hindistan_yazilim = 8_000       # Üretici Z tarafından karşılanmış (fatura fiyatına zaten dahil) -> ayrıca EKLENMEZ
    reklam_tanitim = 10_000         # Alıcının kendi hesabına pazarlama (GY 44/2) -> HARİÇ
    ithal_sonrasi_montaj = 5_000    # GK 28/1-b -> HARİÇ
    ithal_sonrasi_test = 1_000      # İthalat sonrası bağımsız test -> HARİÇ

    gk = fatura_cif + girdi_alici_payi + kontrol_paneli + hindistan_donanim
    return {
        "ana": gk,
        "ara": {
            "CIF fatura": fatura_cif,
            "Girdi alıcı payı": girdi_alici_payi,
            "Kontrol paneli (Tayvan)": kontrol_paneli,
            "Teknik donanım (Hindistan)": hindistan_donanim,
        },
        "alternatifler": {
            "ithal sonrası test (1.000 USD) eklenseydi": gk + ithal_sonrasi_test,
            "ithal sonrası montaj (5.000 USD) eklenseydi": gk + ithal_sonrasi_montaj,
            "Türkiye'deki yazılım (10.000 USD) eklenseydi": gk + tr_yazilim,
            "girdi tamamı (30.000 USD) eklenseydi": gk + 15_000,
        },
    }


@soru("GM-2023-078", konu="Distribütör tarafından satmak üzere 87.03 araç ithalinde vergiler toplamı", resmi="C",
      siklar={"A": 16_000, "B": 19_000, "C": 22_000, "D": 27_500, "E": 32_800},
      birim="TL", kalip=["IGV", "OTV_NISPI", "KDV_MATRAH"])
def gm_2023_078():
    """Motorlu araç ticareti yapan distribütör 50.000 USD (1 USD = 1 TL) 87.03 aracı satmak üzere ithal etmektedir. GV %10, İGV %10, ÖTV %15, KDV %20."""
    gk = 50_000
    gv = gk * 0.10       # 5.000 TL
    igv = gk * 0.10      # 5.000 TL
    # ÖTVK md. 1/1-b ve 2/1-b: Kayıt ve tescile tabi 87.03 aracın motorlu araç ticareti yapanlarca
    # satmak amacıyla ithali 'ilk iktisap' sayılmadığından ithalatta ÖTV doğmaz (ÖTV = 0).
    otv = 0
    kdv_matrahi = gk + gv + igv + otv   # 60.000 TL
    kdv = kdv_matrahi * 0.20            # 12.000 TL
    toplam = gv + igv + otv + kdv

    # Alternatif: ÖTV ithalatta alınsaydı (kullanmak üzere ithal gibi)
    otv_alt = (gk + gv + igv) * 0.15    # 9.000 TL
    kdv_alt = (gk + gv + igv + otv_alt) * 0.20  # 13.800 TL
    toplam_otvli = gv + igv + otv_alt + kdv_alt

    return {
        "ana": toplam,
        "ara": {"GV": gv, "İGV": igv, "ÖTV (ithalatta)": otv, "KDV matrahı": kdv_matrahi, "KDV": kdv},
        "alternatifler": {
            "ithalatta %15 ÖTV de hesaplansaydı": toplam_otvli,
            "İGV hariç tutulup yalnız GV+KDV hesaplansaydı": gv + (gk + gv) * 0.20,
        },
    }


@soru("GM-2023-079", konu="Yazılı finansman faizi ve geçmiş yıl özel indiriminin gümrük kıymetine etkisi", resmi="C",
      siklar={"A": 90_000, "B": 91_500, "C": 100_000, "D": 101_500, "E": 110_000},
      birim="USD", kalip=["KIYMET_UNSUR", "FAIZ"])
def gm_2023_079():
    """100.000 USD eşya, yazılı finansman anlaşmasıyla 3 ay %6 cari faiz (1.500 USD) faturada ayrı gösterilmiş; önceki yıl satışları için 10.000 USD özel indirim verilmiştir."""
    satis_bedeli = 100_000
    faiz = satis_bedeli * 0.06 * (3 / 12)  # 1.500 USD - GK 28/1-c (yazılı anlaşma, cari faiz, ayrı gösterim -> HARİÇ)
    gecmis_yil_indirimi = 10_000           # Kıymeti belirlenecek eşyaya ait olmayan geçmiş dönem alacak mahsubu -> DÜŞÜLEMEZ

    gk = satis_bedeli
    return {
        "ana": gk,
        "ara": {"Satış bedeli": satis_bedeli, "Finansman faizi (hariç)": faiz, "Geçmiş yıl indirimi (düşülmez)": gecmis_yil_indirimi},
        "alternatifler": {
            "geçmiş yıl indirimi düşülseydi": satis_bedeli - gecmis_yil_indirimi,
            "faiz kıymete eklenseydi": satis_bedeli + faiz,
            "indirim düşülüp faiz eklenseydi": satis_bedeli - gecmis_yil_indirimi + faiz,
        },
    }


@soru("GM-2023-080", konu="Yeniden satıştan elde edilen net kârın satıcıya aktarılan payı (GK 27/1-d)", resmi="C",
      siklar={"A": 10_700, "B": 11_000, "C": 11_700, "D": 12_900, "E": 15_250},
      birim="TL", kalip=["KIYMET_UNSUR"])
def gm_2023_080():
    """FOB 10.000 USD + navlun/sigorta 1.000 USD; tekrar satış 15.000 TL; yurt içi giderler 200+500+500 TL; net kârın %25'i satıcıya ödenecektir (1 USD = 1 TL)."""
    fob = 10_000
    navlun_sigorta = 1_000
    cif = fob + navlun_sigorta        # 11.000 TL
    yurt_ici_tasima = 200
    ellecleme = 500
    ambalajlama = 500
    tekrar_satis = 15_000

    tum_giderler = cif + yurt_ici_tasima + ellecleme + ambalajlama  # 12.200 TL
    net_kar = tekrar_satis - tum_giderler                           # 2.800 TL
    saticiya_hasila = net_kar * 0.25                                # 700 TL (GK 27/1-d -> kıymete DAHİL)
    nihai_gk = cif + saticiya_hasila

    return {
        "ana": nihai_gk,
        "ara": {"CIF": cif, "Tüm giderler": tum_giderler, "Net kâr": net_kar, "Satıcıya hasıla (%25)": saticiya_hasila},
        "alternatifler": {
            "hasıla eklenmeseydi (yalnız CIF)": cif,
            "navlun/sigorta hariç FOB + hasıla alınsaydı": fob + saticiya_hasila,
        },
    }


@soru("GM-2023-081", konu="EXW spor kıyafeti ithalatında ihracat kotası, ambalaj ve lisans (gümrük kıymeti)", resmi="C",
      siklar={"A": 580_500, "B": 605_500, "C": 630_500, "D": 631_000, "E": 631_500},
      birim="TL", kalip=["KIYMET_UNSUR"])
def gm_2023_081():
    """50.000 adet x 10 USD EXW + fabrika-liman 500 + navlun/sigorta 5.000 + ihracat kotası 50.000 + özel ambalaj 50.000 + lisans 25.000; 1 USD = 1 TL."""
    adet = 50_000
    exw = adet * 10                  # 500.000
    fabrika_liman = 500              # GK 27/1-e -> DAHİL
    navlun_sigorta = 5_000           # GK 27/1-e -> DAHİL
    yurt_ici_nakliye = 2_500         # GK 28/1-a -> HARİÇ
    hindistan_kontrol = 1_000        # Alıcı adına bağımsız sevkiyat öncesi analiz/kontrol -> HARİÇ
    ihracat_kotasi = adet * 1        # 50.000 - satış sözleşmesi gereği ithalatçı ödemiş -> DAHİL
    ozel_ambalaj = adet * 1          # 50.000 - GK 27/1-a-3 (ayrıca fatura edilse de ambalaj bedeli) -> DAHİL
    lisans = adet * 0.50             # 25.000 - GK 27/1-c (satış koşulu marka lisansı) -> DAHİL
    tahlil = 2_000                   # GY Ek-24 gümrük laboratuvar tahlili -> HARİÇ
    tahliye = 1_000                  # Giriş limanı tahliye -> HARİÇ
    memur_yollugu = 3_000            # Türkiye içi gümrük işlemi -> HARİÇ

    gk = exw + fabrika_liman + navlun_sigorta + ihracat_kotasi + ozel_ambalaj + lisans
    return {
        "ana": gk,
        "ara": {
            "EXW": exw,
            "Yurt dışı taşıma + navlun/sigorta": fabrika_liman + navlun_sigorta,
            "İhracat kotası": ihracat_kotasi,
            "Özel ambalaj": ozel_ambalaj,
            "Marka lisansı": lisans,
        },
        "alternatifler": {
            "Hindistan kontrol ücreti (1.000) eklenseydi": gk + hindistan_kontrol,
            "lisans (25.000) hariç tutulsaydı": gk - lisans,
            "kota (50.000) hariç tutulsaydı": gk - ihracat_kotasi,
        },
    }


@soru("GM-2023-082", konu="S81 devamı ithalatta KDV matrahı (Hindistan kontrol ücreti tartışmalı)", resmi="D",
      siklar={"A": 584_500, "B": 610_500, "C": 631_500, "D": 634_500, "E": 636_500},
      birim="TL", kalip=["KDV_MATRAH", "KIYMET_UNSUR"])
def gm_2023_082():
    """S81 verilerine göre (diğer vergiler ihmal) ithalatta KDV matrahı."""
    gk = 630_500
    tahliye_tescil_oncesi = 1_000   # KDVK 21/c (tescil öncesi vergilendirilmeyen gider) -> DAHİL
    yolluk_tescil_oncesi = 3_000    # KDVK 21/c (tescil öncesi vergilendirilmeyen gider) -> DAHİL
    tahlil_ek24 = 2_000             # Gümrük laboratuvarı tahlili (tescil sonrası muayene aşaması) -> HARİÇ
    hindistan_kontrol = 1_000       # Yurt dışında bağımsız kontrol hizmeti (2 No.lu KDV'ye tabi / ithalat gideri dışı) -> HARİÇ

    kdv_matrahi = gk + tahliye_tescil_oncesi + yolluk_tescil_oncesi
    return {
        "ana": kdv_matrahi,
        "ara": {
            "Gümrük kıymeti": gk,
            "Tescil öncesi tahliye": tahliye_tescil_oncesi,
            "Tescil öncesi memur yolluğu": yolluk_tescil_oncesi,
        },
        "alternatifler": {
            "Hindistan kontrol ücreti (1.000) de eklenseydi (S73'e paralel / Hesaplamaçıkmış)": kdv_matrahi + hindistan_kontrol,
            "GY Ek-24 tahlil ücreti (2.000) de eklenseydi": kdv_matrahi + tahlil_ek24,
            "yalnız tahliye (1.000) eklenseydi": gk + tahliye_tescil_oncesi,
        },
    }


@soru("GM-2023-083", konu="Aynı eşya yönteminde miktar düzeltmesiyle gümrük kıymeti", resmi="C",
      siklar={"A": 13_000, "B": 15_000, "C": 19_500, "D": 21_000, "E": 24_000},
      birim="USD", kalip=["KIYMET_YONTEM"])
def gm_2023_083():
    """300 adet mutfak cihazında satış bedeli reddedilmiş; 200 adet emsal 70 USD, satıcı fiyat listesi 201+ adet 65 USD."""
    adet = 300
    fiyat_201_ustu = 65  # GK 25/2-a, GY 45: miktar farkı geçerli fiyat listesiyle düzeltilir
    toplam = adet * fiyat_201_ustu
    return {
        "ana": toplam,
        "ara": {"İthal adedi": adet, "201+ adet liste birim fiyatı": fiyat_201_ustu},
        "alternatifler": {
            "miktar düzeltmesi yapılmadan 70 USD kullanılsaydı": adet * 70,
            "beyan edilen 50 USD kullanılsaydı": adet * 50,
            "1-100 adet fiyatı (80 USD) kullanılsaydı": adet * 80,
        },
    }


@soru("GM-2023-084", konu="GK 167 kesin dönüşte kullanılmış alınan araçta amortisman", resmi="D",
      siklar={"A": 4_000, "B": 5_000, "C": 6_000, "D": 7_000, "E": 8_000},
      birim="USD", kalip=["KULLANILMIS_TASIT"])
def gm_2023_084():
    """2018 model araç 2020'de kullanılmış olarak 10.000 USD'ye satın alınmış, 2023'te GK 167 kapsamında ithal edilmektedir."""
    fatura_kiymeti = 10_000
    fatura_yili = 2020
    ithal_yili = 2023
    # 15.02.2013/03051 sayılı Tasarruflu Yazı: Fatura yılı model yılından 1 yıldan fazla sonraysa
    # (kullanılmış alım), fatura yılı (2020) için amortisman uygulanmaz; sonraki her yıl için %10 düşülür.
    amortisman_yillari = ithal_yili - fatura_yili  # 2021, 2022, 2023 -> 3 yıl
    amortisman_orani = amortisman_yillari * 0.10   # %30
    gk = fatura_kiymeti * (1 - amortisman_orani)
    return {
        "ana": gk,
        "ara": {"Fatura kıymeti (2020)": fatura_kiymeti, "Amortisman yılı sayısı": amortisman_yillari, "Toplam amortisman oranı": amortisman_orani},
        "alternatifler": {
            "ilk yıl %20 + 2 yıl %10 (%40 amortisman) düşülseydi": fatura_kiymeti * 0.60,
            "model yılı 2018'den itibaren 5 yıl (%20+4x%10=%60) düşülseydi": fatura_kiymeti * 0.40,
        },
    }


@soru("GM-2023-099", konu="Tanklı antrepoda götürü teminat tutarı (GY 527/2 — 2023 tutarları)", resmi="A",
      siklar={"A": 4_000_000, "B": 5_500_000, "C": 6_500_000, "D": 7_500_000, "E": 9_500_000},
      birim="TL", kalip=["TEMINAT"])
def gm_2023_099():
    """3 tanklı kimyevi sıvı gübre antreposu (saha 10.000 m2; tank hacimleri 1.700, 4.800, 6.500 m3) götürü teminatı."""
    # Akaryakıt veya ÖTV (I) kapsamı olmayan sıvı kimyevi gübre tank antreposunda hacim (m3) esas alınır.
    toplam_hacim = 1_700 + 4_800 + 6_500          # 13.000 m3
    ek_hacim = max(0, toplam_hacim - 2_000)       # 11.000 m3
    ek_dilim_hacim = math.ceil(ek_hacim / 2_000)  # 6 dilim (2.000 m3 altındaki artışlar 2.000 m3'e tamamlanır)

    # Sınav tarihindeki (5 Kasım 2023) GY md. 527/2 tutarları: ilk 2.000 m3 = 1.000.000 TL; her ek 2.000 m3 = 500.000 TL.
    teminat_2023 = 1_000_000 + ek_dilim_hacim * 500_000

    # Güncel (2024 değişikliği sonrası) GY md. 527/2 tutarları: ilk 2.000 m3 = 3.000.000 TL; her ek 2.000 m3 = 1.000.000 TL.
    teminat_guncel = 3_000_000 + ek_dilim_hacim * 1_000_000

    # Saha alanı (10.000 m2) yanlışlıkla esas alınsaydı: ilk 1.000 m2 + 9 ek dilim
    ek_dilim_alan = math.ceil((10_000 - 1_000) / 1_000)  # 9 dilim
    alan_2023 = 1_000_000 + ek_dilim_alan * 500_000
    alan_guncel = 3_000_000 + ek_dilim_alan * 1_000_000

    return {
        "ana": teminat_2023,
        "ara": {
            "Toplam tank hacmi (m3)": toplam_hacim,
            "İlk 2.000 m3 sonrası ek dilim": ek_dilim_hacim,
            "2023 GY 527/2 tutarı": teminat_2023,
            "Güncel (2024+) GY 527/2 tutarı": teminat_guncel,
        },
        "alternatifler": {
            "güncel GY 527/2 tutarlarıyla (3M + 6x1M, 2024 sonrası)": teminat_guncel,
            "alan (10.000 m2) esas alınsaydı (2023 tutarlarıyla)": alan_2023,
            "alan (10.000 m2) esas alınsaydı (güncel tutarlarla)": alan_guncel,
        },
    }


# =============================================================================
# GM 2024 (24 Kasım 2024)
# =============================================================================

@soru("GM-2024-009", konu="EXW el çantası ithalatında gümrük kıymeti", resmi="D",
      siklar={"A": 51_000, "B": 52_750, "C": 54_000, "D": 54_750, "E": 55_000},
      birim="TL", kalip=["KIYMET_UNSUR"])
def gm_2024_009():
    """1.000 adet x 50 USD EXW el çantası + yurt dışı nakliye, navlun, ihraç/varış demuraj, satış komisyonu, bedelsiz kılıf, lisans; 1 USD = 1 TL."""
    adet = 1_000
    exw = adet * 50                # 50.000
    fabrika_liman = 250            # GK 27/1-e -> DAHİL
    navlun_sigorta = 500           # GK 27/1-e -> DAHİL
    mersin_ankara = 250            # GK 28/1-a -> HARİÇ
    ihrac_demuraj = 500            # İhraç limanında yükleme/taşıma gecikmesi (GK 27/1-e) -> DAHİL
    varis_demuraj = 600            # Türkiye giriş limanı sonrası -> kıymete HARİÇ
    satis_komisyonu = 500          # GK 27/1-a-1 -> DAHİL
    ozel_kilif = adet * 2          # 2.000 - GK 27/1-a-3 / 27/1-b-i (bedelsiz sağlanan kılıf) -> DAHİL
    lisans = adet * 1              # 1.000 - GK 27/1-c (satış koşulu marka lisansı) -> DAHİL

    gk = exw + fabrika_liman + navlun_sigorta + ihrac_demuraj + satis_komisyonu + ozel_kilif + lisans
    return {
        "ana": gk,
        "ara": {
            "EXW": exw,
            "Yurt dışı nakliye + navlun/sigorta + ihraç demurajı": fabrika_liman + navlun_sigorta + ihrac_demuraj,
            "Satış komisyonu + bedelsiz kılıf + lisans": satis_komisyonu + ozel_kilif + lisans,
        },
        "alternatifler": {
            "Mersin-Ankara nakliye (250) eklenseydi": gk + mersin_ankara,
            "bedelsiz kılıf (2.000) hariç tutulsaydı": gk - ozel_kilif,
            "varış demurajı (600) eklenseydi": gk + varis_demuraj,
        },
    }


@soru("GM-2024-010", konu="S9 devamı ithalatta KDV matrahı", resmi="A",
      siklar={"A": 57_350, "B": 58_250, "C": 59_100, "D": 61_000, "E": 61_850},
      birim="TL", kalip=["KDV_MATRAH", "KIYMET_UNSUR"])
def gm_2024_010():
    """S9 verilerine göre (diğer vergiler ihmal) ithalatta KDV matrahı."""
    gk = 54_750
    varis_demuraj = 600            # KDVK 21/c (tescil öncesi vergilendirilmeyen giriş limanı demurajı) -> DAHİL
    tahliye_tescil_oncesi = 1_000  # KDVK 21/c -> DAHİL
    ardiye_tescil_oncesi = 1_000   # KDVK 21/c -> DAHİL
    ardiye_tescil_sonrasi = 2_000  # Tescil sonrası -> HARİÇ
    tahlil_ek24 = 3_000            # GY Ek-24 gümrük laboratuvarı tahlili (tescil sonrası) -> HARİÇ
    mersin_ankara = 250            # Tescil sonrası yurt içi nakliye -> HARİÇ

    kdv_matrahi = gk + varis_demuraj + tahliye_tescil_oncesi + ardiye_tescil_oncesi
    return {
        "ana": kdv_matrahi,
        "ara": {
            "Gümrük kıymeti": gk,
            "Giriş limanı demurajı": varis_demuraj,
            "Tescil öncesi tahliye": tahliye_tescil_oncesi,
            "Tescil öncesi ardiye": ardiye_tescil_oncesi,
        },
        "alternatifler": {
            "GY Ek-24 tahlil ücreti (3.000) eklenseydi": kdv_matrahi + tahlil_ek24,
            "tescil sonrası ardiye (2.000) eklenseydi": kdv_matrahi + ardiye_tescil_sonrasi,
            "tahlil + tescil sonrası ardiye + yurt içi nakliye eklenseydi": kdv_matrahi + tahlil_ek24 + ardiye_tescil_sonrasi + mersin_ankara,
        },
    }


@soru("GM-2024-018", konu="İlişkili firma transferlerinde dolaylı ödeme ve temettü (gümrük kıymeti)", resmi="B",
      siklar={"A": 1_000, "B": 1_500, "C": 2_500, "D": 3_500, "E": 4_500},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2024_018():
    """CIF fatura transferi 1.000 USD + satıcının 3. kişiye borcu 500 USD + diğer ithalatlar 2.000 USD + temettü 1.000 USD."""
    fatura_cif = 1_000
    satici_borcu_transfer = 500    # GK 24/3-a: satıcı yararına üçüncü kişiye yapılan ödeme -> DAHİL
    diger_ithalatlar = 2_000       # Başka eşyaya ilişkin -> HARİÇ
    temettu = 1_000                # GK 24/3-a, GY 44/2: kâr payı/temettü eşya ile ilgisiz -> HARİÇ

    gk = fatura_cif + satici_borcu_transfer
    return {
        "ana": gk,
        "ara": {"CIF fatura": fatura_cif, "Satıcı borcu için 3. kişiye ödeme": satici_borcu_transfer},
        "alternatifler": {
            "temettü (1.000 USD) de eklenseydi": gk + temettu,
            "diğer ithalatlar (2.000 USD) de eklenseydi": gk + diger_ithalatlar,
            "tüm transferler toplansaydı": fatura_cif + satici_borcu_transfer + diger_ithalatlar + temettu,
        },
    }


@soru("GM-2024-019", konu="CFR spor ayakkabı ithalatında sigorta, satın alma komisyonu ve pazarlama", resmi="B",
      siklar={"A": 50_000, "B": 50_100, "C": 50_500, "D": 50_600, "E": 51_600},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2024_019():
    """5.000 çift x 10 USD CFR + 500 USD satın alma komisyonu + 100 USD nakliye sigortası + 1.000 USD kendi hesabına pazarlama."""
    cfr = 5_000 * 10              # 50.000 USD (navlun dahil, sigorta hariç)
    sigorta = 100                 # GK 27/1-e -> DAHİL
    satin_alma_komisyonu = 500    # GK 27/1-a-1 & 28/1-e -> HARİÇ
    pazarlama_reklam = 1_000      # GY 44/2 -> HARİÇ

    gk = cfr + sigorta
    return {
        "ana": gk,
        "ara": {"CFR bedel": cfr, "Nakliye sigortası": sigorta},
        "alternatifler": {
            "satın alma komisyonu (500 USD) eklenseydi": gk + satin_alma_komisyonu,
            "satın alma komisyonu + pazarlama (1.500 USD) eklenseydi": gk + satin_alma_komisyonu + pazarlama_reklam,
        },
    }


@soru("GM-2024-022", konu="6 yaşından eski kullanılmış otomobilin bedelsiz ithalatta gümrük kıymeti", resmi="B",
      siklar={"A": 3_000, "B": 6_000, "C": 9_000, "D": 20_000, "E": 30_000},
      birim="EUR", kalip=["KULLANILMIS_TASIT"])
def gm_2024_022():
    """2015 yılında sıfır olarak 30.000 Avro'ya alınan otomobilin 2024 yılında bedelsiz ithalatında gümrük kıymeti."""
    model_yili = 2015
    ithal_yili = 2024
    fatura_bedeli = 30_000
    yas = ithal_yili - model_yili  # 9 yaş (> 6 yaş)
    # 2011/39 (güncel 2025/06) Genelge: 6 yaşından daha eski modellerde model yılı kıymetinin %20'si esas alınır.
    kalan_oran = 0.20 if yas > 6 else max(0.30, 1.0 - (0.20 + max(0, yas - 1) * 0.10))
    gk = fatura_bedeli * kalan_oran
    return {
        "ana": gk,
        "ara": {"Araç yaşı": yas, "Esas alınan kıymet oranı": kalan_oran},
        "alternatifler": {
            "6 yaş sınırı (%30 kalan kıymet) uygulansaydı": fatura_bedeli * 0.30,
            "%10 kalan kıymet alınsaydı": fatura_bedeli * 0.10,
        },
    }


@soru("GM-2024-023", konu="Royalti, çoğaltma hakkı ve 3 yıllık tahakkuk zamanaşımı (kıymet noksanlığı)", resmi="A",
      siklar={"A": 10_000, "B": 17_000, "C": 18_000, "D": 23_000, "E": 25_000},
      birim="USD", kalip=["KIYMET_UNSUR", "ZAMANASIMI"])
def gm_2024_023():
    """2024 incelemesinde 2024 marka royaltisi (10.000), 2022 çoğaltma hakkı (8.000), 2020 telif (5.000) ve 2018 patent (2.000) ödemeleri tespit edilmiştir."""
    # GK md. 197/2: Gümrük vergileri yükümlülüğün doğduğu tarihten itibaren 3 yıl içinde tebliğ edilmezse zamanaşımına uğrar.
    # 2024 yılı incelemesinde 31/1/2020 ve 31/1/2018 beyannameleri 3 yıllık zamanaşımına uğramıştır.
    # 31/1/2022 çoğaltma hakkı zamanaşımı içinde olmakla birlikte GK md. 28/1-d gereği kıymete dahil edilmez.
    marka_2024 = 10_000    # Zamanaşımı içinde + GK 27/1-c -> DAHİL
    cogaltma_2022 = 8_000  # Zamanaşımı içinde ancak GK 28/1-d (Türkiye'de çoğaltma hakkı) -> HARİÇ
    telif_2020 = 5_000     # 3 yıllık zamanaşımı dolmuş -> HARİÇ
    patent_2018 = 2_000    # 3 yıllık zamanaşımı dolmuş -> HARİÇ

    noksan_kiymet = marka_2024
    return {
        "ana": noksan_kiymet,
        "ara": {"Zamanaşımı içinde kıymete dahil tutar": marka_2024},
        "alternatifler": {
            "çoğaltma hakkı (2022) dahil edilseydi": marka_2024 + cogaltma_2022,
            "zamanaşımı dikkate alınmasaydı (çoğaltma hariç)": marka_2024 + telif_2020 + patent_2018,
            "tümü toplansaydı": marka_2024 + cogaltma_2022 + telif_2020 + patent_2018,
        },
    }


@soru("GM-2024-024", konu="91.02 kol saatlerinde iki kalemli MIN/MAX gümrük vergisi hesabı", resmi="B",
      siklar={"A": 60, "B": 110, "C": 160, "D": 450, "E": 472.5},
      birim="EUR", tol=0.01, kalip=["MIN_MAX"])
def gm_2024_024():
    """1. kalem 100 adet x 100 EUR, 2. kalem 100 adet x 5 EUR kol saatleri; GV: %4,5 MIN 0,3 EUR/Adet MAX 0,8 EUR/Adet."""
    oran = 0.045
    min_birim = 0.3
    max_birim = 0.8

    def kalem_gv(adet, birim_fiyat):
        nispi = adet * birim_fiyat * oran
        alt = adet * min_birim
        ust = adet * max_birim
        return max(alt, min(ust, nispi)), nispi, alt, ust

    gv1, nispi1, min1, max1 = kalem_gv(100, 100)  # nispi=450 > max=80 -> 80 EUR
    gv2, nispi2, min2, max2 = kalem_gv(100, 5)    # nispi=22,5 < min=30 -> 30 EUR
    toplam_gv = gv1 + gv2

    # Alternatif: iki kalem tek kalem gibi birleştirilseydi (200 adet, 10.500 EUR)
    birlesik_nispi = (100 * 100 + 100 * 5) * oran  # 472,5 EUR
    birlesik_max = 200 * max_birim                 # 160 EUR

    return {
        "ana": toplam_gv,
        "ara": {
            "1. kalem nispi / uygulanan (MAX)": (nispi1, gv1),
            "2. kalem nispi / uygulanan (MIN)": (nispi2, gv2),
        },
        "alternatifler": {
            "iki kalem birleştirilip MAX (200 x 0,8) uygulansaydı": birlesik_max,
            "MIN/MAX sınırları dikkate alınmadan nispi toplansaydı": birlesik_nispi,
            "her iki kalemde MIN (200 x 0,3) uygulansaydı": 200 * min_birim,
        },
    }


@soru("GM-2024-025", konu="33.07 tıraş köpüğü ithalatında GV, İGV, ÖTV ve KDV hesabı", resmi="C",
      siklar={"A": 2_000, "B": 2_700, "C": 2_835, "D": 2_970, "E": 3_070},
      birim="USD", kalip=["KIYMET_UNSUR", "IGV", "OTV_NISPI", "KDV_MATRAH"])
def gm_2024_025():
    """CIF 8.500 USD + 1.000 royalti + 500 koruyucu ambalaj (reklam 1.000 ve müşavir 500 hariç); GV %10, İGV %25, ÖTV %5, KDV %20."""
    cif = 8_500
    royalti = 1_000            # GK 27/1-c -> DAHİL
    koruyucu_ambalaj = 500     # GK 27/1-a-3 (eşya ile birlikte işlem gören ambalaj) -> DAHİL
    reklam = 1_000             # GY 44/2 -> HARİÇ
    musavir_ucreti = 500       # Yurt içi KDV'li hizmet -> kıymete ve KDV matrahına HARİÇ

    gk = cif + royalti + koruyucu_ambalaj     # 10.000 USD
    gv = gk * 0.10                            # 1.000 USD
    igv = gk * 0.25                           # 2.500 USD
    otv_matrahi = gk + gv + igv               # 13.500 USD
    otv = otv_matrahi * 0.05                  # 675 USD
    kdv_matrahi = otv_matrahi + otv           # 14.175 USD
    kdv = kdv_matrahi * 0.20                  # 2.835 USD

    return {
        "ana": kdv,
        "ara": {"Gümrük kıymeti": gk, "GV": gv, "İGV": igv, "ÖTV": otv, "KDV matrahı": kdv_matrahi},
        "alternatifler": {
            "ÖTV ihmal edilseydi": (gk + gv + igv) * 0.20,
            "müşavirlik ücreti (500) KDV matrahına eklenseydi": (kdv_matrahi + musavir_ucreti) * 0.20,
            "yalnız GK üzerinden %20 KDV hesaplansaydı": gk * 0.20,
        },
    }


@soru("GM-2024-026", konu="Bedelsiz kamyon ve donanım katkısıyla kar küreme aracı gümrük kıymeti", resmi="D",
      siklar={"A": 113_500, "B": 118_500, "C": 119_000, "D": 119_500, "E": 120_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2024_026():
    """10 kamyon x 10.000 USD (bedelsiz gönderilen) + 10 x 1.000 ekipman/montaj + 6.000 Kanada donanım/yazılım + 1.000 satış komisyonu + 2.500 navlun/sigorta (500 TR geç tahliye hariç)."""
    kamyonlar = 10 * 10_000        # 100.000 - GK 27/1-b-i (bedelsiz sağlanan eşya) -> DAHİL
    ekipman_montaj = 10 * 1_000    # 10.000 - fiilen ödenen fiyat (GK 24) -> DAHİL
    elektronik_yazilim = 6_000     # GK 27/1-b-i / iv (yurt dışı bedelsiz girdi/yazılım) -> DAHİL
    satis_komisyonu = 1_000        # GK 27/1-a-1 (satıcının komisyoncusu) -> DAHİL
    navlun_sigorta = 2_500         # GK 27/1-e -> DAHİL
    tr_gec_tahliye = 500           # Türkiye ithalat limanı gecikme/demuraj (GK 28) -> HARİÇ

    gk = kamyonlar + ekipman_montaj + elektronik_yazilim + satis_komisyonu + navlun_sigorta
    return {
        "ana": gk,
        "ara": {
            "Bedelsiz kamyonlar": kamyonlar,
            "Ekipman/donanım işçiliği": ekipman_montaj,
            "Bedelsiz elektronik/yazılım": elektronik_yazilim,
            "Satış komisyonu + navlun/sigorta": satis_komisyonu + navlun_sigorta,
        },
        "alternatifler": {
            "Türkiye limanı geç tahliye (500 USD) eklenseydi": gk + tr_gec_tahliye,
            "satış komisyonu (1.000 USD) hariç tutulsaydı": gk - satis_komisyonu,
            "elektronik/yazılım (6.000 USD) hariç tutulsaydı": gk - elektronik_yazilim,
        },
    }


@soru("GM-2024-027", konu="Sınai makine ithalatında patent bedeli, ithalat sonrası kurulum ve bağımsız proses anlaşması", resmi="C",
      siklar={"A": 75_000, "B": 76_000, "C": 77_000, "D": 78_000, "E": 79_000},
      birim="USD", kalip=["KIYMET_UNSUR"])
def gm_2024_027():
    """5 adet x 15.000 USD CIF + 5 x 200 ithalat sonrası kurulum + 2.000 patent kullanım bedeli + bağımsız anlaşmayla 1.000 tescilli üretim süreci payı."""
    cif = 5 * 15_000           # 75.000 USD
    kurulum = 5 * 200          # 1.000 USD - GK 28/1-b (ithalattan sonra kurulum) -> HARİÇ
    patent = 2_000             # GK 27/1-c (ithal eşyası makinenin patent hakkı) -> DAHİL
    bagimsiz_proses = 1_000    # Bağımsız ayrı anlaşma, satış koşulu değil (GY 56) -> HARİÇ

    gk = cif + patent
    return {
        "ana": gk,
        "ara": {"CIF bedel": cif, "Patent kullanım bedeli": patent},
        "alternatifler": {
            "bağımsız proses anlaşması (1.000) eklenseydi": gk + bagimsiz_proses,
            "kurulum + bağımsız proses (2.000) eklenseydi": gk + kurulum + bagimsiz_proses,
            "patent hariç tutulup yalnız CIF alınsaydı": cif,
        },
    }


@soru("GM-2024-029", konu="Kıymet kriterli gözetimde indirime konu edilebilecek KDV tutarı (7846 s. CK)", resmi="B",
      siklar={"A": 18_000, "B": 19_800, "C": 20_000, "D": 22_000, "E": 28_800},
      birim="TL", kalip=["KDV_MATRAH"])
def gm_2024_029():
    """CIF 90.000 TL faturaya 10.000 TL gözetim ilavesiyle 100.000 TL beyan edilmiş (%10 GV, %20 KDV); indirilebilecek KDV tutarı."""
    gercek_cif = 90_000
    gozetim_farki = 10_000
    beyan_gk = gercek_cif + gozetim_farki  # 100.000 TL
    gv_orani = 0.10
    kdv_orani = 0.20

    # 23.11.2023 tarihli ve 7846 sayılı CK md. 1/1: Gözetim uygulamasına tabi mallarda beyan olunan ve
    # tevsik edilemeyen tutarlar ile bunlara isabet eden vergiler dolayısıyla ödenen KDV indirilemez.
    toplam_gv = beyan_gk * gv_orani                 # 10.000 TL
    toplam_kdv = (beyan_gk + toplam_gv) * kdv_orani # 22.000 TL

    gozetim_gv = gozetim_farki * gv_orani                         # 1.000 TL
    indirilemez_kdv = (gozetim_farki + gozetim_gv) * kdv_orani    # 2.200 TL
    indirilebilir_kdv = toplam_kdv - indirilemez_kdv              # 19.800 TL

    return {
        "ana": indirilebilir_kdv,
        "ara": {
            "Ödenen toplam KDV": toplam_kdv,
            "İndirilemeyen gözetim KDV'si": indirilemez_kdv,
            "Ters kontrol ((90.000+9.000)x%20)": (gercek_cif * (1 + gv_orani)) * kdv_orani,
        },
        "alternatifler": {
            "ödenen toplam KDV'nin tamamı indirilseydi (7846 CK öncesi)": toplam_kdv,
            "yalnız 10.000 TL'nin KDV'si (2.000 TL) düşülüp GV payı (200 TL) unutulsaydı": toplam_kdv - (gozetim_farki * kdv_orani),
            "GV dikkate alınmadan 90.000 x %20 hesaplansaydı": gercek_cif * kdv_orani,
        },
    }


# =============================================================================
# HESAP_DEGIL (Salt mevzuat bilgisi / metinsel önerme soruları)
# =============================================================================

hesap_degil(
    "GM-2023-035",
    "2009/15481 Karar üzerine metinsel 'hangisi yanlıştır' sorusu (şıklar önerme cümlesi). "
    "D şıkkında 430 Avro yolcu muafiyeti düşülmeden 630 Avro'nun tamamına %30 (189 Avro) uygulanması "
    "kural hatasını (Karar md. 63/1; doğrusu (630-430)x%30=60 Avro) ölçer; not: 07.01.2026 CK değişikliğiyle "
    "AB dışı oran %60 olduğundan güncel mevzuatta E şıkkı (%30+%20) da çelişkilidir."
)
hesap_degil(
    "GM-2023-052",
    "2004/7668 sayılı Karar'a göre Borsa İstanbul'da işlem görecek standart işlenmemiş kıymetli maden ithalinde "
    "KKDF oranı (kesinti yapılmaz) salt oran bilgisi sorusudur; aritmetik hesap gerektirmez."
)
hesap_degil(
    "GM-2024-093",
    "Serbest bölgeye HİR kapsamında gönderilip üçüncü ülke girdisi olmadan yalnızca işçilik gören eşyada "
    "vergilendirme kuralını (30 USD işçilik bedeli üzerinden sadece KDV) ölçen metinsel bilgi sorusu; "
    "aritmetik hesap gerektirmez."
)
hesap_degil(
    "GM-2024-099",
    "6183 sayılı Kanun ve Tahsilat İşlemleri Tebliği (Seri No:2) kapsamında 5 öncüllü önerme sorusu "
    "(I: süre 36 ay, II: yazılı talep, III: YGM raporu, V: re'sen tecil yok). Yalnız IV. öncülde 2024 tarihli "
    "6183 md. 48/2 hükmüyle (130.000 - 50.000) / 2 = 40.000 TL teminat kontrolü yer alır (not: teminatsız tecil "
    "eşiğine ilişkin tutar 09.07.2025 sonrası güncellenmiştir)."
)
hesap_degil(
    "GM-2024-100",
    "2024 Asgari Ücret Tarifesi İTH-13 hizmet kodu tavan tutarı (44.085 TL) salt ezber tutar bilgisidir; "
    "aritmetik hesap gerektirmez."
)


# =============================================================================
# GM 2025–2026
# =============================================================================
# =============================================================================
# GM 2025 (30 Kasım 2025 — A Kitapçığı)
# =============================================================================

@soru("GM-2025-012",
      konu="KDV'si ödenmiş tescil öncesi ardiyede ÖTV ve KDV toplamı",
      resmi="D",
      siklar={"A": 400, "B": 440, "C": 448, "D": 464, "E": 484},
      birim="TL",
      kalip=["OTV_NISPI", "KDV_MATRAH"])
def gm_2025_012():
    """CIF 1.000 TL eşya; tescil öncesi 100 TL ardiye + 20 TL KDV (istisnadan vazgeçilmiş); GV %0, ÖTV %20, KDV %20; toplam vergi?"""
    cif = 1_000
    ardiye_net = 100          # KDV istisnasından vazgeçilerek %20 KDV (20 TL) faturalanmış
    ardiye_kdv = 20
    gv_oran = 0.00
    otv_oran = 0.20
    kdv_oran = 0.20

    gk = cif
    gv = gk * gv_oran
    # KDV'si fatura üzerinde ödenmiş tescil öncesi ardiye KDV açısından vergilendirilmiştir
    # (KDVK 21/c gereği KDV matrahına girmez), ancak ÖTV ile vergilendirilmediğinden ÖTV matrahına girer.
    otv_matrahi = gk + gv + ardiye_net
    otv = otv_matrahi * otv_oran
    kdv_matrahi = gk + gv + otv
    kdv = kdv_matrahi * kdv_oran
    toplam = gv + otv + kdv

    # Alternatifler
    otv_alt1 = (gk + gv) * otv_oran
    alt_ardiye_otvye_de_girmez = gv + otv_alt1 + (gk + gv + otv_alt1) * kdv_oran
    alt_ardiye_ikisine_de_girer = gv + otv + (gk + gv + ardiye_net + otv) * kdv_oran

    return {
        "ana": toplam,
        "ara": {
            "Gümrük kıymeti": gk,
            "GV": gv,
            "ÖTV matrahı (CIF + ardiye net)": otv_matrahi,
            "ÖTV (%20)": otv,
            "KDV matrahı (CIF + ÖTV; KDV'li ardiye hariç)": kdv_matrahi,
            "KDV (%20)": kdv,
        },
        "alternatifler": {
            "KDV'li ardiye ÖTV matrahına da girmez (dar ÖTVK 11/3 yorumu)": alt_ardiye_otvye_de_girmez,
            "KDV'li ardiye hem ÖTV hem KDV matrahına girer": alt_ardiye_ikisine_de_girer,
        },
    }


@soru("GM-2025-013",
      konu="Noksan kıymet beyanında GK 234/1-b para cezası (GV + EMY + KDV)",
      resmi="D",
      siklar={"A": 5250, "B": 6000, "C": 7750, "D": 9000, "E": 9900},
      birim="TL",
      kalip=["CEZA_234", "EKSIK_KIYMET_CEZA", "EMY"])
def gm_2025_013():
    """Serbest dolaşıma girişte idarece tespit edilen noksan kıymet beyanı: GV 1.250, EMY 1.250, KDV 500 TL; para cezası?"""
    gv_fark = 1_250
    emy_fark = 1_250
    kdv_fark = 500
    vergi_farki = gv_fark + emy_fark + kdv_fark
    ceza = vergi_farki * 3    # GK md. 234/1-b ve KDVK md. 51: vergi farkının 3 katı

    return {
        "ana": ceza,
        "ara": {
            "Toplam vergi farkı (GV + EMY + KDV)": vergi_farki,
            "GK 234/1-b ceza (3 kat)": ceza,
        },
        "alternatifler": {
            "EMY hariç (sadece GV + KDV) × 3": (gv_fark + kdv_fark) * 3,
            "Toplam vergi farkı × 2": vergi_farki * 2,
        },
    }


@soru("GM-2025-014",
      konu="Beyan edilmeyen royalti (2 no'lu KDV mahsubu + GK 234/1-b ek tahakkuk ve ceza)",
      resmi="A",
      siklar={"A": 4800, "B": 10800, "C": 12000, "D": 12800, "E": 18800},
      birim="TL",
      kalip=["KIYMET_UNSUR", "KDV_MATRAH", "CEZA_234", "EKSIK_KIYMET_CEZA"])
def gm_2025_014():
    """Beyan edilmeyen 10.000 TL royalti; 2.000 TL KDV'si 2 no'lu beyannameyle vergi dairesine ödenmiş; GV %10, KDV %20; ek tahakkuk + ceza?"""
    royalti = 10_000
    odenen_2nolu_kdv = 2_000
    gv_oran = 0.10
    kdv_oran = 0.20

    gv_fark = royalti * gv_oran
    toplam_kdv_gereken = (royalti + gv_fark) * kdv_oran
    kdv_fark = toplam_kdv_gereken - odenen_2nolu_kdv    # Yalnız 1.000 TL GV farkının %20 KDV'si = 200 TL
    ek_tahakkuk = gv_fark + kdv_fark
    ceza = ek_tahakkuk * 3                             # GK md. 234/1-b
    toplam = ek_tahakkuk + ceza

    # Alternatifler
    alt_ceza_mahsupsuz = ek_tahakkuk + (gv_fark + toplam_kdv_gereken) * 3
    alt_hic_mahsupsuz = (gv_fark + toplam_kdv_gereken) * 4

    return {
        "ana": toplam,
        "ara": {
            "Ek GV (%10)": gv_fark,
            "Toplam KDV (royalti + GV)": toplam_kdv_gereken,
            "2 no'lu KDV mahsubu sonrası KDV farkı": kdv_fark,
            "Ek tahakkuk toplamı": ek_tahakkuk,
            "GK 234/1-b para cezası (3 kat)": ceza,
        },
        "alternatifler": {
            "2 no'lu KDV ek tahakkuktan düşülüp ceza matrahından düşülmezse": alt_ceza_mahsupsuz,
            "2 no'lu KDV hiç mahsup edilmezse (ek tahakkuk + ceza)": alt_hic_mahsupsuz,
        },
    }


@soru("GM-2025-015",
      konu="ÖTV (I) sayılı liste ithalinde gümrükçe tahsil edilecek vergiler (KDVK 21/ç kontrolü)",
      resmi="B",
      siklar={"A": 3000, "B": 3200, "C": 4500, "D": 13200, "E": 21000},
      birim="TL",
      kalip=["OTV_MAKTU", "KDV_MATRAH", "TEMINAT"])
def gm_2025_015():
    """ÖTV (I)-(A) cetveli; CIF 10.000 TL, 1.000 litre, ÖTV 15 TL/L, GV %10, KDV %20; gümrükçe tahsil edilecek vergi? (Sınav: 30.11.2025, 7555 s.K. KDVK 21/ç 24.07.2025 yürürlükte!)"""
    cif = 10_000
    miktar_lt = 1_000
    otv_maktu = 15            # TL/litre (ÖTVK 16/4 uyarınca gümrükte teminata bağlanır, tahsil edilmez)
    gv_oran = 0.10
    kdv_oran = 0.20

    gv = cif * gv_oran
    teminat_otv = miktar_lt * otv_maktu

    # GÜNCEL VE SINAV TARİHİNDE (30.11.2025) YÜRÜRLÜKTE OLAN MEVZUAT — KDVK md. 21/ç (24.07.2025, 7555 s.K.):
    # Teminata bağlanan ÖTV (I) tutarı ithalatta KDV matrahına DAHİLDİR.
    kdv_matrahi_yeni = cif + gv + teminat_otv
    kdv_yeni = kdv_matrahi_yeni * kdv_oran
    tahsil_yeni = gv + kdv_yeni

    # ESKİ KURAL (24.07.2025 öncesi, KDVK 21/ç yokken — RESMÎ CEVABI VEREN HESAPLAMA):
    kdv_matrahi_eski = cif + gv
    kdv_eski = kdv_matrahi_eski * kdv_oran
    tahsil_eski = gv + kdv_eski

    # Diğer alternatif: ÖTV de gümrükte tahsil edilseydi (yeni KDV matrahı ile)
    tahsil_otv_dahil = gv + teminat_otv + kdv_yeni

    return {
        "ana": tahsil_yeni,
        "ara": {
            "GV (%10)": gv,
            "Teminata bağlanan ÖTV (I) (tahsil edilmez)": teminat_otv,
            "KDV matrahı (KDVK 21/ç — yeni kural)": kdv_matrahi_yeni,
            "KDV (%20 — yeni kural)": kdv_yeni,
            "Gümrükçe tahsil edilecek toplam (GV + KDV)": tahsil_yeni,
        },
        "alternatifler": {
            "Eski KDVK 21 (24.07.2025 öncesi — teminat ÖTV KDV matrahına girmez)": tahsil_eski,
            "ÖTV de gümrükte tahsil edilseydi (GV + ÖTV + yeni KDV)": tahsil_otv_dahil,
        },
    }


@soru("GM-2025-016",
      konu="Kesin dönüşte bedelsiz kullanılmış otomobil gümrük kıymeti (amortisman)",
      resmi="D",
      siklar={"A": 10000, "B": 8000, "C": 7000, "D": 6000, "E": 2000},
      birim="TL",
      kalip=["KULLANILMIS_TASIT"])
def gm_2025_016():
    """2025'te kesin dönüş; 2023'te kullanılmış alınan 2022 model otomobil, 2023 faturası 10.000 TL; gümrük kıymeti?"""
    fatura = 10_000
    model_yili = 2022
    fatura_yili = 2023
    ithal_yili = 2025

    # Model yılı ile fatura yılı farkı 1 yıl (1 yıldan fazla değil) olduğundan:
    # Fatura yılından itibaren (fatura yılı dahil) 1. yıl %20, sonraki her yıl %10 (6. yıl dahil) amortisman düşülür.
    # 2023: %20, 2024: %10, 2025: %10 -> toplam %40
    assert fatura_yili - model_yili == 1
    yil_sayisi = ithal_yili - fatura_yili + 1          # 2023, 2024, 2025 -> 3 yıl
    amortisman_orani = 0.20 + (yil_sayisi - 1) * 0.10  # 0.20 + 0.10 + 0.10 = 0.40
    amortisman = fatura * amortisman_orani
    gk = fatura - amortisman

    return {
        "ana": gk,
        "ara": {
            "Fatura kıymeti (2023)": fatura,
            "Amortisman yılları": yil_sayisi,
            "Toplam amortisman oranı (%)": amortisman_orani * 100,
            "Amortisman tutarı": amortisman,
            "Gümrük kıymeti": gk,
        },
        "alternatifler": {
            "Fatura yılı hariç, ilk yıl %20 + sonraki yıl %10 (%30)": fatura * (1 - 0.30),
            "Fark >1 yıl kuralı uygulanıp fatura yılı hariç her yıl %10 (%20)": fatura * (1 - 0.20),
        },
    }


@soru("GM-2025-017",
      konu="Gümrük kıymetine dahil edilecek royalti ve lisans ücretleri toplamı",
      resmi="C",
      siklar={"A": 15000, "B": 14000, "C": 12000, "D": 11000, "E": 10000},
      birim="TL",
      kalip=["KIYMET_UNSUR"])
def gm_2025_017():
    """Satış sözleşmesi koşulu gereği ödenen 5 kalem royalti/lisans (marka, patent, TR'de çoğaltma, know-how, dağıtım/tekrar satış); kıymete dahil toplam?"""
    ticari_marka = 5_000           # GK 27/1-c, GY 56/3: satış koşulu -> DAHİL
    patent_uretim = 4_000          # GK 27/1-c, GY 56/1: eşya ile ilgili ve satış koşulu -> DAHİL
    tr_cogaltma = 3_000            # GK 27/5-a, GK 28/d: TR'de çoğaltma hakkı -> HARİÇ
    know_how = 2_000               # GK 27/1-c, GY 56/1: eşyanın teknolojisi ve satış koşulu -> DAHİL
    dagitim_tekrar_satis = 1_000   # GK 27/5-b: satış sözleşmesi koşulu olduğu için -> DAHİL

    toplam = ticari_marka + patent_uretim + know_how + dagitim_tekrar_satis

    return {
        "ana": toplam,
        "ara": {
            "Ticari marka lisansı (dahil)": ticari_marka,
            "Üretim süreci patenti (dahil)": patent_uretim,
            "Know-how (dahil)": know_how,
            "Satış koşulu dağıtım/tekrar satış hakkı (dahil)": dagitim_tekrar_satis,
            "TR'de çoğaltma hakkı (hariç)": tr_cogaltma,
        },
        "alternatifler": {
            "Dağıtım ve tekrar satış hakkı hariç bırakılırsa": toplam - dagitim_tekrar_satis,
            "TR'de çoğaltma hakkı da eklenirse (tüm kalemler)": toplam + tr_cogaltma,
        },
    }


@soru("GM-2025-019",
      konu="Tam muafiyetli geçici ithalatın serbest dolaşıma girişinde GK 207 gecikme zammı ve vergi toplamı",
      resmi="C",
      siklar={"A": 3000, "B": 3200, "C": 3264, "D": 3520, "E": 3584},
      birim="TL",
      kalip=["FAIZ", "TEMINAT", "KDV_MATRAH"])
def gm_2025_019():
    """10.000 TL kıymetli tam muafiyetli geçici ithal eşyanın serbest dolaşıma girişi; banka teminat mektubuna 4 aylık %2,5 GK 207 gecikme zammı; GV %10, KDV %20; tahsili gereken vergiler toplamı?"""
    gk = 10_000
    gv_oran = 0.10
    kdv_oran = 0.20
    ay = 4
    aylik_gz_oran = 0.025

    gv = gk * gv_oran
    baslangic_kdv = (gk + gv) * kdv_oran
    teminata_baglanan_vergi = gv + baslangic_kdv          # 1.000 + 2.200 = 3.200 TL
    gecikme_zammi = teminata_baglanan_vergi * (ay * aylik_gz_oran)  # 3.200 * %10 = 320 TL

    # KDVK md. 21/c uygulaması: beyanname tesciline kadar doğan GK 207 gecikme zammı KDV matrahına dahil edilir.
    kdv_matrahi = gk + gv + gecikme_zammi
    kdv = kdv_matrahi * kdv_oran
    tahsili_gereken_vergiler = gv + kdv                   # Gecikme zammı vergi değildir, ayrıca tahsil edilir

    return {
        "ana": tahsili_gereken_vergiler,
        "ara": {
            "GV (%10)": gv,
            "Teminata bağlanan başlangıç vergisi (GV + başlangıç KDV)": teminata_baglanan_vergi,
            "GK 207 gecikme zammı (4 ay × %2,5 = %10)": gecikme_zammi,
            "KDV matrahı (GK + GV + gecikme zammı)": kdv_matrahi,
            "KDV (%20)": kdv,
            "Tahsili gereken vergiler toplamı (GV + KDV)": tahsili_gereken_vergiler,
        },
        "alternatifler": {
            "Gecikme zammı KDV matrahına girmezse (yalnız vergiler)": gv + baslangic_kdv,
            "Gecikme zammı KDV matrahına girmez ama toplama eklenirse": gv + baslangic_kdv + gecikme_zammi,
            "Gecikme zammı hem KDV matrahına girer hem toplama eklenirse": tahsili_gereken_vergiler + gecikme_zammi,
        },
    }


@soru("GM-2025-020",
      konu="Gümrük kıymeti (satıcı garantisi + stopajlı net lisans brütleştirme + hariç unsurlar)",
      resmi="D",
      siklar={"A": 20000, "B": 21500, "C": 21900, "D": 22000, "E": 23000},
      birim="TL",
      kalip=["KIYMET_UNSUR"])
def gm_2025_020():
    """200 adet × 100 TL CIF Mersin makine + 1.500 TL satıcı garantisi + 400 TL net lisans (%20 KV stopajı) + hariç yurt içi/finansman giderleri; gümrük kıymeti?"""
    adet = 200
    birim_cif = 100
    cif = adet * birim_cif                    # 20.000 TL
    satici_garantisi = 1_500                  # GK 24/3-a: satıcı tarafından sağlanan garanti -> DAHİL
    net_lisans = 400
    stopaj_orani = 0.20
    brut_lisans = net_lisans / (1 - stopaj_orani)  # 400 / 0.80 = 500 TL (stopaj dahil brüt tutar -> DAHİL)

    # Hariç tutulan unsurlar:
    # IV. TR'de üniversitede ekspertiz (1.000 TL KDV dahil) -> GK 27 kapsamında değil -> 0
    # V. Tescil sonrası fazla mesai (1.000 TL) -> tescil sonrası gider -> 0
    # VI. Ardiye (1.000 tescil öncesi + 500 tescil sonrası) -> antrepoda muhafaza gideri -> 0
    # VII. Yazılı finansman anlaşması piyasa faizi (1.000 TL) + BSMV (50 TL) -> GK 28/c -> 0
    # VIII. İthalatçı bankasına akreditif teyit komisyonu (1.000 TL) -> satıcıya/yararına değil -> 0

    gk = cif + satici_garantisi + brut_lisans

    return {
        "ana": gk,
        "ara": {
            "CIF bedel (200 × 100)": cif,
            "Satıcı tarafından sağlanan garanti": satici_garantisi,
            "Brüt lisans ücreti (400 / 0,80)": brut_lisans,
            "Gümrük kıymeti": gk,
        },
        "alternatifler": {
            "Lisans brütleştirilmeden net (400 TL) eklenirse": cif + satici_garantisi + net_lisans,
            "Lisans hariç, yalnız garanti eklenirse": cif + satici_garantisi,
            "Tescil öncesi ardiye veya teyit komisyonu (+1.000 TL) eklenirse": gk + 1_000,
        },
    }


@soru("GM-2025-062",
      konu="180 günü aşan vadeli ihracatta ihracat bedeli yurda getirme süresi",
      resmi="B",
      siklar={"A": 270, "B": 290, "C": 320, "D": 360, "E": 380},
      birim="gün",
      kalip=["ZAMANASIMI"])
def gm_2025_062():
    """Fiili ihracattan itibaren 200 günlük vade belirlenen ihracatta TCMB İhracat Genelgesine göre azami yurda getirme süresi?"""
    vade_gun = 200
    ek_sure_gun = 90          # TCMB İhracat Genelgesi md. 5/5: >180 gün vade varsa vade bitiminden itibaren 90 gün
    azami_sure = vade_gun + ek_sure_gun

    return {
        "ana": azami_sure,
        "ara": {
            "Sözleşme vadesi (>180 gün)": vade_gun,
            "Vade bitimi sonrası ek süre": ek_sure_gun,
            "Azami süre": azami_sure,
        },
        "alternatifler": {
            "180 gün + 90 gün (vade dikkate alınmazsa)": 180 + 90,
            "Vade + 180 gün": vade_gun + 180,
        },
    }


hesap_degil("GM-2025-086",
            "GKAİR'de değişmemiş veya ara aşamadaki üründe vergi hesaplama usulünü soran salt mevzuat bilgisi; sayısal veri ve aritmetik işlem yok")


# =============================================================================
# GM 2026 (15 Kasım 2026 — B Kitapçığı)
# =============================================================================

@soru("GM-2026-036",
      konu="İthalatta KDV matrahı (tescil öncesi/sonrası ardiye, ekspertiz, fazla mesai, yurt içi nakliye, ÖTV)",
      resmi="A",
      siklar={"A": 72840, "B": 73000, "C": 73200, "D": 74400, "E": 75600},
      birim="TL",
      kalip=["OTV_NISPI", "KDV_MATRAH"])
def gm_2026_036():
    """CIF 60.000 TL; tescil öncesi 700 TL ve sonrası 300 TL ardiye; ithalat sonrası 2.000 TL ekspertiz, tescil sonrası 1.000 TL fazla mesai, 1.000 TL Ankara taşıma; GV %0, ÖTV %20, KDV %20; KDV matrahı?"""
    cif = 60_000
    ardiye_tescil_oncesi = 700
    ardiye_tescil_sonrasi = 300
    ekspertiz_ithalat_sonrasi = 2_000
    fazla_mesai_tescil_sonrasi = 1_000
    yurtici_tasima = 1_000
    gv_oran = 0.00
    otv_oran = 0.20

    gk = cif
    gv = gk * gv_oran
    # Yalnız tescil öncesi vergilendirilmeyen ardiye (700 TL) KDVK 21/c & ÖTVK 11/3 uyarınca ÖTV ve KDV matrahına girer.
    otv_matrahi = gk + gv + ardiye_tescil_oncesi
    otv = otv_matrahi * otv_oran
    kdv_matrahi = otv_matrahi + otv

    return {
        "ana": kdv_matrahi,
        "ara": {
            "Gümrük kıymeti (CIF)": gk,
            "GV (%0)": gv,
            "Tescil öncesi ardiye": ardiye_tescil_oncesi,
            "ÖTV matrahı": otv_matrahi,
            "ÖTV (%20)": otv,
            "KDV matrahı": kdv_matrahi,
        },
        "alternatifler": {
            "Ardiyenin tamamı (1.000 TL) dahil edilirse": (gk + ardiye_tescil_oncesi + ardiye_tescil_sonrasi) * (1 + otv_oran),
            "Ardiye 1.000 + fazla mesai 1.000 dahil edilirse": (gk + 1_000 + fazla_mesai_tescil_sonrasi) * (1 + otv_oran),
            "Tescil öncesi ardiye ÖTV matrahına girmeyip yalnız KDV matrahına girerse": gk + ardiye_tescil_oncesi + gk * otv_oran,
        },
    }


@soru("GM-2026-037",
      konu="Gümrük kıymeti (FOB + navlun + belgesiz %3 emsal sigorta; ortak veri S37-S38)",
      resmi="B",
      siklar={"A": 100000, "B": 106000, "C": 109000, "D": 114000, "E": 116000},
      birim="TL",
      kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2026_037():
    """100 adet × 1.000 USD FOB; 3.000 USD navlun; belgesiz sigorta (%3); hariç yurt içi ekspertiz/fazla mesai/ardiye/satın alma komisyonu; 1 USD=1 TL; gümrük kıymeti?"""
    kur = 1
    adet = 100
    birim_fob = 1_000
    fob = adet * birim_fob * kur                 # 100.000 TL
    navlun = 3_000 * kur                         # 3.000 TL (GK 27/1-e)
    sigorta_emsal = fob * 0.03                   # 3.000 TL (GY md. 51/9: belgesiz sigorta = FOB'un %3'ü)
    # Hariç: KDV dahil ekspertiz (2.000), tescil sonrası fazla mesai (3.000), ardiye (3.000), satın alma komisyonu (1.000)

    gk = fob + navlun + sigorta_emsal

    return {
        "ana": gk,
        "ara": {
            "FOB bedel (100 × 1.000 USD × 1)": fob,
            "Yurt dışı navlun": navlun,
            "Emsal sigorta (FOB × %3, GY 51/9)": sigorta_emsal,
            "Gümrük kıymeti": gk,
        },
        "alternatifler": {
            "Emsal sigorta eklenmezse (FOB + navlun)": fob + navlun,
            "Ardiye (3.000) eklenirse": gk + 3_000,
        },
    }


@soru("GM-2026-038",
      konu="KDV matrahı (GK + GV + EMY + tescil öncesi ardiye + satın alma komisyonu; ortak veri S37-S38)",
      resmi="B",
      siklar={"A": 117000, "B": 120600, "C": 130600, "D": 131900, "E": 143500},
      birim="TL",
      kalip=["KIYMET_UNSUR", "EMY", "KDV_MATRAH", "DOVIZ"])
def gm_2026_038():
    """S37 ortak verileri: GK 106.000 TL; %10 GV; 10 USD/adet EMY; tescil öncesi 2.000 TL ardiye; 1.000 USD satın alma komisyonu; KDV dahil 2.000 TL ekspertiz ve tescil sonrası giderler hariç; KDV matrahı?"""
    kur = 1
    adet = 100
    fob = adet * 1_000 * kur
    navlun = 3_000 * kur
    sigorta_emsal = fob * 0.03
    gk = fob + navlun + sigorta_emsal            # 106.000 TL

    gv = gk * 0.10                               # 10.600 TL
    emy = adet * 10 * kur                        # 1.000 TL
    ardiye_tescil_oncesi = 3_000 - 1_000         # 2.000 TL (KDVK 21/c -> dahil)
    satin_alma_komisyonu = 1_000 * kur           # 1.000 TL (yurt dışı vergilendirilmemiş gider, KDVK 21/c -> dahil)
    # Hariç: KDV dahil ekspertiz (2.000 TL - vergilendirilmiş), tescil sonrası fazla mesai (3.000 TL) ve ardiye (1.000 TL)

    kdv_matrahi = gk + gv + emy + ardiye_tescil_oncesi + satin_alma_komisyonu

    return {
        "ana": kdv_matrahi,
        "ara": {
            "Gümrük kıymeti": gk,
            "GV (%10)": gv,
            "EMY (100 × 10 USD)": emy,
            "Tescil öncesi ardiye": ardiye_tescil_oncesi,
            "Satın alma komisyonu (KDVK 21/c)": satin_alma_komisyonu,
            "KDV matrahı": kdv_matrahi,
        },
        "alternatifler": {
            "Satın alma komisyonu hariç bırakılırsa": kdv_matrahi - satin_alma_komisyonu,
            "KDV dahil ekspertiz (2.000) de eklenirse": kdv_matrahi + 2_000,
        },
    }


@soru("GM-2026-039",
      konu="Gümrük vergisi matrahı (CIF + ambalaj + Türkiye'deki üçüncü kişiye ödenen lisans; ortak veri S39-S40)",
      resmi="D",
      siklar={"A": 20000, "B": 21000, "C": 24000, "D": 31000, "E": 34000},
      birim="TL",
      kalip=["KIYMET_UNSUR", "DOVIZ"])
def gm_2026_039():
    """1.000 adet × 20 USD CIF lisanslı okul çantası + 1 USD/adet ambalaj + TR'deki C firmasına satış koşulu 10.000 USD marka lisansı; kendi hesabına 3.000 USD pazarlama hariç; 1 USD=1 TL; GV matrahı?"""
    kur = 1
    adet = 1_000
    cif = adet * 20 * kur                        # 20.000 TL
    ambalaj = adet * 1 * kur                     # 1.000 TL (GK 27/1-a-iii -> dahil)
    lisans_tr_c = 10_000 * kur                   # 10.000 TL (GK 27/1-c, GY 56/3, 56/6: alacaklının yerleşik olduğu ülke önemsiz -> dahil)
    pazarlama_kendi = 3_000 * kur                # 3.000 TL (GY 43: alıcının kendi hesabına pazarlama -> hariç)

    gv_matrahi = cif + ambalaj + lisans_tr_c

    return {
        "ana": gv_matrahi,
        "ara": {
            "CIF bedel (1.000 × 20 USD)": cif,
            "Ambalaj bedeli (1.000 × 1 USD)": ambalaj,
            "Ticari marka lisans ücreti (TR'deki C firmasına)": lisans_tr_c,
            "Gümrük vergisi matrahı": gv_matrahi,
        },
        "alternatifler": {
            "Pazarlama masrafı (3.000) dahil edilirse": gv_matrahi + pazarlama_kendi,
            "TR'deki C firmasına ödenen lisans hariç bırakılırsa": cif + ambalaj,
        },
    }


@soru("GM-2026-040",
      konu="KDV ve gümrüklenmiş değer (ortak veri S39-S40)",
      resmi="D",
      siklar={"A": (2200, 24200), "B": (2310, 25410), "C": (2640, 29040),
              "D": (3410, 37510), "E": (3740, 40140)},
      birim="TL",
      kalip=["KDV_MATRAH", "GUMRUKLENMIS_DEGER", "DOVIZ"])
def gm_2026_040():
    """S39 ortak verileri: GV matrahı 31.000 TL, GV %10, KDV %10; KDV ve gümrüklenmiş değer (sırasıyla)?"""
    gk = 31_000
    gv_oran = 0.10
    kdv_oran = 0.10

    gv = gk * gv_oran                            # 3.100 TL
    kdv_matrahi = gk + gv                        # 34.100 TL
    kdv = kdv_matrahi * kdv_oran                 # 3.410 TL
    gumruklenmis_deger = gk + gv + kdv           # 37.510 TL (5607 s.K. md. 2/1-a)

    # Alternatif: lisans hariç GK=21.000 olsaydı
    gk_alt = 21_000
    gv_alt = gk_alt * gv_oran
    kdv_alt = (gk_alt + gv_alt) * kdv_oran
    gd_alt = gk_alt + gv_alt + kdv_alt

    return {
        "ana": (kdv, gumruklenmis_deger),
        "ara": {
            "Gümrük kıymeti (S39)": gk,
            "GV (%10)": gv,
            "KDV matrahı": kdv_matrahi,
            "KDV (%10)": kdv,
            "Gümrüklenmiş değer (GK + GV + KDV)": gumruklenmis_deger,
        },
        "alternatifler": {
            "Lisans hariç (GK = 21.000 TL) ile hesaplanırsa": (kdv_alt, gd_alt),
        },
    }


@soru("GM-2026-041",
      konu="Gümrük kıymeti (FOB + satış koşulu lisans + bedelsiz malzeme + nakliye + sigorta)",
      resmi="D",
      siklar={"A": 12500, "B": 13500, "C": 14500, "D": 15500, "E": 16500},
      birim="USD",
      kalip=["KIYMET_UNSUR"])
def gm_2026_041():
    """1.000 adet × 10 USD FOB oyuncak araba + 1 USD/adet lisans + Kanada'dan 2.000 USD bedelsiz malzeme + 2.000 nakliye + 500 sigorta; kendi adına 1.000 USD reklam hariç; gümrük kıymeti?"""
    adet = 1_000
    fob = adet * 10                              # 10.000 USD
    lisans = adet * 1                            # 1.000 USD (GK 27/1-c -> dahil)
    reklam_kendi = 1_000                         # 1.000 USD (GY 43: kendi adına pazarlama -> hariç)
    bedelsiz_malzeme = 2_000                     # 2.000 USD (GK 27/1-b-i: üçüncü ülkeden alınıp gönderilen malzeme -> dahil)
    nakliye = 2_000                              # 2.000 USD (GK 27/1-e -> dahil)
    sigorta = 500                                # 500 USD (GK 27/1-e -> dahil)

    gk = fob + lisans + bedelsiz_malzeme + nakliye + sigorta

    return {
        "ana": gk,
        "ara": {
            "FOB bedel": fob,
            "Satış koşulu lisans ücreti": lisans,
            "Kanada'dan bedelsiz gönderilen malzeme": bedelsiz_malzeme,
            "Nakliye + Sigorta": nakliye + sigorta,
            "Gümrük kıymeti": gk,
        },
        "alternatifler": {
            "Kendi adına reklam (1.000 USD) eklenirse": gk + reklam_kendi,
            "Lisans hariç bırakılırsa": gk - lisans,
            "Bedelsiz malzeme hariç bırakılırsa": gk - bedelsiz_malzeme,
        },
    }


@soru("GM-2026-042",
      konu="Gümrük kıymeti (kalıp + navlun/sigorta + alıcının üstlendiği ihracat vergileri; satıcı ambalajı ve ithalat vergileri hariç)",
      resmi="C",
      siklar={"A": 11500, "B": 13500, "C": 13900, "D": 14000, "E": 17400},
      birim="USD",
      kalip=["KIYMET_UNSUR"])
def gm_2026_042():
    """FOB 10.000 $; alıcı M'nin üstlendiği kalıp 2.000 $ ve A ülkesi ihracat vergisi 400 $; navlun+sigorta 1.500 $; satıcı X'in ambalajı 500 $ ve TR ithalat vergisi 3.000 $ hariç; gümrük kıymeti?"""
    fob = 10_000
    kalip_m = 2_000                              # GK 27/1-b-ii: alıcı M üstlenmiş -> DAHİL
    ambalaj_x = 500                              # GK 27/1-a: satıcı X üstlenmiş (FOB içinde) -> HARİÇ
    ithalat_vergileri_tr = 3_000                 # GK 28/f: TR'de ödenecek ithalat vergileri -> HARİÇ
    navlun_sigorta = 1_500                       # GK 27/1-e -> DAHİL
    ihracat_vergileri_a_m = 400                  # GK 24/3-a: alıcı M'nin üstlendiği ihraç ülkesi ihracat vergisi -> DAHİL

    gk = fob + kalip_m + navlun_sigorta + ihracat_vergileri_a_m

    return {
        "ana": gk,
        "ara": {
            "FOB satış bedeli": fob,
            "M tarafından üstlenilen kalıp": kalip_m,
            "Navlun + Sigorta": navlun_sigorta,
            "M tarafından üstlenilen A ülkesi ihracat vergisi": ihracat_vergileri_a_m,
            "Gümrük kıymeti": gk,
        },
        "alternatifler": {
            "İhracat vergileri (400 $) hariç bırakılırsa": gk - ihracat_vergileri_a_m,
            "İhracat vergisi hariç, satıcı X ambalajı (500 $) eklenirse": gk - ihracat_vergileri_a_m + ambalaj_x,
            "Ambalaj ve TR ithalat vergileri de eklenirse": gk + ambalaj_x + ithalat_vergileri_tr,
        },
    }


@soru("GM-2026-043",
      konu="ÖTV (I) sayılı liste ithalinde gümrükçe tahsil edilecek KDV ve toplam vergi (yeni KDVK 21/ç uygulaması)",
      resmi="D",
      siklar={"A": (4800, 8800), "B": (5800, 10900), "C": (10700, 14600),
              "D": (12800, 16800), "E": (14500, 20200)},
      birim="TL",
      kalip=["OTV_MAKTU", "KDV_MATRAH", "TEMINAT"])
def gm_2026_043():
    """ÖTV (I)-(A) cetveli; CIF 20.000 TL, 2.000 litre, ÖTV 20 TL/L, GV %20, KDV %20; gümrükçe tahsil edilecek KDV ve toplam vergi? (Yeni KDVK 21/ç uygulanmış!)"""
    cif = 20_000
    miktar_lt = 2_000
    otv_maktu = 20                               # TL/litre (ÖTVK 16/4: gümrükte teminata bağlanır, tahsil edilmez)
    gv_oran = 0.20
    kdv_oran = 0.20

    gv = cif * gv_oran                           # 4.000 TL
    teminat_otv = miktar_lt * otv_maktu          # 40.000 TL (teminata bağlanır)

    # YENİ KDVK md. 21/ç (24.07.2025, 7555 s.K.): teminata bağlanan ÖTV (I) tutarı KDV matrahına DAHİLDİR!
    kdv_matrahi = cif + gv + teminat_otv         # 20.000 + 4.000 + 40.000 = 64.000 TL
    kdv = kdv_matrahi * kdv_oran                 # 12.800 TL
    toplam_vergi = gv + kdv                      # 4.000 + 12.800 = 16.800 TL (ÖTV nakden tahsil edilmez)

    # Eski kural (24.07.2025 öncesi, GM-2025-015 resmî cevabındaki kural -> şık A çeldiricisi!)
    kdv_eski = (cif + gv) * kdv_oran             # 4.800 TL
    toplam_eski = gv + kdv_eski                  # 8.800 TL

    return {
        "ana": (kdv, toplam_vergi),
        "ara": {
            "GV (%20)": gv,
            "Teminata bağlanan ÖTV (I) (tahsil edilmez)": teminat_otv,
            "KDV matrahı (KDVK 21/ç — yeni kural)": kdv_matrahi,
            "KDV (%20)": kdv,
            "Gümrükçe tahsil edilecek toplam vergi (GV + KDV)": toplam_vergi,
        },
        "alternatifler": {
            "Eski KDVK 21 (teminat ÖTV KDV matrahına girmez — GM-2025-015 resmî kuralı)": (kdv_eski, toplam_eski),
        },
    }


@soru("GM-2026-044",
      konu="Sonradan kontrolde GTİP farkından doğan İGV + KDV farkı ve GK 234/1-a cezası",
      resmi="D",
      siklar={"A": 6000, "B": 12000, "C": 15000, "D": 18000, "E": 24000},
      birim="TL",
      kalip=["IGV", "KDV_MATRAH", "CEZA_234"])
def gm_2026_044():
    """Sonradan kontrolde X (%20 İGV, %20 KDV) yerine Y (%25 İGV, %20 KDV) GTİP'i; GV %0, GK 100.000 TL; tebliğ edilecek ceza toplamı?"""
    gk = 100_000
    kdv_oran = 0.20

    # Beyan edilen (X GTİP)
    igv_x = gk * 0.20                            # 20.000 TL
    kdv_x = (gk + igv_x) * kdv_oran              # 24.000 TL
    toplam_x = igv_x + kdv_x                     # 44.000 TL

    # Olması gereken (Y GTİP)
    igv_y = gk * 0.25                            # 25.000 TL
    kdv_y = (gk + igv_y) * kdv_oran              # 25.000 TL
    toplam_y = igv_y + kdv_y                     # 50.000 TL

    igv_fark = igv_y - igv_x                     # 5.000 TL
    kdv_fark = kdv_y - kdv_x                     # 1.000 TL
    vergi_farki = toplam_y - toplam_x            # 6.000 TL
    fark_orani = vergi_farki / toplam_x          # %13,64 > %5 (GK 234/1-a eşiği aşılmıştır)
    ceza = vergi_farki * 3                       # 18.000 TL

    return {
        "ana": ceza,
        "ara": {
            "Beyan edilen (İGV + KDV)": toplam_x,
            "Olması gereken (İGV + KDV)": toplam_y,
            "İGV farkı": igv_fark,
            "KDV farkı": kdv_fark,
            "Toplam vergi farkı": vergi_farki,
            "Fark oranı (%)": round(fark_orani * 100, 2),
            "GK 234/1-a para cezası (3 kat)": ceza,
        },
        "alternatifler": {
            "Yalnız İGV farkı × 3 (KDV farkı hariç)": igv_fark * 3,
            "Ek tahakkuk + ceza toplamı": vergi_farki + ceza,
        },
    }


@soru("GM-2026-045",
      konu="Kendiliğinden bildirimde (GK 234/3) eksik kıymet beyanı vergisi ve %10 ceza",
      resmi="C",
      siklar={"A": (230000, 76800), "B": (230000, 115200), "C": (256000, 76800),
              "D": (256000, 115200), "E": (256000, 768000)},
      birim="TL",
      kalip=["IGV", "KDV_MATRAH", "CEZA_234", "EKSIK_KIYMET_CEZA", "PISMANLIK_INDIRIM"])
def gm_2026_045():
    """4.000.000 TL makine ithali; beyan edilmeyen 500.000 TL idarece tespit öncesi bildirilmiş; GV %6, İGV %20, KDV %20; vergi ve ceza?"""
    beyan_gk = 4_000_000
    eksik_odeme = 500_000
    gv_oran = 0.06
    igv_oran = 0.20
    kdv_oran = 0.20

    gv_fark = eksik_odeme * gv_oran              # 30.000 TL
    igv_fark = eksik_odeme * igv_oran            # 100.000 TL
    kdv_matrah_fark = eksik_odeme + gv_fark + igv_fark  # 630.000 TL
    kdv_fark = kdv_matrah_fark * kdv_oran        # 126.000 TL
    vergi_farki = gv_fark + igv_fark + kdv_fark  # 256.000 TL

    normal_ceza = vergi_farki * 3                # 768.000 TL (GK 234/1-b)
    ceza = normal_ceza * 0.10                    # 76.800 TL (GK 234/3: kendiliğinden bildirimde %10)

    return {
        "ana": (vergi_farki, ceza),
        "ara": {
            "Ek GV (%6)": gv_fark,
            "Ek İGV (%20)": igv_fark,
            "Ek KDV matrahı": kdv_matrah_fark,
            "Ek KDV (%20)": kdv_fark,
            "Toplam ek vergi": vergi_farki,
            "Normal ceza (3 kat)": normal_ceza,
            "GK 234/3 cezası (%10)": ceza,
        },
        "alternatifler": {
            "Eski GK 234/3 oranı (%15) ile": (vergi_farki, normal_ceza * 0.15),
            "GK 234/3 indirimi uygulanmazsa (tam 3 kat)": (vergi_farki, normal_ceza),
            "KDV matrahına GV+İGV eklenmezse (230.000 vergi)": (gv_fark + igv_fark + eksik_odeme * kdv_oran, ceza),
        },
    }


@soru("GM-2026-046",
      konu="Eksik kıymet beyanı cezası (nispi GV + maktu EMY + KDV)",
      resmi="D",
      siklar={"A": 2100, "B": 2265, "C": 2310, "D": 2385, "E": 2400},
      birim="TL",
      kalip=["EMY", "KDV_MATRAH", "CEZA_234", "EKSIK_KIYMET_CEZA", "DOVIZ"])
def gm_2026_046():
    """200 adet kamera birim kıymet 5 $ beyan edilmiş, gerçek 20 $; %15 GV, 2 $/adet maktu EMY, %10 KDV; 1 USD=1 TL; eksik kıymet beyanı cezası?"""
    kur = 1
    adet = 200
    beyan_gk = adet * 5 * kur                    # 1.000 TL
    gercek_gk = adet * 20 * kur                  # 4.000 TL
    gv_oran = 0.15
    emy_birim = 2 * kur                          # Maktu: kıymet farkından etkilenmez!
    kdv_oran = 0.10

    # Beyana göre vergiler
    gv_beyan = beyan_gk * gv_oran                # 150 TL
    emy_beyan = adet * emy_birim                 # 400 TL
    kdv_beyan = (beyan_gk + gv_beyan + emy_beyan) * kdv_oran  # 155 TL
    toplam_beyan = gv_beyan + emy_beyan + kdv_beyan           # 705 TL

    # Gerçek kıymete göre vergiler
    gv_gercek = gercek_gk * gv_oran              # 600 TL
    emy_gercek = adet * emy_birim                # 400 TL (maktu, değişmez!)
    kdv_gercek = (gercek_gk + gv_gercek + emy_gercek) * kdv_oran  # 500 TL
    toplam_gercek = gv_gercek + emy_gercek + kdv_gercek           # 1.500 TL

    gv_fark = gv_gercek - gv_beyan               # 450 TL
    emy_fark = emy_gercek - emy_beyan            # 0 TL
    kdv_fark = kdv_gercek - kdv_beyan            # 345 TL
    vergi_farki = toplam_gercek - toplam_beyan   # 795 TL
    ceza = vergi_farki * 3                       # 2.385 TL (GK md. 234/1-b)

    return {
        "ana": ceza,
        "ara": {
            "Beyan kıymeti / Gerçek kıymet": (beyan_gk, gercek_gk),
            "GV farkı": gv_fark,
            "EMY farkı (maktu, değişmez)": emy_fark,
            "KDV farkı": kdv_fark,
            "Toplam vergi farkı": vergi_farki,
            "GK 234/1-b ceza (3 kat)": ceza,
        },
        "alternatifler": {
            "KDV farkında GV farkı dikkate alınmazsa (450 + 300) × 3": (gv_fark + (gercek_gk - beyan_gk) * kdv_oran) * 3,
        },
    }


# =============================================================================
# GMY 2021–2026
# =============================================================================
@soru("GMY-2022-087", konu="Ek tahakkuk (ilave gümrük vergisi) müteselsil sorumluluk ödeme paylaşımı", resmi="B",
      siklar={"A": "Yalnız I", "B": "Yalnız II", "C": "I ve II", "D": "I, II ve IV", "E": "II, III ve IV"},
      birim="", kalip=["IGV"])
def gmy_2022_087():
    """11.500 TL ek tahakkuktan X kişisi ve gümrük müşaviri müştereken ve müteselsilen sorumludur; hangisi/hangileri yanlıştır?"""
    ek_tahakkuk = 11_500  # TL (ilave gümrük vergisi)
    # GK md. 181/2, 192 ve Tahsilat İşlemleri Tebliği (Seri No: 2) md. 5/4:
    # Müteselsil sorumlulukta vergi aslı bir kez ödenir; toplam 11.500 TL ödendiğinde borç kapanır.
    onermeler = {
        "I": (10_000 + 1_500 == ek_tahakkuk),       # 11.500 TL tamamlanır -> Doğru
        "II": (11_500 + 11_500 == ek_tahakkuk),     # Ayrı ayrı 11.500 = 23.000 TL zorunluluğu yok -> Yanlış
        "III": (11_500 + 0 == ek_tahakkuk),         # Yalnızca X'in 11.500 TL ödemesi yeterlidir -> Doğru
        "IV": (0 + 11_500 == ek_tahakkuk),          # Yalnızca GM'nin 11.500 TL ödemesiyle kapanır -> Doğru
    }
    yanlislar = [k for k, v in onermeler.items() if not v]
    sonuc = f"Yalnız {yanlislar[0]}" if len(yanlislar) == 1 else ", ".join(yanlislar)
    return {
        "ana": sonuc,
        "ara": {
            "Ek tahakkuk toplamı (TL)": ek_tahakkuk,
            "I. önerme toplam ödeme (10.000 + 1.500)": 10_000 + 1_500,
            "II. önerme toplam ödeme (11.500 × 2)": 11_500 * 2,
            "Yanlış önerme": sonuc,
        },
    }


@soru("GMY-2023-045", konu="İthal eşyasında gümrüklenmiş değer hesabı", resmi="D",
      siklar={"A": 25000, "B": 45000, "C": 50000, "D": 55000, "E": 66000},
      birim="TL", kalip=["GUMRUKLENMIS_DEGER"])
def gmy_2023_045():
    """CIF kıymeti 50.000 TL, gümrük vergileri toplamı 5.000 TL olan ithal eşyasının gümrüklenmiş değeri kaç TL'dir?"""
    cif = 50_000
    gumruk_vergileri = 5_000
    # GK md. 3/26 ve 5607 s.K. md. 2/1-b: İthal eşyası için gümrüklenmiş değer = CIF kıymet + gümrük vergileri
    gumruklenmis_deger = cif + gumruk_vergileri
    return {
        "ana": gumruklenmis_deger,
        "ara": {"CIF kıymet": cif, "Gümrük vergileri toplamı": gumruk_vergileri},
        "alternatifler": {
            "Yalnız CIF kıymet": cif,
            "CIF - gümrük vergileri (hatalı çıkarma)": cif - gumruk_vergileri,
        },
    }


@soru("GMY-2024-026", konu="İlişkili kişiler satışında ilişkinin beyan edilmemesi usulsüzlük cezası (2024)", resmi="B",
      siklar={"A": 828, "B": 1656, "C": 3312, "D": 4968, "E": 6624},
      birim="TL", kalip=["CEZA_241"])
def gmy_2024_026():
    """Vergi kaybı doğmasa da GK 24 kapsamındaki alıcı-satıcı ilişkisinin beyan edilmemesinde 2024 yılı usulsüzlük cezası kaç TL'dir?"""
    # 2023 yılı 241/1 tutarı = 523 TL; 2023 YDO = %58,46 -> int(523 * 1.5846) = 828 TL (GK md. 241/2)
    tutar_241_1_2024 = 828
    # GK md. 241/3-b: Vergi kaybı doğurmamasına karşın GK 24 ilişkisinin beyan edilmemesi -> 2 kat
    kat = 2
    ceza = tutar_241_1_2024 * kat
    return {
        "ana": ceza,
        "ara": {
            "2024 yılı GK 241/1 (1 kat)": tutar_241_1_2024,
            "Uygulanan kat (GK 241/3-b)": kat,
        },
        "alternatifler": {
            "1 kat (GK 241/1)": tutar_241_1_2024 * 1,
            "4 kat (GK 241/4)": tutar_241_1_2024 * 4,
            "6 kat (GK 241/5)": tutar_241_1_2024 * 6,
            "8 kat (GK 241/6)": tutar_241_1_2024 * 8,
        },
    }


@soru("GMY-2024-085", konu="Firmaya ve gümrük müşavirine tebliğ edilen idari para cezasının ödenmesi (iştirak)", resmi="B",
      siklar={"A": "Yalnız I", "B": "Yalnız III", "C": "Yalnız V", "D": "I ve IV", "E": "I, II ve IV"},
      birim="", kalip=["CEZA_234"])
def gmy_2024_085():
    """25.000 TL idari para cezası hem X firmasına hem gümrük müşavirine tebliğ edilmiştir; hangi ifade(ler) doğrudur?"""
    ceza = 25_000
    # 5326 s. Kabahatler K. md. 14/1 ve Tahsilat İşlemleri Tebliği (Seri No: 2) md. 8/1-3:
    # İştirak halinde idari para cezası her bir faile ayrı ayrı uygulanır ve tebliğ edilir (cezaların şahsiliği).
    x_pay = ceza
    gm_pay = ceza
    toplam_tahsil = x_pay + gm_pay  # 50.000 TL (ayrı ayrı 25.000 + 25.000)
    onermeler = {
        "I": False,                                         # Yalnız X 25.000 öderse kapanmaz
        "II": False,                                        # Öncelik sırası yoktur
        "III": (x_pay == 25_000 and gm_pay == 25_000),      # Her biri ayrı ayrı 25.000 TL öder -> Doğru
        "IV": (12_500 == x_pay and 12_500 == gm_pay),       # Yarı yarıya paylaşımla kapanmaz -> Yanlış
        "V": (50_000 == x_pay),                             # X tek başına 50.000 ödemez -> Yanlış
    }
    dogrular = [k for k, v in onermeler.items() if v]
    sonuc = f"Yalnız {dogrular[0]}" if len(dogrular) == 1 else " ve ".join(dogrular)
    return {
        "ana": sonuc,
        "ara": {
            "X firmasının ödeyeceği (TL)": x_pay,
            "Gümrük müşavirinin ödeyeceği (TL)": gm_pay,
            "Toplam tahsilat (2 × 25.000 TL)": toplam_tahsil,
            "Doğru önerme": sonuc,
        },
        "alternatifler": {
            "Vergi aslı gibi müteselsil tek borç (25.000 TL) sayılsaydı": "I ve IV",
        },
    }


@soru("GMY-2025-024", konu="Kamu idaresi ithalatında noksan KDV ve kendiliğinden bildirim cezası (2025)", resmi="D",
      siklar={"A": 0, "B": 300, "C": 500, "D": 1191, "E": 3000},
      birim="TL", kalip=["CEZA_234", "CEZA_241", "PISMANLIK_INDIRIM"])
def gmy_2025_024():
    """2025'te Maden ve Petrol İşleri GM ithalatında 1.000 TL noksan KDV kendiliğinden bildirilmiştir; ceza kaç TL'dir?"""
    noksan_kdv = 1_000
    # 2024 yılı GK 241/1 tutarı = 828 TL; 2024 YDO = %43,93 -> int(828 * 1.4393) = 1.191 TL (2025 yılı tutarı)
    tutar_241_1_2025 = int(828 * 1.4393)
    # 1) Asıl kanuni dayanak (GK md. 234/4 + KDVK md. 51):
    #    Maden ve Petrol İşleri Genel Müdürlüğü (5018 s.K. II sayılı cetvel - özel bütçeli idare)
    #    genel yönetim kapsamındaki kamu idaresi olduğundan GK 234/1-3 uygulanmaz; GK 241/1 uygulanır.
    ceza_kamu_234_4 = tutar_241_1_2025
    # 2) Çapraz doğrulama (GK md. 234/1-b + 234/3 + 234/6):
    #    Özel sektör yükümlüsü olsa bile 1.000 × 3 × %10 = 300 TL < 1.191 TL olduğundan
    #    GK 234/6 alt sınırı gereği yine 241/1 tutarı (1.191 TL) uygulanırdı.
    ceza_234_1b = noksan_kdv * 3
    ceza_234_3_ham = ceza_234_1b * 0.10
    ceza_234_6_alt_sinirli = max(ceza_234_3_ham, tutar_241_1_2025)
    return {
        "ana": ceza_kamu_234_4,
        "ara": {
            "2025 GK 241/1 tutarı (828 × 1,4393 küsuratsız)": tutar_241_1_2025,
            "GK 234/1-b tam ceza (3 kat)": ceza_234_1b,
            "GK 234/3 kendiliğinden bildirim ham (%10)": ceza_234_3_ham,
            "GK 234/6 alt sınırlı çapraz kontrol": ceza_234_6_alt_sinirli,
        },
        "alternatifler": {
            "GK 234/3 (%10), 234/4 ve 234/6 ihmal edilirse": ceza_234_3_ham,
            "GK 234/1-c (yarısı), 234/3-4-6 ihmal edilirse": noksan_kdv * 0.50,
            "GK 234/1-b (3 kat), 234/3-4 ihmal edilirse": ceza_234_1b,
            "Ceza uygulanmaz (hatalı yorum)": 0,
        },
    }


@soru("GMY-2025-025", konu="Kullanılmış otomobilin bedelsiz ithalatında amortisman indirimi", resmi="D",
      siklar={"A": 2000, "B": 6000, "C": 7000, "D": 8000, "E": 10000},
      birim="TL", kalip=["KULLANILMIS_TASIT"])
def gmy_2025_025():
    """2025'te kesin dönüşle ithal edilen, 2023'te kullanılmış satın alınmış 2021 model otomobilin 2023 faturası 10.000 TL'dir; gümrük kıymeti?"""
    model_yili = 2021
    fatura_yili = 2023
    ithal_yili = 2025
    fatura_bedeli = 10_000
    # 2025/06 Genelge + 15.02.2013/03051 Tasarruflu Yazı:
    # Fatura yılı, model yılından 1 yıldan fazla sonra ise (kullanılmış alım):
    # fatura yılı için indirim yapılmaz; fatura yılından ithal yılına kadar geçen her yıl için %10 düşülür.
    gecen_yil = ithal_yili - fatura_yili  # 2024 ve 2025 -> 2 yıl
    amortisman_orani = gecen_yil * 0.10   # %20
    amortisman_tutari = fatura_bedeli * amortisman_orani
    gumruk_kiymeti = fatura_bedeli - amortisman_tutari
    return {
        "ana": gumruk_kiymeti,
        "ara": {
            "Model yılı / Fatura yılı / İthal yılı": f"{model_yili} / {fatura_yili} / {ithal_yili}",
            "Fatura yılından geçen yıl": gecen_yil,
            "Toplam amortisman oranı (%)": amortisman_orani * 100,
            "Amortisman tutarı (TL)": amortisman_tutari,
        },
        "alternatifler": {
            "Fatura yılından ilk yıl %20 + ikinci yıl %10 (%30 düşüm)": fatura_bedeli * (1 - 0.30),
            "Model yılından (2021) 4 yıl × %10 (%40 düşüm)": fatura_bedeli * (1 - 0.40),
            "Model yılından (2021) %20 + 3×%10 (%50 düşüm)": fatura_bedeli * (1 - 0.50),
            "Amortisman düşülmezse (fatura bedeli)": fatura_bedeli,
            "Yalnız amortisman tutarı (kalan kıymet yerine)": amortisman_tutari,
        },
    }


@soru("GMY-2025-026", konu="EXW ithalatta sınır öncesi nakliye ve sigorta giderleriyle gümrük kıymeti", resmi="C",
      siklar={"A": 5500, "B": 5550, "C": 5600, "D": 6050, "E": 6100},
      birim="TL", kalip=["KIYMET_UNSUR"])
def gmy_2025_026():
    """İran'dan EXW 5.000 TL ithalatta Urumiye-Van nakliye 1.000 TL (sınıra kadar 500, sonrası 500) ve sigorta 100 TL; gümrük kıymeti?"""
    exw = 5_000
    nakliye_toplam = 1_000
    nakliye_sinira_kadar = 500
    nakliye_sinirdan_sonra = 500
    sigorta_toplam = 100
    # GK md. 27/1-e: Türkiye'deki giriş yerine kadar yapılan nakliye ve sigorta giderleri eklenir.
    # GK md. 28/1-a: Giriş yerinden sonraki nakliye/sigorta ancak fiyattan ayırt edilebilmeleri koşuluyla hariç tutulur.
    # GY md. 51/6: Mesafe oranlaması yalnızca nakliye giderleri için öngörülmüştür; poliçede ayrılmayan sigortanın tamamı dahil edilir.
    gumruk_kiymeti = exw + nakliye_sinira_kadar + sigorta_toplam
    mesafe_orani = nakliye_sinira_kadar / nakliye_toplam
    return {
        "ana": gumruk_kiymeti,
        "ara": {
            "EXW fatura kıymeti": exw,
            "Sınıra kadar nakliye (dahil)": nakliye_sinira_kadar,
            "Sınırdan sonra nakliye (hariç)": nakliye_sinirdan_sonra,
            "Sigorta (poliçede ayrılmamış, tamamı dahil)": sigorta_toplam,
        },
        "alternatifler": {
            "Sigorta da mesafe oranıyla (%50 = 50 TL) bölünürse": exw + nakliye_sinira_kadar + sigorta_toplam * mesafe_orani,
            "Sigorta hiç eklenmezse": exw + nakliye_sinira_kadar,
            "Tüm nakliye + yarım sigorta": exw + nakliye_toplam + sigorta_toplam * mesafe_orani,
            "Tüm nakliye + tam sigorta": exw + nakliye_toplam + sigorta_toplam,
        },
    }


# ---------------------------------------------------------------------------
# HESAP_DEGIL: Salt bilgi / süre / oran / kat / limit soruları (aritmetik yok)
# ---------------------------------------------------------------------------
# 2021
hesap_degil("GMY-2021-026", "GK'daki gümrük rejimi sayısı (8); salt bilgi")
hesap_degil("GMY-2021-030", "Geri gelen eşya muafiyet süresi (3 yıl); salt bilgi")
hesap_degil("GMY-2021-039", "İndirgeme yönteminde satış süresi (90 gün); salt bilgi")
hesap_degil("GMY-2021-040", "Yolcu eşyası geçici depolama uzatma süresi (3 ay); salt bilgi")
hesap_degil("GMY-2021-041", "Antrepoda GOİK beyannamesi işlem tamamlama süresi (30 gün); salt bilgi")
hesap_degil("GMY-2021-050", "Yanlış rejim nedeniyle beyanname iptal talep süresi (3 ay); salt bilgi")
hesap_degil("GMY-2021-053", "Kısmi muafiyetle geçici ithalatta aylık vergi oranı (%3); salt bilgi")
hesap_degil("GMY-2021-082", "YYS kısmi teminat oranı (%10); salt bilgi")
hesap_degil("GMY-2021-084", "Gümrük müşaviri bilgi değişikliği bildirim süresi (1 hafta); salt bilgi")
hesap_degil("GMY-2021-086", "Asgari ücret tarifesi ihracat indirim oranı (%25); salt bilgi")
hesap_degil("GMY-2021-100", "5607 s.K. üç veya daha fazla kişiyle suçta artırım oranı (yarı); salt bilgi")

# 2022
hesap_degil("GMY-2022-022", "5607 s.K. örgüt faaliyeti artırım oranı (2 kat); salt bilgi")
hesap_degil("GMY-2022-030", "FSMH re'sen alıkoyma azami süresi (3 iş günü); salt bilgi")
hesap_degil("GMY-2022-032", "Özet beyan sonrası GOİK süreleri (45/20 gün); salt bilgi")
hesap_degil("GMY-2022-042", "GK 235/1-a ithali yasak eşya ceza katı (gümrüklenmiş değerin 4 katı); salt bilgi")
hesap_degil("GMY-2022-064", "GM/GMY izin belgesinin tedbiren geçici alınma azami süresi (6 ay); salt bilgi")
hesap_degil("GMY-2022-065", "2022 yılı GK 241/1 usulsüzlük cezası tutarı (235 TL, 1 kat); salt yıllık tablo bilgisi")
hesap_degil("GMY-2022-066", "GK 242 itiraz süresi (15 gün); salt bilgi")
hesap_degil("GMY-2022-069", "Antrepoda izinsiz elleçleme usulsüzlük ceza katı (4 kat); salt bilgi")
hesap_degil("GMY-2022-082", "İhracat amaçlı geçici depolama süresi ve ek süre (1 ay / 3 ay); salt bilgi")
hesap_degil("GMY-2022-086", "Yolcu beraberi hediyelik eşya limitleri (150/430 Avro); salt bilgi")
hesap_degil("GMY-2022-088", "Ek tahakkuk ödeme süresi (15 gün); salt bilgi")
hesap_degil("GMY-2022-090", "250.000 TL geri verme talebinde yetkili birim (GY md. 500 eşik karşılaştırması); aritmetik yok")
hesap_degil("GMY-2022-091", "Uluslararası anlaşma çerçevesinde geri verme başvuru süresi (1 yıl); salt bilgi")
hesap_degil("GMY-2022-093", "YYS başvurusu için asgari faaliyet süresi (3 yıl); salt bilgi")

# 2023
hesap_degil("GMY-2023-023", "Gümrük müşavirlerinin belge saklama süresi (5 yıl); salt bilgi")
hesap_degil("GMY-2023-024", "Disiplin cezaları uygulama zamanaşımı (3 yıl); salt bilgi")
hesap_degil("GMY-2023-026", "Gümrük müşavirleri değişiklik bildirim süresi (1 hafta); salt bilgi")
hesap_degil("GMY-2023-028", "Geçici mesleki faaliyetten alıkoyma süresi (6 ay – 1 yıl); salt bilgi")
hesap_degil("GMY-2023-029", "Yetkisiz iş takibi usulsüzlük ceza katı (4 kat); salt bilgi")
hesap_degil("GMY-2023-030", "GY Ek-82 stajyer/GMY bildirim ihlali usulsüzlük katı (1 kat); salt bilgi")
hesap_degil("GMY-2023-032", "YGM antrepo rapor sınırı (en çok 2 genel / toplam 4 antrepo); salt bilgi")
hesap_degil("GMY-2023-033", "GK 234/1-a %5'i aşan vergi farkı ceza katı (3 kat); salt bilgi")
hesap_degil("GMY-2023-037", "Kısmi muafiyette aylık vergi oranı (%3); salt bilgi")
hesap_degil("GMY-2023-039", "Özet beyan sonrası GOİK süreleri (45/20 gün); salt bilgi")
hesap_degil("GMY-2023-043", "GK 24 ilişkisi beyan edilmemesi ceza katı (2 kat); salt bilgi")
hesap_degil("GMY-2023-050", "Yolcu eşyası gümrük ambarı kalış süresi (3 ay); salt bilgi")
hesap_degil("GMY-2023-053", "Geri gelen eşya muafiyet süresi (3 yıl); salt bilgi")
hesap_degil("GMY-2023-060", "GK 239/1 beyansız ihracatta ceza oranı (FOB'un 1/10'u); salt bilgi")
hesap_degil("GMY-2023-062", "Antrepoda GOİK beyanname işlem süresi (30 gün); salt bilgi")
hesap_degil("GMY-2023-070", "Gümrük vergileri tebliğ zamanaşımı (3 yıl); salt bilgi")
hesap_degil("GMY-2023-074", "Antrepo/denizyolu GOİK/yolcu ambarı süre doğruluğu; salt bilgi")
hesap_degil("GMY-2023-086", "BTB geçerlilik süresi (6 yıl); salt bilgi")
hesap_degil("GMY-2023-087", "BMB geçerlilik süresi (3 yıl); salt bilgi")
hesap_degil("GMY-2023-094", "GM ve GMY sınavlarına azami giriş hakkı (3'er kez); salt bilgi")

# 2024
hesap_degil("GMY-2024-046", "İhracat amaçlı geçici depolama azami süresi (1 ay); salt bilgi")
hesap_degil("GMY-2024-061", "TIR Tebliği Nisan–Eylül azami güzergâh süresi (120 saat); salt bilgi")
hesap_degil("GMY-2024-064", "Özel antrepoda devredilen eşyanın çıkarılma süresi (5 iş günü); salt bilgi")
hesap_degil("GMY-2024-065", "5607 s.K. gümrük kapısı dışından sokmada artırım (1/3–1/2); salt bilgi")
hesap_degil("GMY-2024-075", "OKS başvurusu için asgari faaliyet süresi (2 yıl); salt bilgi")
hesap_degil("GMY-2024-076", "YYS geçerlilik süresi (süresiz); salt bilgi")
hesap_degil("GMY-2024-079", "Gümrük vergileri tebliğ zamanaşımı (3 yıl); salt bilgi")
hesap_degil("GMY-2024-082", "Vergi alacağına bağlı İPC tahakkuk zamanaşımı (3 yıl); salt bilgi")
hesap_degil("GMY-2024-083", "Uluslararası anlaşma geri verme başvuru süresi (1 yıl); salt bilgi")
hesap_degil("GMY-2024-088", "YGM DR2 tespit raporu sunum süresi (1 ay); salt bilgi")
hesap_degil("GMY-2024-094", "GMY izin belgesi düzenleme süresi (60 gün); salt bilgi")
hesap_degil("GMY-2024-095", "GK 242 itiraz süresi (15 gün); salt bilgi")
hesap_degil("GMY-2024-097", "Geçici depolamasız ihracat kapatma ve uzatma süresi (2 ay / 2 ay); salt bilgi")
hesap_degil("GMY-2024-098", "Yolcu beraberi puro muafiyet miktarı (50 adet); salt bilgi")

# 2025
hesap_degil("GMY-2025-027", "YYS/OKS nihai kullanım sonradan izin başvuru süresi (3 ay); salt bilgi")
hesap_degil("GMY-2025-032", "GK 235/1-a mahrece iade / transit talep süresi (30 gün); salt bilgi")
hesap_degil("GMY-2025-042", "Menşe şahadetnamesi sonradan ibraz süresi (6 ay); salt bilgi")
hesap_degil("GMY-2025-052", "İhracatta eksik beyan tamamlama ve ek süre (1 ay / 3 ay); salt bilgi")
hesap_degil("GMY-2025-061", "NCTS transit beyanı sunum süresi (30 gün); salt bilgi")
hesap_degil("GMY-2025-065", "Kesin dönüşle yeniden muaf taşıt ithali için geçmesi gereken süre (5 yıl); salt bilgi")
hesap_degil("GMY-2025-066", "Yolcu eşyasının gelişinden önce/sonra getirilme süresi (1 ay / 3 ay); salt bilgi")
hesap_degil("GMY-2025-068", "Tüzel kişiye posta/hızlı kargo tek ve maktu vergi eşiği ve oranı (22 Avro, %60); salt bilgi")
hesap_degil("GMY-2025-071", "Yolcu eşyası ambarı kalış süresi (3 ay); salt bilgi")
hesap_degil("GMY-2025-082", "Geçici ithalat rejimi ihlal cezası (gümrüklenmiş değerin 2 katı); salt bilgi")
hesap_degil("GMY-2025-084", "Geçici ithal taşıt/yolcu eşyası teslim ambarı kalış süresi (3 ay); salt bilgi")
hesap_degil("GMY-2025-087", "YYS yerinde izleme periyodu (5 yılda bir); salt bilgi")
hesap_degil("GMY-2025-090", "Gümrük vergileri tebliğ zamanaşımı (3 yıl); salt bilgi")
hesap_degil("GMY-2025-091", "Ek tahakkuk ödeme süresi (15 gün); salt bilgi")
hesap_degil("GMY-2025-096", "İdare kararlarına dayanak belge/bilginin yanlış verilmesi ceza katı (2 kat); salt bilgi")
hesap_degil("GMY-2025-097", "Şirket ortağı YGM asgari hisse oranı (%20); salt bilgi")

# 2026
hesap_degil("GMY-2026-026", "Uzlaşma başvuru süresi (tebliğden itibaren 15 gün); salt bilgi")
hesap_degil("GMY-2026-035", "TPÖ ve İGV uygulamasında esas alınacak tarih seçimi (tescil tarihi 05.01); tarih aritmetiği yok")
hesap_degil("GMY-2026-041", "FSMH re'sen durdurma süresi (3 iş günü); salt bilgi")
hesap_degil("GMY-2026-049", "Geri gelen eşya muafiyet süresi (3 yıl); salt bilgi")
hesap_degil("GMY-2026-069", "Ticari kiralama geçici ihracat azami süresi (3 yıl); salt bilgi")
hesap_degil("GMY-2026-074", "YYS yerinde izleme süresi (5 yılda bir); salt bilgi")
hesap_degil("GMY-2026-083", "15 yaş altı yolcu beraberi hediyelik eşya limiti (150 Avro); salt bilgi")
hesap_degil("GMY-2026-085", "İlaç/takviye edici gıda tek ve maktu vergi eşik ve oranları (1500 Avro / %30 / %60 / %20); salt bilgi")
hesap_degil("GMY-2026-092", "Gümrük müşaviri defter/belge saklama süresi (5 yıl); salt bilgi")
hesap_degil("GMY-2026-093", "Disiplin cezaları uygulama zamanaşımı (3 yıl); salt bilgi")


# =============================================================================
# TEST KOŞUCUSU
# =============================================================================
def ozet_rapor(ayrinti: bool = False):
    sys.stdout.reconfigure(encoding="utf-8")
    sayac = kos(ids=sorted(SORULAR), ayrinti=ayrinti)
    sinav_ozet: dict[str, dict[str, int]] = {}
    for qid in sorted(SORULAR):
        ex = "-".join(qid.split("-")[:2])
        d = coz(qid)["durum"]
        sinav_ozet.setdefault(ex, {"TAMAM": 0, "FARK": 0, "SIKLARDA_YOK": 0})
        sinav_ozet[ex][d] += 1
    print("\nSınav bazlı dağılım:")
    for ex, st in sorted(sinav_ozet.items()):
        tot = sum(st.values())
        print(
            f"  {ex:<10} toplam={tot:>2} | TAMAM={st['TAMAM']:>2} | "
            f"FARK={st['FARK']:>2} | SIKLARDA_YOK={st['SIKLARDA_YOK']:>2}"
        )
    return sayac


if __name__ == "__main__":
    ozet_rapor(ayrinti=("--ayrinti" in sys.argv))
