# -*- coding: utf-8 -*-
r"""Geçmiş Yıllar Vergi Hesaplama Soruları (1–112) Python Çözüm ve Doğrulama Modülü.

Kaynak: gm-kaynak/Hesaplamaçıkmış.pdf (sütun farkındalığıyla temizlenmiş 112 soru)
Kullanım:
    python calisma\hesaplama\cozumler_hesaplamacikmis.py
Her soru için s001()..s112() fonksiyonlarını çalıştırır; hesaplanan değeri,
eşleşen şıkkı, beklenen şıkkı (cevap anahtarı) ve TAMAM/FARK durumunu yazdırır.
"""
from __future__ import annotations

import math
import sys

# ==========================================================================
# SORULAR 1–28
# ==========================================================================



def s001():
    # CD taşıyıcı ortam kıymeti ile yazılım kıymeti faturada ayrı gösterilmiştir.
    cd_kiymet = 10.0
    yazilim_kiymet = 1000.0
    gv_orani = 0.10
    kdv_orani = 0.18

    gv_matrah = cd_kiymet
    gv = gv_matrah * gv_orani
    kdv_matrah = cd_kiymet + yazilim_kiymet + gv
    kdv = kdv_matrah * kdv_orani
    return round(gv + kdv, 2)


def s002():
    # Kültür fonu eksik ödenmiş; kültür fonu uzlaşma kapsamı dışındadır,
    # ancak kültür fonundan doğan eksik ÖTV ve KDV ile bunların 3 kat cezası uzlaşmaya girer.
    cif_usd = 100_000.0
    kur = 8.0
    gv_orani = 0.0
    kultur_fonu_orani = 0.03
    otv_orani = 0.05
    kdv_orani = 0.18

    cif_tl = cif_usd * kur
    eksik_kultur_fonu = cif_tl * kultur_fonu_orani
    eksik_gv = 0.0 * gv_orani  # kültür fonu gümrük kıymetine girmez ve GV %0
    eksik_otv = eksik_kultur_fonu * otv_orani
    eksik_kdv = (eksik_kultur_fonu + eksik_otv) * kdv_orani
    eksik_vergiler = eksik_gv + eksik_otv + eksik_kdv
    ceza_3kat = eksik_vergiler * 3
    uzlasma_toplam = eksik_vergiler + ceza_3kat
    return uzlasma_toplam


def s003():
    # 01.07.2021 sonradan kontrolde Nisan 2018 ithalatı 3 yıllık zamanaşımına uğramıştır.
    # Nisan 2019 ve Nisan 2020 lisans ücretleri zamanaşımı içindedir.
    # Kanun yoluna başvurmadan peşin ödemede cezaya %25 indirim (Kabahatler K. 17/6).
    lisans_2018_usd, kur_2018 = 12_000.0, 4.0  # zamanaşımı doldu (Nisan 2018 -> Nisan 2021 < 01.07.2021)
    lisans_2019_usd, kur_2019 = 10_000.0, 5.0
    lisans_2020_usd, kur_2020 = 14_000.0, 7.0
    gv_orani = 0.10
    kdv_orani = 0.18
    ceza_kati = 3
    pesin_odeme_carpan = 0.75  # %25 indirim

    _ = lisans_2018_usd * kur_2018  # zamanaşımı nedeniyle tahakkuk ettirilmez
    eksik_kiymet_tl = (lisans_2019_usd * kur_2019) + (lisans_2020_usd * kur_2020)
    eksik_gv = eksik_kiymet_tl * gv_orani
    eksik_kdv = (eksik_kiymet_tl + eksik_gv) * kdv_orani
    eksik_vergiler = eksik_gv + eksik_kdv
    ceza_brut = eksik_vergiler * ceza_kati
    ceza_indirimli = ceza_brut * pesin_odeme_carpan
    return eksik_vergiler + ceza_indirimli


def s004():
    # Gümrük kıymeti (TL), kur = 8 TL/USD
    satin_alma_komisyonu = 5_000.0  # hariç (GK 27/1-a-i, 28/1-e)
    avans = 10_000.0  # dahil (GK 24)
    mal_bedeli_cif = 20_000.0  # dahil (GK 24)
    lisans_ucreti = 1_000.0  # dahil (GK 27/1-c, satış sözleşmesi gereği)
    bedelsiz_elektronik_aksam = 10_000.0  # dahil (GK 27/1-b-i)
    arastirma_ilk_dizayn = 5_000.0  # hariç (GY 51/2)
    pazarlama_kendi_hesabina = 1_000.0  # hariç (GY 45/3)
    tekrar_satis_hakki = 5_000.0  # hariç (satıştan bağımsız; 2 Seri No.lu Tebliğ md. 9)
    kur = 8.0

    _ = (satin_alma_komisyonu, arastirma_ilk_dizayn, pazarlama_kendi_hesabina, tekrar_satis_hakki)
    kiymet_usd = avans + mal_bedeli_cif + lisans_ucreti + bedelsiz_elektronik_aksam
    return kiymet_usd * kur


def s005():
    # Gümrük kıymeti (TL), kur = 8 TL/USD
    adet = 1_000
    birim_fiyat_usd = 25.0
    exw_bedel = adet * birim_fiyat_usd  # dahil (GK 24)
    ihrac_limanina_tasima = 500.0  # dahil (GK 27/1-e)
    banka_masrafi_tl = 200.0  # hariç
    yukleme_limani_demuraj = 750.0  # dahil (GK 27/1-e, 2009/32 Genelge)
    mersin_demuraj = 600.0  # hariç (varış sonrası demuraj GK'ya girmez)
    mersin_bosaltma = 500.0  # hariç (GK 28)
    mersin_ankara_nakliye_tl = 1_000.0  # hariç (GK 28/1-a)
    ithalat_sonrasi_bakim = 1_000.0  # hariç (faturada ayrı gösterilmiş, GK 28/1-b)
    sozlesme_garanti = 500.0  # dahil (satış sözleşmesi gereği satıcıya garanti ödemesi)
    kur = 8.0

    _ = (banka_masrafi_tl, mersin_demuraj, mersin_bosaltma, mersin_ankara_nakliye_tl, ithalat_sonrasi_bakim)
    kiymet_usd = exw_bedel + ihrac_limanina_tasima + yukleme_limani_demuraj + sozlesme_garanti
    return kiymet_usd * kur


def s006():
    # Hesaplanmış kıymet yöntemi (GK 25/2-d, GY 49)
    baska_ulke_malzeme = 10_000.0
    yerli_malzeme = 8_000.0
    fabrika_sabit_masraf = 1_000.0
    uretim_ucretleri = 2_000.0
    dis_paketleme = 700.0
    satis_masraflari = 400.0
    idari_masraflar = 100.0
    ihracatci_ulke_tasima = 100.0
    yurt_disi_tasima_sigorta = 600.0
    kar_orani = 0.15
    ucretsiz_elektrik_fisi = 5_000.0  # GK 27/1-b-i, üretici maliyetine girmeden kıymete eklenir
    yurt_ici_tasima = 1_000.0  # hariç

    _ = yurt_ici_tasima
    uretici_cif_maliyet = (
        baska_ulke_malzeme
        + yerli_malzeme
        + fabrika_sabit_masraf
        + uretim_ucretleri
        + dis_paketleme
        + satis_masraflari
        + idari_masraflar
        + ihracatci_ulke_tasima
        + yurt_disi_tasima_sigorta
    )
    kar = uretici_cif_maliyet * kar_orani
    return uretici_cif_maliyet + kar + ucretsiz_elektrik_fisi


def s007():
    # 22.02 kolalı gazoz KDV matrahı (TL)
    cif_usd = 10_000.0
    pesin_usd = 2_000.0
    mal_mukabili_usd = cif_usd - pesin_usd
    kur_siparis = 8.50  # kullanılmaz; GK 30 gereği tescil kuru esas alınır
    kur_tescil = 8.0
    gv_orani = 0.096
    kkdf_orani = 0.06
    otv_orani = 0.35

    _ = kur_siparis
    gv_usd = cif_usd * gv_orani
    kkdf_usd = mal_mukabili_usd * kkdf_orani
    otv_matrah_usd = cif_usd + gv_usd + kkdf_usd
    otv_usd = otv_matrah_usd * otv_orani
    kdv_matrah_usd = otv_matrah_usd + otv_usd
    return kdv_matrah_usd * kur_tescil


def s008():
    # Aynı eşyanın satış bedeli yöntemi (GK 25/2-a): miktar düzeltmesi
    ithal_adet = 2_000
    # 2.500 adetten düşük toptan alımlarda liste birim fiyatı = 3 USD
    toptan_dusuk_miktar_birim_fiyat = 3.0
    return ithal_adet * toptan_dusuk_miktar_birim_fiyat


def s009():
    # Grup [9, 10] — Gümrük kıymeti (TL), kur = 8 TL/USD
    makine_adet = 3
    makine_cif_amsterdam = 100_000.0
    amsterdam_kapikule_navlun_sigorta = 4_500.0  # dahil (GK 27/1-e)
    kapikule_istanbul_navlun_sigorta = 500.0  # hariç (GK 28/1-a, faturada ayrı)
    satici_borcu_ustlenme = 9_000.0  # dahil (dolaylı ödeme, GK 24/3)
    ihrac_limani_demuraj = 500.0  # dahil (GK 27/1-e, 2009/32 Genelge)
    temettu = 100_000.0  # hariç (GY 45/4)
    huzur_hakki = 3_000.0  # hariç
    teslimat_oncesi_egitim = 2_000.0  # dahil (satış sözleşmesi koşulu)
    turkiye_montaj = 5_000.0  # hariç (GK 28/1-b)
    yazilim_lisans = 3_000.0  # dahil (satış sözleşmesi koşulu, GK 27/1-c)
    turkiye_liman_demuraj = 500.0  # hariç (GK 28; KDV matrahına girer)
    kur = 8.0

    _ = (kapikule_istanbul_navlun_sigorta, temettu, huzur_hakki, turkiye_montaj, turkiye_liman_demuraj)
    kiymet_usd = (
        (makine_adet * makine_cif_amsterdam)
        + amsterdam_kapikule_navlun_sigorta
        + satici_borcu_ustlenme
        + ihrac_limani_demuraj
        + teslimat_oncesi_egitim
        + yazilim_lisans
    )
    return kiymet_usd * kur


def s010():
    # Grup [9, 10] — KDV matrahı (TL), diğer vergiler ihmal edilmiştir.
    gumruk_kiymeti_tl = s009()
    kur = 8.0
    turkiye_liman_demuraj_tl = 500.0 * kur  # 2009/32 Genelge & KDVK 21/c -> dahil
    ardiye_tescil_oncesi_tl = 600.0  # KDVK 21/c -> dahil
    ardiye_tescil_sonrasi_tl = 400.0  # KDVK 21/c -> hariç
    fazla_mesai_tescil_oncesi_tl = 100.0  # KDVK 21/b-c -> dahil
    tahlil_kdv_dahil_tl = 100.0  # vergilendirilmiş -> hariç
    musavirlik_kdv_dahil_tl = 500.0  # vergilendirilmiş -> hariç

    _ = (ardiye_tescil_sonrasi_tl, tahlil_kdv_dahil_tl, musavirlik_kdv_dahil_tl)
    return (
        gumruk_kiymeti_tl
        + turkiye_liman_demuraj_tl
        + ardiye_tescil_oncesi_tl
        + fazla_mesai_tescil_oncesi_tl
    )


def s011():
    # KDVK 23/e özel matrah: Altın ziynet eşyası ithalinde külçe altın bedeli düşülür.
    agirlik_gr = 4.0
    ayar = 18.0
    has_ayar = 24.0
    cif_usd = 400.0
    has_altin_gr_usd = 50.0

    saf_altin_gr = agirlik_gr * (ayar / has_ayar)
    kulce_altin_bedeli = saf_altin_gr * has_altin_gr_usd
    return cif_usd - kulce_altin_bedeli


def s012():
    # Gümrük kıymeti (USD)
    adet = 1_000 + 1_000
    birim_fiyat_cfr = 20.0
    cfr_bedel = adet * birim_fiyat_cfr
    sigorta = 50.0  # dahil (GK 27/1-e)
    onceki_alacak_indirimi = 500.0  # önceki işlemlerden mahsup kıymetten DÜŞÜLMEZ
    pazarlama_reklam = 5_000.0  # hariç (kendi hesabına, GY 45/3)
    temettu = 1_000.0  # hariç (GY 45/4)

    _ = (onceki_alacak_indirimi, pazarlama_reklam, temettu)
    return cfr_bedel + sigorta


def s013():
    # Peşin ödeme iskontosu + KKDF -> KDV matrahı (TL)
    cif_brut_usd = 20_000.0
    pesin_usd = cif_brut_usd / 2  # 10.000 USD
    vadeli_brut_usd = cif_brut_usd / 2  # 10.000 USD
    pesin_iskonto_orani = 0.05
    kkdf_orani = 0.06
    kur = 5.0

    iskonto_usd = pesin_usd * pesin_iskonto_orani  # 500 USD, kalan kısımdan düşülür
    vadeli_net_usd = vadeli_brut_usd - iskonto_usd  # 9.500 USD
    gumruk_kiymeti_usd = pesin_usd + vadeli_net_usd  # 19.500 USD
    kkdf_usd = vadeli_net_usd * kkdf_orani  # 570 USD
    kdv_matrah_usd = gumruk_kiymeti_usd + kkdf_usd  # 20.070 USD
    return kdv_matrah_usd * kur


def s014():
    # 6402 ayakkabı KDV tutarı (TL)
    fatura_usd = 15_000.0
    navlun_sigorta_usd = 1_000.0
    cift_sayisi = 150
    igv_cift_basi_usd = 3.0
    gv_orani = 0.17
    kdv_orani = 0.08
    depolama_tescil_oncesi_usd = 100.0
    kur = 3.8

    cif_tl = (fatura_usd + navlun_sigorta_usd) * kur
    gv_tl = cif_tl * gv_orani
    igv_tl = (cift_sayisi * igv_cift_basi_usd) * kur
    depolama_tl = depolama_tescil_oncesi_usd * kur
    kdv_matrah_tl = cif_tl + gv_tl + igv_tl + depolama_tl
    return round(kdv_matrah_tl * kdv_orani, 2)


def s015():
    # BTK'nın kendi kuruluş kanunundaki muafiyet KDV, ÖTV ve GV bakımından geçersizdir.
    # Ödeme peşin (KKDF yok); kur tescil tarihindeki 3,80 TL (GK 30).
    cif_usd = 40_000.0
    kur_siparis = 3.50  # kullanılmaz
    kur_tescil = 3.80
    gv_orani = 0.10
    otv_orani = 0.37
    kdv_orani = 0.18

    _ = kur_siparis
    cif_tl = cif_usd * kur_tescil
    gv_tl = cif_tl * gv_orani
    otv_matrah_tl = cif_tl + gv_tl
    otv_tl = otv_matrah_tl * otv_orani
    kdv_matrah_tl = otv_matrah_tl + otv_tl
    return round(kdv_matrah_tl * kdv_orani, 2)


def s016():
    # Peşin ödeme iskontosu indirilir; ithalat sonrası teknik yardım dahil edilmez (GK 28/1-b).
    adet = 50
    birim_cif_eur = 200.0
    iskonto_orani = 0.05
    teknik_yardim_eur = 1_000.0  # hariç

    _ = teknik_yardim_eur
    brut_eur = adet * birim_cif_eur
    return brut_eur * (1.0 - iskonto_orani)


def s017():
    # Gümrüklenmiş değer = CIF + Gümrük Vergileri (GV + ÖTV + KDV).
    # Kültür fonu gümrük vergileri tanımında değildir, ancak ÖTV ve KDV matrahına girer.
    fatura_tl = 10_000.0
    sigorta_tl = 500.0
    navlun_tl = 800.0
    gv_orani = 0.06
    kultur_fonu_orani = 0.02
    otv_orani = 0.20
    kdv_orani = 0.18

    cif_tl = fatura_tl + sigorta_tl + navlun_tl
    gv_tl = cif_tl * gv_orani
    kultur_fonu_tl = cif_tl * kultur_fonu_orani
    otv_matrah_tl = cif_tl + gv_tl + kultur_fonu_tl
    otv_tl = otv_matrah_tl * otv_orani
    kdv_matrah_tl = otv_matrah_tl + otv_tl
    kdv_tl = kdv_matrah_tl * kdv_orani
    gumruklenmis_deger = cif_tl + gv_tl + otv_tl + kdv_tl
    return round(gumruklenmis_deger)


def s018():
    # Grup [18, 19, 20] — Beyanname tescil tarihi (10.01.2011) TCMB döviz satış kuru (GK 15, 30, 181).
    kurlar = {
        "10.01.2011": {"alis": 2.010, "satis": 2.014},
        "11.01.2011": {"alis": 2.110, "satis": 2.113},
    }
    return kurlar["10.01.2011"]["satis"]


def s019():
    # Grup [18, 19, 20] — Gümrük kıymeti (Euro)
    fob_eur = 50_000.0
    navlun_eur = 3_000.0
    sigorta_eur = 200.0
    return fob_eur + navlun_eur + sigorta_eur


def s020():
    # Grup [18, 19, 20] — KDV matrahı (Euro)
    gumruk_kiymeti_eur = s019()
    gv_orani = 0.10
    gecici_depolama_tescil_oncesi_eur = 300.0  # tescil sonrası 200 EUR hariç
    gv_eur = gumruk_kiymeti_eur * gv_orani
    return gumruk_kiymeti_eur + gv_eur + gecici_depolama_tescil_oncesi_eur


def s021():
    # Gümrüklenmiş değer = CIF + GV + Anti-damping + KDV (Damga vergisi KDV matrahına girer, gümrüklenmiş değere girmez).
    cif_tl = 1_000.0
    gv_tl = 40.0
    anti_damping_tl = 280.0
    damga_vergisi_tl = 55.0
    kdv_orani = 0.08

    kdv_matrah_tl = cif_tl + gv_tl + anti_damping_tl + damga_vergisi_tl
    kdv_tl = kdv_matrah_tl * kdv_orani
    return cif_tl + gv_tl + anti_damping_tl + kdv_tl


def s022():
    # Fransa'dan A.TR eşliğinde sanayi ürünü (II sayılı liste): GV %0, KDV %8.
    fatura_tl = 4_600.0
    yurt_disi_gider_tl = 400.0
    yurt_ici_tescil_oncesi_tl = 200.0
    yurt_ici_tescil_sonrasi_tl = 100.0  # hariç
    gv_orani_atr = 0.0  # A.TR ile AB'den sanayi ürünü
    kdv_orani = 0.08

    _ = yurt_ici_tescil_sonrasi_tl
    gumruk_kiymeti_tl = fatura_tl + yurt_disi_gider_tl
    gv_tl = gumruk_kiymeti_tl * gv_orani_atr
    kdv_matrah_tl = gumruk_kiymeti_tl + gv_tl + yurt_ici_tescil_oncesi_tl
    return kdv_matrah_tl * kdv_orani


def s023():
    # Gümrük kıymeti (USD)
    parca_sayisi = 1_000
    birim_exw_usd = 250.0
    haydarabat_mumbai_usd = 500.0  # dahil (GK 27/1-e)
    mumbai_istanbul_usd = 2_500.0  # dahil (GK 27/1-e)
    sigorta_usd = 100.0  # dahil (GK 27/1-e)
    paris_dizayn_usd = 10_000.0  # dahil (Türkiye dışında dizayn, GK 27/1-b-iv)
    istanbul_dizayn_usd = 8_000.0  # hariç (Türkiye içinde dizayn)
    pazarlama_kendi_hesabina_usd = 60_000.0  # hariç (GY 45/3)

    _ = (istanbul_dizayn_usd, pazarlama_kendi_hesabina_usd)
    return (
        (parca_sayisi * birim_exw_usd)
        + haydarabat_mumbai_usd
        + mumbai_istanbul_usd
        + sigorta_usd
        + paris_dizayn_usd
    )


def s024():
    # 2 Seri No.lu Gümrük Kıymeti Tebliği md. 11/3: yükümlü talebi ve idare onayıyla FOB üzerinden %2 royalti.
    cif_usd = 10_000.0
    sigorta_usd = 100.0
    navlun_usd = 900.0
    royalti_orani = 0.02

    fob_usd = cif_usd - sigorta_usd - navlun_usd
    royalti_usd = fob_usd * royalti_orani
    return cif_usd + royalti_usd


def s025():
    # KDV matrahı (TL), kur = 2,5 TL/USD
    cif_usd = 10_000.0
    kur = 2.5
    fazla_mesai_tescil_oncesi_tl = 1_000.0  # dahil (KDVK 21/b-c)
    musavirlik_tl = 500.0  # hariç (KDV'ye tabi yurt içi hizmet)
    depolama_toplam_tl = 500.0
    depolama_tescil_oncesi_tl = depolama_toplam_tl / 2  # 250 TL dahil, 250 TL tescil sonrası hariç

    _ = musavirlik_tl
    cif_tl = cif_usd * kur
    return cif_tl + fazla_mesai_tescil_oncesi_tl + depolama_tescil_oncesi_tl


def s026():
    # X Belediyesi genel yönetim kapsamındaki kamu idaresidir (5018 s. K. md. 3).
    # GK 234/4 uyarınca 3 kat ceza yerine GK 241/1 usulsüzlük cezası (soruda kanun metnindeki 60 TL) uygulanır.
    eksik_kiymet_tl = 10_000.0
    gv_orani = 0.10
    kdv_orani = 0.18
    ceza_241_1_tl = 60.0  # soru metni / kanun metni taban tutarı

    eksik_gv = eksik_kiymet_tl * gv_orani
    eksik_kdv = (eksik_kiymet_tl + eksik_gv) * kdv_orani
    vergiler_toplami = eksik_gv + eksik_kdv
    return (vergiler_toplami, ceza_241_1_tl)


def s027():
    # Tam beyanlı yaygın basitleştirilmiş usul (supalan): beyanname tahliyeden önce tescil edildiğinden
    # İstanbul'daki 100 TL boşaltma gideri tescil sonrası giderdir, KDV matrahına dahil edilmez.
    fob_usd = 850.0
    nakliye_usd = 100.0
    sigorta_usd = 50.0
    kur = 2.0
    gv_orani = 0.10
    kkdf_tl = 50.0
    istanbul_bosaltma_tl = 100.0  # hariç (supalanda tescil sonrası)

    _ = istanbul_bosaltma_tl
    cif_tl = (fob_usd + nakliye_usd + sigorta_usd) * kur
    gv_tl = cif_tl * gv_orani
    return cif_tl + gv_tl + kkdf_tl


def s028():
    # Gümrük kıymeti (TL), kur = 2 TL/USD
    exw_usd = 10_000.0
    turkiye_dizayn_tl = 500.0  # hariç (Türkiye'de yapılan dizayn, GK 27/1-b-iv)
    cin_ici_nakliye_usd = 500.0  # dahil (GK 27/1-e)
    uluslararasi_nakliye_usd = 1_000.0  # dahil (GK 27/1-e)
    sigorta_usd = 300.0  # dahil (GK 27/1-e)
    istanbul_ankara_nakliye_tl = 1_000.0  # hariç (GK 28/1-a)
    satin_alma_komisyonu_usd = 100.0  # hariç (GK 27/1-a-i, 28/1-e)
    turkiye_ardiye_tl = 100.0  # hariç (GK 28)
    musavirlik_tl = 500.0  # hariç
    kur = 2.0

    _ = (
        turkiye_dizayn_tl,
        istanbul_ankara_nakliye_tl,
        satin_alma_komisyonu_usd,
        turkiye_ardiye_tl,
        musavirlik_tl,
    )
    kiymet_usd = exw_usd + cin_ici_nakliye_usd + uluslararasi_nakliye_usd + sigorta_usd
    return kiymet_usd * kur


# ==========================================================================
# SORULAR 29–56
# ==========================================================================



def s029():
    """Soru 29: Kısmi muafiyet geçici ithalat sonrası serbest dolaşıma girişte ödenecek vergi."""
    # GK Md. 133 ve 134: Geçici ithalat beyannamesinin tescil tarihindeki (05/01/2013)
    # vergi oranı ve unsurları esas alınır (GV %10, KDV %10).
    # 05/05/2013'te yürürlüğe giren %20 dampinge karşı vergi ve 25/10/2013'teki %5 GV dikkate alınmaz.
    gk = 1000.0
    gv = gk * 0.10
    kdv = (gk + gv) * 0.10
    toplam_vergi = gv + kdv  # 210 TL
    # 05/01/2013 - 25/10/2013: 9 ay 20 gün -> ay kesri tam ay sayılır = 10 ay
    ay_sayisi = 10
    odenen_kismi = toplam_vergi * 0.03 * ay_sayisi  # 63 TL
    kalan_vergi = toplam_vergi - odenen_kismi
    return kalan_vergi


def s030():
    """Soru 30: KDV matrahı hesabı (AAA firması, grup 30-31)."""
    exw = 10000.0
    navlun = 1000.0
    sigorta = 100.0
    tahmil_tahliye = 500.0  # SDG beyannamesi tesciline kadar yurt içi gider
    antrepo = 200.0         # SDG beyannamesi tesciline kadar antrepo ücreti
    gv = 100.0
    otv = 200.0
    kdv_matrahi = exw + navlun + sigorta + tahmil_tahliye + antrepo + gv + otv
    return kdv_matrahi


def s031():
    """Soru 31: Gümrük kıymeti hesabı — satın alma komisyonu hariç (grup 30-31)."""
    # GK Md. 27/1-a-i: Satın alma komisyonları (500 TL) gümrük kıymetine dahil edilmez.
    # Yurt içi tahmil-tahliye, antrepo, GV ve ÖTV de gümrük kıymetine dahil edilmez (GK Md. 28).
    exw = 10000.0
    navlun = 1000.0
    sigorta = 100.0
    gumruk_kiymeti = exw + navlun + sigorta
    return gumruk_kiymeti


def s032():
    """Soru 32: Motorlu araç ticareti yapan firmanın satmak üzere binek araç ithali."""
    # ÖTVK Md. 1/1-b ve 3/b: Kayıt ve tescile tabi taşıtların motorlu araç ticareti
    # yapanlarca satmak üzere ithalinde gümrükte ÖTV doğmaz (ilk iktisapta vergi dairesine ödenir).
    cif = 100000.0
    gv = cif * 0.10
    kdv = (cif + gv) * 0.18
    return gv + kdv


def s033():
    """Soru 33: GK 167/5-a ikametgah nakli kullanılmış otomobil ithalinde toplam vergi."""
    # GK 167/5-a gereği GV'den muaf; ancak KDVK 16/1-b ve ÖTVK 7/6 gereği
    # GK 167/5-a istisna hariç tutulduğundan ÖTV ve KDV ödenir.
    gk = 20000.0
    gv = 0.0
    otv = (gk + gv) * 0.40
    kdv = (gk + gv + otv) * 0.18
    return otv + kdv


def s034():
    """Soru 34: GK 167/5-a ikametgah nakli kullanılmış otomobil — amortismanlı vergi hesabı."""
    # 2010 model araç, 2014'te ithal. Yeni alış faturası 50.000 USD (5.000 USD yurt dışı KDV hariç).
    fatura_usd = 50000.0
    kur = 2.0
    model_yili_kiymeti = fatura_usd * kur  # 100.000 TL
    # Amortisman (model yılı 2010 hariç; 2011: %20, 2012: %10, 2013: %10, 2014: %10 = %50)
    amortisman_orani = 0.20 + 0.10 + 0.10 + 0.10
    gk = model_yili_kiymeti * (1.0 - amortisman_orani)  # 50.000 TL
    # GK 167/5-a -> GV muaf, ÖTV ve KDV ödenir.
    otv = gk * 0.90
    kdv = (gk + otv) * 0.18
    return otv + kdv


def s035():
    """Soru 35: Norveç'ten dikiş makinesi ithalinde ödenecek GV (grup 35-36)."""
    # Norveç AB üyesi olmadığından A.TR dolaşım belgesi kabul edilmez (%10 GV uygulanır).
    # Satış koşulu royalti (%5) ve İtalya aktarma limanı tahliye ücreti (200 EUR) GK 27 gereği kıymete eklenir.
    # Vergilendirilmemiş ardiye (1.500 TL) yurt içi giderdir, GK'ya girmez.
    kur = 5.0
    fob_tl = 150000.0 * kur
    royalti_tl = (150000.0 * 0.05) * kur
    navlun_tl = 1500.0 * kur
    aktarma_tahliye_tl = 200.0 * kur
    sigorta_tl = 300.0
    gumruk_kiymeti = fob_tl + royalti_tl + navlun_tl + aktarma_tahliye_tl + sigorta_tl
    gv = gumruk_kiymeti * 0.10
    return gv


def s036():
    """Soru 36: Norveç'ten dikiş makinesi ithalinde KDV matrahı (grup 35-36)."""
    kur = 5.0
    gumruk_kiymeti = (150000.0 + 150000.0 * 0.05 + 1500.0 + 200.0) * kur + 300.0
    gv = gumruk_kiymeti * 0.10
    ardiye_tl = 1500.0
    kdv_matrahi = gumruk_kiymeti + gv + ardiye_tl
    return kdv_matrahi


def s037():
    """Soru 37: ÖTV III-A Cetveli — Şarap ÖTV hesabı."""
    # Şarap (22.04): AMV litre başına hesaplanır (alkol oranı ile çarpılmaz).
    sise = 1000
    litre_sise = 1.5
    birim_fiyat = 40.0
    toplam_bedel = sise * birim_fiyat
    toplam_litre = sise * litre_sise
    nispi_otv = toplam_bedel * 0.70
    amv_otv = toplam_litre * 20.0
    return max(nispi_otv, amv_otv)


def s038():
    """Soru 38: ÖTV III-A Cetveli — Alkollü Bira ÖTV hesabı."""
    # Bira (2203.00): AMV = Toplam Litre * Alkol Derecesi * AMV tutarı.
    sise = 500
    litre_sise = 0.5
    birim_fiyat = 3.0
    alkol_derecesi = 8.0
    toplam_bedel = sise * birim_fiyat
    toplam_litre = sise * litre_sise
    nispi_otv = toplam_bedel * 0.60
    amv_otv = toplam_litre * alkol_derecesi * 2.0
    return max(nispi_otv, amv_otv)


def s039():
    """Soru 39: ÖTV III-B Cetveli — Sigara ÖTV hesabı."""
    # III-B: Nispi ÖTV perakende satış fiyatı üzerinden (CIF dikkate alınmaz).
    # AMV dal (adet) başına; Maktu Vergi 20'li birim paket başına hesaplanır.
    paket = 1000
    dal_paket = 25
    psf_paket = 7.0
    toplam_psf = paket * psf_paket
    toplam_dal = paket * dal_paket
    birim_paket_20li = toplam_dal / 20.0
    nispi_otv = toplam_psf * 0.50
    amv_otv = toplam_dal * 0.20
    maktu_otv = birim_paket_20li * 0.30
    return max(nispi_otv, amv_otv) + maktu_otv


def s040():
    """Soru 40: ÖTV III-B Cetveli — İçilen Tütün ÖTV hesabı."""
    # III-B diğer tütün mamulleri: AMV gram başına; Maktu Vergi 50 gramlık birim ambalaj başına.
    paket = 100
    gram_paket = 1000.0  # 1 kg = 1.000 gram
    psf_paket = 70.0
    toplam_psf = paket * psf_paket
    toplam_gram = paket * gram_paket
    birim_paket_50g = toplam_gram / 50.0
    nispi_otv = toplam_psf * 0.60
    amv_otv = toplam_gram * 0.10
    maktu_otv = birim_paket_50g * 0.30
    return max(nispi_otv, amv_otv) + maktu_otv


def s041():
    """Soru 41: ÖTV III-A Cetveli — Viski ÖTV hesabı."""
    # Yüksek alkollü içkiler (viski): AMV içerdiği saf alkolün litresi başına hesaplanır.
    sise = 500
    litre_sise = 0.75
    birim_fiyat = 30.0
    alkol_orani = 0.40
    toplam_bedel = sise * birim_fiyat
    toplam_litre = sise * litre_sise
    saf_alkol_litre = toplam_litre * alkol_orani
    nispi_otv = toplam_bedel * 3.00
    amv_otv = saf_alkol_litre * 100.0
    return max(nispi_otv, amv_otv)


def s042():
    """Soru 42: TRT Bandrol Ücreti hesabı — Müzik Seti 8527 (grup 42-43)."""
    # Bandrol Matrahı = ÖTV hariç KDV matrahı = CIF + GV + Tescile kadar ardiye.
    cif = 100000.0
    ardiye = 5000.0
    gv = cif * 0.09
    bandrol_matrahi = cif + gv + ardiye
    bandrol = bandrol_matrahi * 0.15
    return bandrol


def s043():
    """Soru 43: ÖTV Tutarı hesabı — Müzik Seti 8527 (grup 42-43)."""
    # Hesap sırası: GV -> Bandrol -> ÖTV -> KDV.
    # ÖTV Matrahı = CIF + GV + Ardiye + Bandrol.
    cif = 100000.0
    ardiye = 5000.0
    gv = cif * 0.09
    bandrol = (cif + gv + ardiye) * 0.15
    otv_matrahi = cif + gv + ardiye + bandrol
    otv = otv_matrahi * 0.10
    return otv


def s044():
    """Soru 44: Min-Max İlave Gümrük Vergisi hesabı (5407 mensucat)."""
    # Ağırlık esaslı vergide aksi belirtilmedikçe NET ağırlık esas alınır.
    cif_usd = 10000.0
    net_kg = 4000.0
    nispi = cif_usd * 0.20
    min_igv = net_kg * 1.25
    max_igv = net_kg * 4.25
    return max(min_igv, min(nispi, max_igv))


def s045():
    """Soru 45: Min-Max Gümrük Vergisi hesabı (9101 saat)."""
    # Min-Max adet bazlı verilmiş; ağırlıklar dikkate alınmaz.
    cif_eur = 10000.0
    adet = 1000
    nispi = cif_eur * 0.045
    min_gv = adet * 0.3
    max_gv = adet * 0.8
    return max(min_gv, min(nispi, max_gv))


def s046():
    """Soru 46: Dahilde İşleme Rejimi — Telafi Edici Vergi (TEV) hesabı."""
    # GK Md. 194 ve 2006/12 Tebliği Md. 33:
    # TEV, ihracat beyannamesinin tescil tarihindeki TCMB döviz satış kuru (4,00 TL)
    # ve ithal eşyasının (kumaş) bu tarihteki GV oranı (%10) üzerinden hesaplanır. KDV alınmaz.
    kumas_cif_usd = 8000.0
    ihracat_doviz_satis_kuru = 4.00
    kumas_gv_orani_ihr_tarihi = 0.10
    tev = kumas_cif_usd * ihracat_doviz_satis_kuru * kumas_gv_orani_ihr_tarihi
    return tev


def s047():
    """Soru 47: GK 167/5-a ikametgah nakli kullanılmış otomobil — amortismanlı vergi hesabı."""
    # 2014 model (sıfır 25.000 USD), 2018 yılında ithal, kur 4 TL -> 100.000 TL.
    # Amortisman: 2014 hariç; 2015 %20 + 2016 %10 + 2017 %10 + 2018 %10 = %50 -> 50.000 TL.
    model_yili_kiymeti = 25000.0 * 4.0
    amortisman_orani = 0.20 + 0.10 + 0.10 + 0.10
    gk = model_yili_kiymeti * (1.0 - amortisman_orani)
    # GK 167/5-a -> GV muaf, ÖTV (%60) ve KDV (%18) alınır.
    otv = gk * 0.60
    kdv = (gk + otv) * 0.18
    return otv + kdv


def s048():
    """Soru 48: Anti-Damping Vergisi hesabı — Çin 5402.33 (grup 48-49)."""
    # Üretici firma belirtilmediğinden Çin 'Diğerleri' oranı (351 USD/ton) NET ağırlık (20 ton) üzerinden uygulanır.
    net_ton = 20000.0 / 1000.0
    adv_usd_ton = 351.0
    kur = 15.0
    adv_tl = net_ton * adv_usd_ton * kur
    return adv_tl


def s049():
    """Soru 49: Toplam ithalat vergileri hesabı — Çin 5402.33 (grup 48-49)."""
    kur = 15.0
    gk = 100000.0 * kur
    gv = gk * 0.04
    adv = (20000.0 / 1000.0) * 351.0 * kur
    kdv = (gk + gv + adv) * 0.08
    return gv + adv + kdv


def s050():
    """Soru 50: ÖTV III-B Cetveli — Makaron (4813.10) ithalatta ÖTV hesabı."""
    # ÖTVK Md. 3/d: İthalatta ÖTV gümrük yükümlülüğünün doğmasıyla doğar.
    # Nispi oran %0, AMV 0,05 TL/adet (maktu vergi 0).
    paket = 100
    adet_paket = 100
    toplam_adet = paket * adet_paket
    psf = paket * 20.0
    nispi_otv = psf * 0.0
    amv_otv = toplam_adet * 0.05
    return max(nispi_otv, amv_otv)


def s051():
    """Soru 51: GK 235/1-c uyarınca CE uygunluk belgesi olmadan ithalat para cezası."""
    # GK 235/1-c: Gümrüklenmiş değerin 2 katı idari para cezası.
    # Damga vergisi (100 TL) gümrük vergileri tanımında olmadığından gümrüklenmiş değere dahil edilmez.
    cif = 150000.0
    gv = 15000.0
    otv = 16000.0
    kdv = 24000.0
    gumruklenmis_deger = cif + gv + otv + kdv
    ceza = gumruklenmis_deger * 2
    return ceza


def s052():
    """Soru 52: Hariçte işleme rejimi (GK Md. 141) ithalat vergileri hesabı."""
    # İşlem görmüş ürün (takım elbise) vergileri - Geçici ihraç eşyası (kumaş) vergileri
    # (geçici ihraç eşyası için takım elbisenin serbest dolaşıma giriş tarihindeki %6 GV oranı esas alınır).
    takim_gk = 50000.0
    takim_gv = takim_gk * 0.10
    takim_kdv = (takim_gk + takim_gv) * 0.08
    takim_toplam = takim_gv + takim_kdv

    kumas_gk = 20000.0
    kumas_gv = kumas_gk * 0.06  # 15.02.2018 ithal tarihindeki oran
    kumas_kdv = (kumas_gk + kumas_gv) * 0.08
    kumas_toplam = kumas_gv + kumas_kdv

    return takim_toplam - kumas_toplam


def s053():
    """Soru 53: Tam muafiyet geçici ithal taşıt ihlali — GK 238/1-b ceza ve uzlaşma."""
    # GK 238/1-b: Gümrük vergilerinin 1/4'ü İPC.
    # Geçici İthal Edilen Kara Taşıtlarına İlişkin GGT: Taşıt gümrük gözetimine alındığı için ÖTV dahil edilmez.
    # Gümrük Uzlaşma Yönetmeliği Md. 7/8: Çıkışta tespit halinde 10.000 TL sınırı uygulanmaz, derhal sonuçlandırılır.
    gk = 100000.0
    gv = gk * 0.10
    kdv = (gk + gv) * 0.18
    ceza = (gv + kdv) / 4.0  # 7.450 TL
    assert abs(ceza - 7450.0) < 1e-6
    return "Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır"


def s054():
    """Soru 54: Gümrük kıymeti hesabı (GK Md. 27 ve 28)."""
    # Dahil: FOB (1000 USD), koruyucu ambalaj (200 USD), nakliye (250 USD), sigorta (50 USD).
    # Hariç: Türkiye'de dizayn (1000 TL), Türkiye'de çoğaltma hakkı (500 USD),
    # ithalattan sonra taşıma (1000 TL), giriş limanı ardiye (300 TL), müşavirlik ücreti (700 TL).
    kur = 5.0
    toplam_usd = 1000.0 + 200.0 + 250.0 + 50.0
    return toplam_usd * kur


def s055():
    """Soru 55: Gümrük kıymeti hesabı (GK Md. 27 ve 28)."""
    # Dahil: EXW (100.000 USD), ABD içi nakliye (300 USD), Mersin'e nakliye (900 USD), sigorta (100 USD).
    # Hariç: Satın alma temsilcisi/komisyonu (2000 USD), KKDF (30.000 TL),
    # ithalat sonrası montaj (5000 USD), antrepo ardiye (500+500 TL), fazla mesai (100 TL).
    kur = 5.0
    toplam_usd = 100000.0 + 300.0 + 900.0 + 100.0
    return toplam_usd * kur


def s056():
    """Soru 56: Gümrük kıymeti hesabı (GK Md. 27 ve 28 — modifikasyon, mühendislik, faiz, satış komisyonu)."""
    # Dahil: 10 araç bedeli (10*20.000=200.000 USD, bedelsiz sağlanan eşya GK 27/1-b-i),
    # modifikasyon (10*1.000=10.000 USD), ABD'de yapılan mühendislik (5.000 USD, GK 27/1-b-iv),
    # ihracatçının komisyoncusuna satış komisyonu (1.000 USD, GK 27/1-a-i), navlun+sigorta (5.000 USD).
    # Hariç: İthalat sonrası kiralama hizmeti ticari isim hakkı (10.000 USD, satış koşulu değil),
    # yazılı anlaşmaya dayalı cari oranı aşmayan vade faizi (%1/ay, GK 28/1-ç).
    kur = 5.0
    toplam_usd = (10 * 20000.0) + (10 * 1000.0) + 5000.0 + 1000.0 + 5000.0
    return toplam_usd * kur


# ==========================================================================
# SORULAR 57–84
# ==========================================================================



def s057():
    # EXW 1.000 EUR + Fabrika-Hamburg nakliye 100 EUR + Navlun 100 EUR + Sigorta 5 EUR
    kur = 15.0
    gumruk_kiymeti = (1000 + 100 + 100 + 5) * kur  # 18.075 TL
    # Soru dönemi 3351 s. Karar m. 2/3: tavan = 474 (%10) * 1,50 = %15
    # İRK GV %5 + İGV %20 = %25 > %15 => uygulanabilir İGV = %15 - %5 = %10
    kanun_474 = 0.10
    tavan = kanun_474 * 1.50
    irk_gv = 0.05
    igv_orani = min(0.20, tavan - irk_gv)  # 0.10
    igv = gumruk_kiymeti * igv_orani
    return round(igv, 2)


def s058():
    kur = 15.0
    gumruk_kiymeti = (1000 + 100 + 100 + 5) * kur  # 18.075 TL
    gv = 0.0  # A.TR mevcut olduğu için GV tahsil edilmez
    igv = s057()  # 1.807,50 TL
    tahmil_tahliye = 15000.0  # KDV'siz yurt içi gider (KDVK 21/c)
    # 5.000 TL + KDV acente ücreti ayrıca KDV'li olduğu için matraha girmez
    kdv_matrahi = gumruk_kiymeti + gv + igv + tahmil_tahliye  # 34.882,50 TL
    kdv = kdv_matrahi * 0.20
    return round(kdv, 2)


def s059():
    cif = 100000.0  # USD
    # YTB -> GV muaf, İGV muaf, KKDF muaf; KDV muafiyet yazısı -> KDV muaf
    # EMY YTB muafiyeti kapsamında değildir (%30)
    emy = cif * 0.30
    return round(emy, 2)


def s060():
    # CIF 50.000 USD (navlun ve sigorta CIF'e dahildir, ayrıca eklenmez)
    # 3305 Ek-8 (güncel 9903 Ek-4) -> GV ve İGV muafiyeti yok; KDV istisna yazısı var -> KDV muaf
    cif = 50000.0  # USD
    gv = cif * 0.065  # 3.250 USD
    igv = cif * 0.20  # 10.000 USD
    return round(gv + igv, 2)


def s061():
    # AB (Almanya) menşeli mısır cipsi -> T2 = 4,50 EUR / 100 kg net
    net_kg = 5500.0
    t2_oran = 4.50
    kur = 15.0
    tarim_payi_eur = (net_kg / 100.0) * t2_oran  # 247,50 EUR
    tarim_payi_tl = tarim_payi_eur * kur  # 3.712,50 TL
    return round(tarim_payi_tl, 2)


def s062():
    # Çin menşeli plastik hammadde (G. Kore'den menşe şahadetnamesi ile)
    # G. Kore STA uygulanmaz -> GV %4; anti-damping yalnız G. Kore menşeli eşyaya -> 0
    kiymet = 20000.0  # USD
    gv = kiymet * 0.04
    return round(gv, 2)


def s063():
    # TEV: İthal kumaşın ihracat beyannamesi tescil tarihindeki GV oranı (%10) ve TCMB döviz satış kuru (15 TL)
    cif_usd = 1000.0
    ihr_doviz_satis = 15.0
    ihr_tarihi_kumas_gv = 0.10
    tev = cif_usd * ihr_doviz_satis * ihr_tarihi_kumas_gv  # 1.500 TL
    # GK m. 234/5: idare tespitinden önce kendiliğinden bildirimde ceza uygulanmaz
    ceza = 0.0
    return round(tev + ceza, 2)


def s064():
    # İngiltere'den Hollanda menşeli sanayi ürünü -> TR-BK STA muafiyeti yok (GV %10 + İGV %20)
    # Gözetim: Brüt 75.000 kg * 1 USD = 75.000 USD (> 50.000 USD CIF)
    cif = 50000.0
    gozetim = 75000.0 * 1.0
    matrah = max(cif, gozetim)
    gv = matrah * 0.10  # 7.500 USD
    igv = matrah * 0.20  # 15.000 USD
    return round(gv + igv, 2)


def s065():
    # Plastik atık -> 2872 s. Çevre Kanunu m. 18: CIF * %1 (yurt dışı demuraj CIF'e girmez)
    cif = 20000.0 + 7000.0 + 3000.0  # 30.000 USD
    ckp = cif * 0.01
    return round(ckp, 2)


def s066():
    # Metal hurda -> 2872 s. Çevre Kanunu m. 18: CIF * binde 5 (%0,5)
    cif = 20000.0 + 7000.0 + 3000.0  # 30.000 USD
    ckp = cif * 0.005
    return round(ckp, 2)


def s067():
    # KDVK m. 21: CIF + tescil öncesi fazla mesai + tescile kadar depolama
    # KDV'li acente (5.000+KDV), gümrük müşaviri (1.000) ve tescil sonrası depolama (1.250) hariç
    cif_tl = 10000.0 * 5.0  # 50.000 TL
    fazla_mesai = 1000.0
    depolama_tescil_oncesi = 1250.0
    kdv_matrahi = cif_tl + fazla_mesai + depolama_tescil_oncesi
    return round(kdv_matrahi, 2)


def s068():
    # Nihai kullanım: GV (%30) ve İGV (%20) ile bunlara ait KDV teminata bağlanır
    # Peşin ödenen: (CIF + tescile kadar ardiye) * KDV (%8)
    cif_tl = 48000.0 * 10.0  # 480.000 TL
    ardiye = 20000.0
    pesin_kdv = (cif_tl + ardiye) * 0.08
    return round(pesin_kdv, 2)


def s069():
    # GY m. 54/1: Bilgisayar yazılımı içeren taşıyıcı ortamda yalnızca taşıyıcı ortam kıymeti
    tasiyici_ortam = 10.0  # USD
    return round(tasiyici_ortam, 2)


def s070():
    # GY m. 54/2-b: Ses, sinematografik ve video kayıtları hariç tutulamaz
    film = 50000.0
    cd = 100.0
    return round(film + cd, 2)


def s071():
    # GKAİR (9100 -> 4091), GK m. 31, GY m. 375/1-ç, GGT Seri No: 3 m. 4/A-2
    # İthal eşyası kıymeti + işleme maliyetleri (yurt içi/yurt dışı tüm maliyetler)
    kalemler = [
        100000.0,  # FOB deri
        10000.0,   # Navlun
        3000.0,    # Sigorta
        7000.0,    # Yurt dışı demuraj
        7000.0,    # Satın alma komisyonu
        10000.0,   # Yurt içi kulp (KDV dahil)
        5000.0,    # Yurt içi fermuar
        10000.0,   # Roma dizayn
        8000.0,    # Mersin dizayn
    ]
    return round(sum(kalemler), 2)


def s072():
    # GK m. 133: Kısmi muafiyetli geçici ithalat -> her ay için serbest dolaşımda alınacak vergilerin %3'ü
    # Gözetim (net 25.000 kg * 2 USD) = 50.000 USD * 10 TL = 500.000 TL
    matrah = max(20000.0, 25000.0 * 2.0) * 10.0  # 500.000 TL
    gv = matrah * 0.10    # 50.000 TL
    igv = matrah * 0.20   # 100.000 TL
    adv = matrah * 0.20   # 100.000 TL
    kdv = (matrah + gv + igv + adv) * 0.01  # 7.500 TL
    toplam_vergi = gv + igv + adv + kdv  # 257.500 TL
    aylik = toplam_vergi * 0.03  # 7.725 TL
    alti_ay = aylik * 6  # 46.350 TL
    return round(alti_ay, 2)


def s073():
    # GK m. 27/1-a: satış komisyonu (%10 * 50.000 = 5.000) + özel ambalaj (10.000) eklenir
    # Geç teslim sözleşme cezası (temerrüt faizi) kıymetten indirilmez
    fob = 50000.0
    navlun = 8000.0
    sigorta = 2000.0
    ozel_ambalaj = 10000.0
    satis_komisyonu = fob * 0.10  # 5.000 USD
    gvm = fob + navlun + sigorta + ozel_ambalaj + satis_komisyonu  # 75.000 USD
    # GK m. 75/1: Tarımsal mali yükler hariç lehe vergi oranı -> GV %5, EMY 800 USD/ton
    gv = gvm * 0.05  # 3.750 USD
    emy = 25.0 * 800.0  # 20.000 USD (net 25.000 kg = 25 ton)
    return round(gv + emy, 2)


def s074():
    fatura = 100000.0
    navlun = 10000.0
    sigorta = 3000.0
    yd_demuraj = 2000.0
    cif = fatura + navlun + sigorta  # 113.000 TL
    gvm = cif + yd_demuraj  # 115.000 TL
    gv = gvm * 0.10  # 11.500 TL
    kultur_fonu = gvm * 0.05  # 5.750 TL (gümrük vergisi sayılmaz)
    otv_matrahi = gvm + gv + kultur_fonu  # 132.250 TL
    otv = otv_matrahi * 0.20  # 26.450 TL
    kdv_matrahi = otv_matrahi + otv  # 158.700 TL
    kdv = kdv_matrahi * 0.01  # 1.587 TL
    # Gümrüklenmiş değer (GK m. 3/26): CIF + gümrük vergileri (GV + ÖTV + KDV)
    gumruklenmis_deger = cif + gv + otv + kdv  # 152.537 TL
    return round(gumruklenmis_deger, 2)


def s075():
    fob = 100 * 500.0  # 50.000 USD
    navlun_sigorta = 5000.0
    aksam = 4000.0
    aksam_tasima = 1000.0
    # Türkiye'de reklam (500 USD) eklenmez
    return round(fob + navlun_sigorta + aksam + aksam_tasima, 2)


def s076():
    fob = 500000.0
    navlun = 8000.0
    sigorta = 1000.0
    # Çoğaltma hakkı (10.000), ithal sonrası montaj (1.000), pazarlama (5.000) eklenmez
    return round(fob + navlun + sigorta, 2)


def s077():
    adet = 1000
    cif = adet * 5.0  # 5.000 USD
    # Satış sözleşmesi koşulu: 2 USD marka + 1 USD dağıtım/tekrar satış = 3 USD/adet
    # Çoğaltma hakkı (5.000 USD) eklenmez
    royalti = adet * (2.0 + 1.0)  # 3.000 USD
    return round(cif + royalti, 2)


def s078():
    kur = 10.0
    cif = 90000.0
    cin_malzeme = 10000.0  # GK 27/1-b-i -> GVM'ye eklenir
    # Türkiye'de alınan planlar (5.000 USD, dahili vergisi ödenmiş) -> GVM/ÖTV/KDV hariç
    satin_alma_kom = 1000.0  # GK 28/1-e GVM hariç; vergilendirilmemiş gider -> ÖTV ve KDV matrahına dahil
    # Gümrük müşaviri 1.000 TL KDV dahil -> hariç
    gvm = cif + cin_malzeme  # 100.000 USD
    gv = gvm * 0.10  # 10.000 USD
    otv_matrahi = gvm + gv + satin_alma_kom  # 111.000 USD
    otv = otv_matrahi * 0.20  # 22.200 USD
    kdv_matrahi = otv_matrahi + otv  # 133.200 USD
    kdv = kdv_matrahi * 0.10  # 13.320 USD
    toplam_vergi_tl = (gv + otv + kdv) * kur  # 455.200 TL
    return round(toplam_vergi_tl, 2)


def s079():
    noksan_kdv = 10000.0
    # GK m. 234/1-b (3 kat) + GK m. 234/3 (kendiliğinden bildirimde %10)
    ceza = noksan_kdv * 3.0 * 0.10  # 3.000 TL
    return round(ceza, 2)


def s080():
    cif = 750.0  # 10 adet toplam CIF
    # Satıcının talebiyle 3. ülkedeki patent sahibine ödenen royalti: 10 adet * 10 USD = 100 USD
    # İthal sonrası montaj teknisyeni (500 USD) ve Türkiye'de üretim/çoğaltma plan royaltisi (1.000 USD) hariç
    royalti = 10 * 10.0
    return round(cif + royalti, 2)


def s081():
    # %10 KDV dahil 55.000 EUR -> KDV'siz 50.000 EUR -> %10 diplomatik indirim -> 45.000 EUR
    kdv_siz = 55000.0 / 1.10  # 50.000 EUR
    indirimli = kdv_siz * (1.0 - 0.10)  # 45.000 EUR
    # 2020 model, 2022 ithal -> 2021 (%20) + 2022 (%10) = %30 amortisman
    amortisman = indirimli * (0.20 + 0.10)  # 13.500 EUR
    kiymet = indirimli - amortisman  # 31.500 EUR
    return round(kiymet, 2)


def s082():
    paket = 1000
    adet_per_paket = 20
    toplam_adet = paket * adet_per_paket  # 20.000 adet
    perakende_fiyat = 30.0
    nispi = (paket * perakende_fiyat) * 0.60  # 18.000 TL
    asgari_maktu = toplam_adet * 0.80  # 16.000 TL
    maktu = paket * 0.90  # 900 TL
    toplam_otv = max(nispi, asgari_maktu) + maktu  # 18.900 TL
    return round(toplam_otv, 2)


def s083():
    cif_tl = 10.0 * 10.0  # 100 TL
    nispi = cif_tl * 0.50  # 50 TL
    amv = 0.75 * 0.40 * 600.0  # 180 TL (hacim * alkol oranı * saf alkol L başına AMV)
    return round(max(nispi, amv), 2)


def s084():
    adet = 5000
    kiymet = adet * 2.0  # 10.000 EUR
    nispi_gv = kiymet * 0.045  # 450 EUR
    min_gv = adet * 0.30  # 1.500 EUR
    max_gv = adet * 0.80  # 4.000 EUR
    gv = min(max(nispi_gv, min_gv), max_gv)  # 1.500 EUR
    igv = kiymet * 0.10  # 1.000 EUR
    return round(gv + igv, 2)


# ==========================================================================
# SORULAR 85–112
# ==========================================================================



def s085():
    """Gümrük kıymeti: EXW, dahili vergi indirimi, satıcı borcu, ara nakliye,
    navlun+sigorta, satış komisyonu, ihraç demurajı, zorunlu eğitim, kumanda paneli."""
    kur = 1
    esya_bedeli = 80_000 - 1_000  # ihraç ülkesi dahili vergisi düşülür (GY 45)
    satici_borcu = 20_000  # GK 24/3-a dolaylı ödeme
    yd_ara_nakliye = 500  # GK 27/1-e
    navlun = 900  # GK 27/1-e
    sigorta = 100  # GK 27/1-e
    satis_komisyonu = 3_000  # GK 27/1-a-i
    ihrac_limani_demuraj = 500  # 2009/32 Genelge, GK 27/1-e
    egitim_gideri = 1_000  # satış sözleşmesi koşulu
    kumanda_paneli = 1_500  # GK 27/1-b-i
    # Hariç tutulanlar: montaj (5.000), TR demuraj (500), ardiye (500+500),
    # fazla mesai (500), gümrük müşaviri (1.000), yurt içi nakliye (5.000)
    gk_usd = (
        esya_bedeli
        + satici_borcu
        + yd_ara_nakliye
        + navlun
        + sigorta
        + satis_komisyonu
        + ihrac_limani_demuraj
        + egitim_gideri
        + kumanda_paneli
    )
    return gk_usd * kur


def s086():
    """Soru 85 verileriyle ithalatta KDV matrahı (diğer vergiler ihmal)."""
    kur = 1
    gk = s085()
    tr_demuraj = 500 * kur  # 2009/32 Genelge, KDVK 21/c
    tescil_oncesi_ardiye = 500  # KDVK 21/c (tescil sonrası 500 TL hariç)
    tescil_oncesi_fazla_mesai = 500  # KDVK 21/c
    # Hariç tutulanlar: ithalattan sonra montaj (5.000), tescil sonrası ardiye (500),
    # gümrük müşaviri (1.000, KDV'li), yurt içi nakliye (5.000, KDV'li)
    return gk + tr_demuraj + tescil_oncesi_ardiye + tescil_oncesi_fazla_mesai


def s087():
    """Gümrük kıymeti: EXW tıbbi cihaz, yurt dışı ara nakliye, navlun+sigorta."""
    kur = 10
    esya_bedeli = 500_000  # 5 adet toplam EXW
    yd_ara_nakliye = 2_000  # fabrikadan Şanghay limanına (GK 27/1-e)
    navlun_sigorta = 5_000  # İskenderun limanına kadar (GK 27/1-e)
    # Hariç tutulanlar: sözleşmeden bağımsız test (1.000 USD),
    # İskenderun antrepo (2.000 USD), İskenderun-Konya nakliye (5.000 TL)
    return (esya_bedeli + yd_ara_nakliye + navlun_sigorta) * kur


def s088():
    """Soru 87 verileriyle ithalatta KDV matrahı."""
    kur = 10
    gk = s087()
    bagimsiz_test = 1_000 * kur  # tescil öncesi vergilendirilmeyen gider (KDVK 21/c)
    tescil_oncesi_antrepo = (2_000 - 500) * kur  # 1.500 USD (KDVK 21/c)
    # Hariç tutulanlar: tescil sonrası antrepo (500 USD), yurt içi nakliye (5.000 TL)
    return gk + bagimsiz_test + tescil_oncesi_antrepo


def s089():
    """Kendi kendini taşımak suretiyle gelen geminin gümrük kıymeti (2008/24 Genelgesi)."""
    gemi_bedeli = 5_000_000
    akaryakit = 100_000
    liman_hizmeti = 1_000
    personel_gideri = 30_000
    # Yolculuk öncesi bakım ve servis (10.000 USD) 2008/24 Genelgesine göre hariç
    return gemi_bedeli + akaryakit + liman_hizmeti + personel_gideri


def s090():
    """Serbest bölgeden ithalatta gümrük kıymeti ve ayrı gösterilen depolama gideri (GK 161/1)."""
    serbest_bolge_satis_fiyati = 15_500
    ayri_gosterilen_depolama = 1_000  # GK 161/1 gereği düşülür
    return serbest_bolge_satis_fiyati - ayri_gosterilen_depolama


def s091():
    """Gözetim kıymetinde firmanın yaptığı vergiler dahil toplam ödeme."""
    kur = 1
    adet = 10
    fiili_cif = adet * 95 * kur  # 950 TL (yurt dışına ödenen gerçek bedel)
    gozetim_gk = adet * 100 * kur  # 1.000 TL (vergilere esas beyan edilen kıymet)
    gv = gozetim_gk * 0.10  # 100 TL
    kdv_matrahi = gozetim_gk + gv  # 1.100 TL
    kdv = kdv_matrahi * 0.20  # 220 TL
    return fiili_cif + gv + kdv


def s092():
    """Gümrük kıymeti: CIF bedel + alıcının karşıladığı üretim girdisi ve yurt dışı donanım."""
    cif_bedel = 5_000_000
    alici_girdi_payi = 30_000 / 2  # 15.000 USD (ithalatçının (Z)'ye ödediği kısım)
    kontrol_panelleri = 10_000  # Tayvan'dan alınıp bedelsiz teslim (GK 27/1-b-i)
    hindistan_donanim = 7_000  # alıcı tarafından karşılanan teknik donanım (GK 27/1-b-i)
    # Hariç tutulanlar: TR yazılım (10.000), üreticinin ödediği yazılım (8.000),
    # TR reklam/tanıtım (10.000), ithalat sonrası montaj (5.000), ithalat sonrası test (1.000)
    return cif_bedel + alici_girdi_payi + kontrol_panelleri + hindistan_donanim


def s093():
    """Motorlu araç ticareti yapan distribütörün satmak üzere 87.03 araç ithalinde toplam vergi."""
    kur = 1
    gk = 50_000 * kur
    gv = gk * 0.10  # 5.000 TL
    igv = gk * 0.10  # 5.000 TL
    otv = 0  # ÖTV II sayılı listede motorlu araç ticareti yapanların satmak üzere ithali ilk iktisap değildir
    kdv_matrahi = gk + gv + igv + otv  # 60.000 TL
    kdv = kdv_matrahi * 0.20  # 12.000 TL
    return gv + igv + otv + kdv


def s094():
    """Gümrük kıymeti: cari faiz (GK 28) ve önceki yıla ait özel indirim."""
    satis_bedeli = 100_000
    # 1.500 USD cari faiz yazılı anlaşma ve ayrı gösterimle GK 28/1-c gereği dahil edilmez
    # 10.000 USD önceki yıl satışlarına bağlı özel indirim kıymetten düşülmez (GY 45)
    return satis_bedeli


def s095():
    """Gümrük kıymeti: yeniden satıştan elde edilen net kârdan satıcıya aktarılan pay (GK 27/1-d)."""
    kur = 1
    fob = 10_000 * kur
    navlun_sigorta = 1_000 * kur
    yurt_ici_tasima = 200
    ellecleme = 500
    ambalajlama = 500
    tekrar_satis = 15_000
    toplam_gider = fob + navlun_sigorta + yurt_ici_tasima + ellecleme + ambalajlama  # 12.200
    net_kar = tekrar_satis - toplam_gider  # 2.800
    satici_hasila_payi = net_kar * 0.25  # 700 (GK 27/1-d)
    return fob + navlun_sigorta + satici_hasila_payi


def s096():
    """Gümrük kıymeti: EXW kıyafet, ara nakliye, deniz taşıması, ihracat kotası, ambalaj, lisans."""
    kur = 1
    adet = 50_000
    esya_bedeli = adet * 10  # 500.000 USD
    yd_ara_nakliye = 500
    navlun_sigorta = 5_000
    ihracat_kotasi = adet * 1  # 50.000 USD (satış koşulu)
    ozel_ambalaj = adet * 1  # 50.000 USD (GK 27/1-a-iii)
    lisans_ucreti = adet * 0.50  # 25.000 USD (GK 27/1-c)
    # Hariç: İstanbul-Ankara taşıma (2.500 TL), sevkiyat öncesi bağımsız analiz (1.000 USD),
    # laboratuvar tahlili (2.000 TL), tescil öncesi tahliye (1.000 TL), memur yolluğu (3.000 TL)
    return (
        esya_bedeli
        + yd_ara_nakliye
        + navlun_sigorta
        + ihracat_kotasi
        + ozel_ambalaj
        + lisans_ucreti
    ) * kur


def s097():
    """Soru 96 verileriyle ithalatta KDV matrahı (diğer vergiler ihmal)."""
    kur = 1
    gk = s096()
    sevkiyat_oncesi_analiz = 1_000 * kur  # tescil öncesi vergilendirilmeyen gider (KDVK 21/c)
    tescil_oncesi_tahliye = 1_000  # KDVK 21/c
    tescil_oncesi_yolluk = 3_000  # KDVK 21/c
    # Hariç: İstanbul-Ankara kara taşıması (2.500 TL, tescil sonrası),
    # Gümrük Laboratuvarı tahlil ücreti (2.000 TL, beyanname tescili sonrası)
    return gk + sevkiyat_oncesi_analiz + tescil_oncesi_tahliye + tescil_oncesi_yolluk


def s098():
    """Aynı eşyanın satış bedeli yönteminde geçerli fiyat listesine göre miktar düzeltmesi."""
    adet = 300
    # 201 adet ve üstü dilimi birim fiyatı = 65 USD
    birim_fiyat = 65
    return adet * birim_fiyat


def s099():
    """Kullanılmış araç ithalatında amortisman (2018 model, 2020 fatura, 2023 ithalat)."""
    fatura_bedeli = 10_000
    # Model yılı (2018) ile fatura yılı (2020) arası > 1 yıl olduğundan ilk yıl %20 uygulanmaz;
    # fatura yılı (2020) hariç, 2021, 2022, 2023 yılları için her yıl %10 (toplam %30) düşülür.
    amortisman_orani = 0.10 * (2023 - 2020)  # 0.30
    return fatura_bedeli * (1 - amortisman_orani)


def s100():
    """Başka gümrük idaresinde aynı aykırılık tespit edildikten sonra GK 234/3 talebi."""
    eksik_vergi = 25_000
    # Başka gümrük idaresinde son 6 ay içinde aynı aykırılık tespit edildiğinden GK 234/3
    # uygulanmaz; GK 234/1-b uyarınca vergi farkının 3 katı para cezası kesilir.
    return eksik_vergi * 3


def s101():
    """Uzlaşılan idari para cezasında peşin ödeme indirimi (GK 244/6, Uzlaşma Yön. 23)."""
    uzlasilan_ceza = 60_000
    # Uzlaşılan cezalarda 5326 s.K. peşin ödeme indirimi uygulanmaz.
    return uzlasilan_ceza


def s102():
    """Gümrük kıymeti: EXW el çantası, ara nakliye, deniz taşıması, ihraç demurajı,
    satış komisyonu, özel kılıf, lisans ücreti."""
    kur = 1
    adet = 1_000
    esya_bedeli = adet * 50  # 50.000 USD
    yd_ara_nakliye = 250
    navlun_sigorta = 500
    ihrac_demuraj = 500  # 2009/32 Genelge, GK 27/1-e
    satis_komisyonu = 500  # GK 27/1-a-i
    ozel_kilif = adet * 2  # 2.000 USD (GK 27/1-a-iii / 27/1-b-i)
    lisans_ucreti = adet * 1  # 1.000 USD (GK 27/1-c)
    # Hariç: Mersin-Ankara taşıma (250 TL), TR demuraj (600 USD),
    # laboratuvar tahlil (3.000 TL), tahliye (1.000 TL), ardiye (1.000 + 2.000 TL)
    return (
        esya_bedeli
        + yd_ara_nakliye
        + navlun_sigorta
        + ihrac_demuraj
        + satis_komisyonu
        + ozel_kilif
        + lisans_ucreti
    ) * kur


def s103():
    """Soru 102 verileriyle ithalatta KDV matrahı (diğer vergiler ihmal)."""
    kur = 1
    gk = s102()
    tr_demuraj = 600 * kur  # 2009/32 Genelge, KDVK 21/c
    tescil_oncesi_tahliye = 1_000  # KDVK 21/c
    tescil_oncesi_ardiye = 1_000  # KDVK 21/c
    # Hariç: Mersin-Ankara taşıma (250 TL), laboratuvar tahlil (3.000 TL, tescil sonrası),
    # tescil sonrası ardiye (2.000 TL)
    return gk + tr_demuraj + tescil_oncesi_tahliye + tescil_oncesi_ardiye


def s104():
    """İlişkili kişiden ithalatta yurt dışı transferler (satıcı borcu dahil, diğer ithalat/temettü hariç)."""
    cif_fatura_transferi = 1_000
    satici_borcu_transferi = 500  # GK 24/3-a dolaylı ödeme
    # Hariç: diğer eşya ithalatları (2.000 USD), temettü ödemesi (1.000 USD)
    return cif_fatura_transferi + satici_borcu_transferi


def s105():
    """CFR teslimde gümrük kıymeti (sigorta eklenir; satın alma komisyonu ve reklam hariç)."""
    cfr_bedel = 5_000 * 10  # 50.000 USD (navlun dahil, sigorta hariç)
    sigorta = 100  # GK 27/1-e
    # Hariç: satın alma komisyonu (500 USD), kendi hesabına pazarlama/reklam (1.000 USD)
    return cfr_bedel + sigorta


def s106():
    """Bedelsiz ithalatta 6 yaşından büyük aracın gümrük kıymeti (2015 model, 2024 ithalat)."""
    fatura_bedeli_avro = 30_000
    yas = 2024 - 2015  # 9 yaş > 6 yaş
    # 2025/06 Genelgesi: 6 yaşından büyük araçlarda model yılı kıymetinin %20'si esas alınır.
    assert yas > 6
    return fatura_bedeli_avro * 0.20


def s107():
    """Sonradan kontrolde royalti kıymet noksanlığı (GK 197/2 3 yıl zamanaşımı + GK 28/1-d)."""
    # İnceleme yılı: 2024
    # 31/1/2024: 10.000 USD ticari marka royaltisi -> kıymete girer, zamanaşımı içinde
    # 31/1/2022: 8.000 USD Türkiye'de çoğaltma hakkı -> GK 28/1-d gereği kıymete girmez
    # 31/1/2020: 5.000 USD telif hakkı -> 3 yıllık zamanaşımı dolmuş (31/1/2023)
    # 31/1/2018: 2.000 USD patent -> 3 yıllık zamanaşımı dolmuş (31/1/2021)
    return 10_000


def s108():
    """91.02 kol saatlerinde nispi + MIN/MAX maktu gümrük vergisi hesabı."""
    def saat_gv(adet, birim_fiyat):
        nispi = adet * birim_fiyat * 0.045
        alt_sinir = adet * 0.3
        ust_sinir = adet * 0.8
        return max(alt_sinir, min(nispi, ust_sinir))

    kalem1 = saat_gv(100, 100)  # nispi 450 > max 80 -> 80 Avro
    kalem2 = saat_gv(100, 5)  # nispi 22,5 < min 30 -> 30 Avro
    return kalem1 + kalem2


def s109():
    """33.07 tıraş köpüğü ithalatında ödenecek KDV (GK -> GV -> İGV -> ÖTV -> KDV)."""
    cif = 8_500
    royalti = 1_000  # GK 27/1-c
    koruyucu_ambalaj = 500  # GK 27/1-a-iii
    # Hariç: kendi hesabına reklam (1.000 USD), gümrük müşaviri ücreti (500 USD)
    gk = cif + royalti + koruyucu_ambalaj  # 10.000 USD
    gv = gk * 0.10  # 1.000 USD
    igv = gk * 0.25  # 2.500 USD
    otv_matrahi = gk + gv + igv  # 13.500 USD
    otv = otv_matrahi * 0.05  # 675 USD
    kdv_matrahi = otv_matrahi + otv  # 14.175 USD
    return kdv_matrahi * 0.20  # 2.835 USD


def s110():
    """Gümrük kıymeti: bedelsiz gönderilen kamyonlar + ekipman + donanım/yazılım + komisyon + navlun."""
    kamyonlar = 10 * 10_000  # 100.000 USD (GK 27/1-b-i)
    ekipman_islem = 10 * 1_000  # 10.000 USD (satıcıya ödenen bedel)
    elektronik_donanim_yazilim = 6_000  # Kanada'daki (Z)'den bedelsiz sağlanan (GK 27/1-b)
    satis_komisyonu = 1_000  # (X)'in aracısına ödenen (GK 27/1-a-i)
    navlun_sigorta = 2_500  # Kanada-Türkiye (GK 27/1-e)
    # Hariç: Türkiye ithalat limanında geç tahliye (500 USD, 2009/32 Genelge)
    return (
        kamyonlar
        + ekipman_islem
        + elektronik_donanim_yazilim
        + satis_komisyonu
        + navlun_sigorta
    )


def s111():
    """Gümrük kıymeti: CIF makineler + patent kullanım bedeli (kurulum ve bağımsız anlaşma hariç)."""
    cif_makineler = 5 * 15_000  # 75.000 USD
    patent_bedeli = 2_000  # GK 27/1-c
    # Hariç: ithalat sonrası kurulum (5 * 200 = 1.000 USD, GK 28/1-b),
    # bağımsız ayrı anlaşmayla tescilli üretim sürecine dayalı ödeme (1.000 USD, GY 56)
    return cif_makineler + patent_bedeli


def s112():
    """Gözetim uygulamasında indirime konu edilebilecek KDV tutarı (7846 sayılı CB Kararı)."""
    gercek_cif = 90_000
    gozetim_ilavesi = 10_000
    beyan_gk = gercek_cif + gozetim_ilavesi  # 100.000 TL
    toplam_gv = beyan_gk * 0.10  # 10.000 TL
    toplam_kdv = (beyan_gk + toplam_gv) * 0.20  # 22.000 TL
    # 7846 sayılı CB Kararı m.1/1 gereği tevsik edilemeyen gözetim farkı (10.000 TL) ve
    # buna isabet eden GV (1.000 TL) üzerinden ödenen KDV (2.200 TL) indirilemez.
    gozetim_gv = gozetim_ilavesi * 0.10  # 1.000 TL
    indirilemez_kdv = (gozetim_ilavesi + gozetim_gv) * 0.20  # 2.200 TL
    return toplam_kdv - indirilemez_kdv


META = {1: {'konu': 'Yazılım (CD taşıyıcı ortam) gümrük kıymeti, GV ve KDV',
     'siklar': {'a': 182.98, 'b': 181.98, 'c': 198.98, 'd': 299.98, 'e': 282.8},
     'beklenen': 'a',
     'birim': 'USD',
     'tol': 0.02,
     'veriler': ['Taşıyıcı ortam (CD) kıymeti: 10 USD',
                 'Yazılım kıymeti: 1.000 USD (faturada ayrı gösterilmiş)',
                 'Gümrük Vergisi oranı: %10, KDV oranı: %18'],
     'adimlar': ['Gümrük Yönetmeliği 54. madde uyarınca, veri/komut bedeli taşıyıcı ortam bedelinden '
                 'faturada ayrı gösterildiğinden gümrük kıymeti yalnızca taşıyıcı ortam bedeli olan 10 '
                 "USD'dir.",
                 'Gümrük Vergisi = 10 × %10 = 1 USD.',
                 'KDV matrahı (KDVK 21) = 10 (CD) + 1.000 (yazılım) + 1 (GV) = 1.011 USD.',
                 'KDV = 1.011 × %18 = 181,98 USD.',
                 'Toplam GV + KDV = 1 + 181,98 = 182,98 USD.'],
     'sonuc_metin': '182,98 USD',
     'dayanak': 'GK 27; Gümrük Yönetmeliği 54; KDVK 21',
     'guncel_kural_farki': "KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile 1 "
                           '+ 1.011×%20 = 203,20 USD olur.',
     'notlar': ''},
 2: {'konu': 'Eksik ödenen kültür fonundan doğan ÖTV, KDV, ceza ve uzlaşma tutarı',
     'siklar': {'a': 22080, 'b': 22944, 'c': 24000, 'd': 46944, 'e': 94944},
     'beklenen': 'b',
     'birim': 'TL',
     'tol': 0.5,
     'veriler': ['İthalat kıymeti (CIF): 100.000 USD, döviz kuru: 1 USD = 8 TL',
                 'GV: %0, ÖTV: %5, KDV: %18, Kültür Fonu: %3',
                 'Kültür fonu ödenmemiş; ilgili kuruma bildirim ve gümrük vergileri için ek tahakkuk/ceza '
                 'yapılmış'],
     'adimlar': ['CIF kıymet = 100.000 × 8 = 800.000 TL.',
                 "Eksik Kültür Fonu = 800.000 × %3 = 24.000 TL (kültür fonu 'gümrük vergileri' tanımına "
                 'girmediğinden uzlaşma ve GK 234 cezası kapsamı dışındadır, ancak ÖTV ve KDV matrahına '
                 'girer).',
                 'Eksik kültür fonundan doğan ÖTV = 24.000 × %5 = 1.200 TL.',
                 'Eksik kültür fonundan doğan KDV = (24.000 + 1.200) × %18 = 4.536 TL.',
                 'Eksik vergiler toplamı = 1.200 + 4.536 = 5.736 TL; GK 234/1-a uyarınca 3 kat ceza = 5.736 '
                 '× 3 = 17.208 TL.',
                 'Uzlaşmaya konu tutar = 5.736 + 17.208 = 22.944 TL.'],
     'sonuc_metin': '22.944 TL',
     'dayanak': '5846 s. FSEK 44; ÖTVK 11; KDVK 21; GK 3/8-9, 234/1-a, 244; Gümrük Uzlaşma Yönetmeliği',
     'guncel_kural_farki': "KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile "
                           'eksik KDV = 5.040 TL, eksik vergiler = 6.240 TL, 3 kat ceza = 18.720 TL ve '
                           'uzlaşma toplamı = 24.960 TL olur.',
     'notlar': ''},
 3: {'konu': 'Sonradan kontrolde lisans ücreti, zamanaşımı ve peşin ödeme indirimi',
     'siklar': {'a': 143338, 'b': 176416, 'c': 189826, 'd': 196000, 'e': 233632},
     'beklenen': 'a',
     'birim': 'TL',
     'tol': 0.5,
     'veriler': ['Sonradan kontrol tarihi: 01.07.2021; sözleşme tarihi: 02.01.2018',
                 'Beyan edilmeyen lisans ücretleri (her yıl Nisan ithalatı): 2018: 12.000 USD (kur 4 TL), '
                 '2019: 10.000 USD (kur 5 TL), 2020: 14.000 USD (kur 7 TL)',
                 'GV: %10, KDV: %18; 2 No.lu KDV beyannamesiyle KDV ödenmemiş; kanun yoluna başvurmadan '
                 'peşin ödeme yapılacak'],
     'adimlar': ['Nisan 2018 ithalatı, 01.07.2021 kontrol tarihi itibarıyla 3 yıllık tahakkuk/ceza '
                 'zamanaşımını doldurduğundan (GK 197/2, 231/2) vergi ve ceza düzenlenmez.',
                 'Zamanaşımına uğramayan eksik kıymet = (10.000 × 5) + (14.000 × 7) = 50.000 + 98.000 = '
                 '148.000 TL.',
                 'Eksik GV = 148.000 × %10 = 14.800 TL; Eksik KDV = (148.000 + 14.800) × %18 = 29.304 TL; '
                 'Toplam eksik vergi = 44.104 TL.',
                 'GK 234/1-a uyarınca 3 kat ceza = 44.104 × 3 = 132.312 TL.',
                 'Kanun yoluna başvurmadan 15 gün içinde peşin ödemede cezaya %25 indirim uygulanır (5326 s. '
                 'Kabahatler K. 17/6): 132.312 × %75 = 99.234 TL.',
                 'Toplam tahsilat = 44.104 + 99.234 = 143.338 TL.'],
     'sonuc_metin': '143.338 TL',
     'dayanak': 'GK 27/1-c, 197/2, 231, 234/1-a; 2 Seri No.lu Gümrük Kıymeti Tebliği 11/6; 5326 s. '
                'Kabahatler K. 17/6',
     'guncel_kural_farki': "KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile "
                           'KDV = 32.560 TL, eksik vergi = 47.360 TL, %25 indirimli 3 kat ceza = 106.560 TL '
                           've toplam tahsilat = 153.920 TL olur.',
     'notlar': ''},
 4: {'konu': 'Gümrük kıymeti unsurları (avans, lisans, aksam, satın alma komisyonu, ilk dizayn)',
     'siklar': {'a': 248000, 'b': 253000, 'c': 328000, 'd': 333000, 'e': 334000},
     'beklenen': 'c',
     'birim': 'TL',
     'tol': 0.5,
     'veriler': ['Satın alma komisyonu (Vietnam temsilci): 5.000 USD',
                 'Avans: 10.000 USD + sevkiyat sonrası mal bedeli (CIF İstanbul): 20.000 USD',
                 'İmalat prosesi lisans ücreti (satış sözleşmesi gereği, Çin): 1.000 USD',
                 "Hindistan'dan alınıp üreticiye bedelsiz gönderilen elektronik aksam: 10.000 USD",
                 'Araştırma ve ilk dizayn taslak gideri: 5.000 USD; kendi hesabına pazarlama: 1.000 USD; '
                 'satıştan bağımsız tekrar satış hakkı: 5.000 USD',
                 'Kur: 1 USD = 8 TL'],
     'adimlar': ['Kıymete dahil olanlar: Avans (10.000) + CIF mal bedeli (20.000) + satış koşulu lisans '
                 'ücreti (1.000, GK 27/1-c) + bedelsiz gönderilen aksam (10.000, GK 27/1-b-i) = 41.000 USD.',
                 'Hariç tutulanlar: Satın alma komisyonu (5.000, GK 27/1-a-i & 28/1-e), araştırma ve ilk '
                 'dizayn taslak gideri (5.000, GY 51/2), kendi hesabına pazarlama (1.000, GY 45/3) ve '
                 'satıştan bağımsız tekrar satış hakkı (5.000, 2 Seri No.lu Tebliğ md. 9).',
                 'Gümrük kıymeti = 41.000 × 8 = 328.000 TL.'],
     'sonuc_metin': '328.000 TL',
     'dayanak': 'GK 24, 27/1-a-b-c, 28/1-e; GY 45/3, 51/2; 2 Seri No.lu Gümrük Kıymeti Tebliği 9',
     'guncel_kural_farki': '',
     'notlar': ''},
 5: {'konu': 'EXW teslim, yükleme/boşaltma demurajları, bakım ve garanti giderlerinin gümrük kıymeti',
     'siklar': {'a': 210000, 'b': 214000, 'c': 218800, 'd': 220000, 'e': 221000},
     'beklenen': 'b',
     'birim': 'TL',
     'tol': 0.5,
     'veriler': ['Eşya bedeli (EXW Mumbai): 1.000 adet × 25 USD = 25.000 USD',
                 'Fabrika–ihraç limanı taşıma: 500 USD; yükleme limanı demurajı: 750 USD',
                 'Satış sözleşmesi uyarınca satıcıya garanti ödemesi: 500 USD',
                 'Banka masrafı: 200 TL; Mersin demurajı: 600 USD; Mersin boşaltma: 500 USD; Mersin–Ankara '
                 'nakliye: 1.000 TL; faturada ayrı ithalat sonrası bakım: 1.000 USD',
                 'Kur: 1 USD = 8 TL'],
     'adimlar': ['Kıymete dahil olanlar: EXW bedel (25.000) + ihraç limanına taşıma (500, GK 27/1-e) + '
                 'yükleme limanı demurajı (750, GK 27/1-e & 2009/32 Genelge) + satış sözleşmesi gereği '
                 'garanti ödemesi (500, GK 24) = 26.750 USD.',
                 'Hariç tutulanlar: Banka transfer masrafı (200 TL), varış limanı Mersin demurajı (600 USD, '
                 '2009/32 Genelge), Mersin boşaltma (500 USD, GK 28), yurt içi nakliye (1.000 TL, GK 28/1-a) '
                 've faturada ayrı gösterilen ithalat sonrası bakım (1.000 USD, GK 28/1-b).',
                 'Gümrük kıymeti = 26.750 × 8 = 214.000 TL.'],
     'sonuc_metin': '214.000 TL',
     'dayanak': 'GK 24, 27/1-e, 28/1-a-b; 2009/32 sayılı Genelge',
     'guncel_kural_farki': '',
     'notlar': ''},
 6: {'konu': 'Hesaplanmış kıymet yöntemi ile gümrük kıymeti',
     'siklar': {'a': 26335, 'b': 27900, 'c': 30760, 'd': 31335, 'e': 32085},
     'beklenen': 'd',
     'birim': 'USD',
     'tol': 0.5,
     'veriler': ['Başka ülkelerden malzemeler: 10.000 $, yerli malzemeler: 8.000 $, fabrika sabit '
                 'masrafları: 1.000 $, üretim ücretleri: 2.000 $',
                 'Dış paketleme: 700 $, satış masrafları: 400 $, idari masraflar: 100 $',
                 'İhracatçı ülkede taşıma: 100 $, yurt dışı taşıma ve sigorta: 600 $, CIF fiyat üzerinden '
                 '%15 kâr',
                 'İthalatçıca ücretsiz sağlanan 10.000 adet elektrik fişi: 5.000 $; yurt içi taşıma: 1.000 '
                 '$'],
     'adimlar': ['Üreticinin malzeme, üretim, genel gider ve giriş limanına kadar taşıma/sigorta toplamı = '
                 '10.000 + 8.000 + 1.000 + 2.000 + 700 + 400 + 100 + 100 + 600 = 22.900 USD.',
                 'CIF fiyat üzerinden %15 kâr = 22.900 × %15 = 3.435 USD.',
                 'İthalatçı tarafından ücretsiz sağlanan elektrik fişleri (5.000 USD, GK 27/1-b-i) '
                 'üreticinin kâr hesabına esas maliyetine girmeksizin gümrük kıymetine eklenir; yurt içi '
                 'taşıma (1.000 USD) hariçtir.',
                 'Gümrük kıymeti = 22.900 + 3.435 + 5.000 = 31.335 USD.'],
     'sonuc_metin': '31.335 USD',
     'dayanak': 'GK 25/2-d, 27/1-b-i, 27/1-e; GY 49',
     'guncel_kural_farki': '',
     'notlar': 'kaynak_cozum metninde ara toplam bir satırda sehven 22.990 yazılmış, ancak sonraki '
               'satırlarda doğru tutar olan 22.900 üzerinden 31.335 USD bulunmuştur.'},
 7: {'konu': 'Kolalı gazoz (22.02) ithalatında kısmi peşin/mal mukabili ödeme, KKDF, ÖTV ve KDV matrahı',
     'siklar': {'a': 108000, 'b': 123072, 'c': 123552, 'd': 124848, 'e': 131274},
     'beklenen': 'c',
     'birim': 'TL',
     'tol': 0.5,
     'veriler': ['CIF İzmir: 10.000 USD (2.000 USD sipariş aşamasında peşin, 8.000 USD mal mukabili)',
                 'Sipariş kuru: 8,50 TL; beyanname tescil kuru: 8 TL',
                 'GV: %9,6, KKDF: %6, ÖTV: %35 (AMV yok), KDV: %8'],
     'adimlar': ['GK 30 uyarınca beyanname tescil tarihindeki kur (8 TL) esas alınır; sipariş tarihindeki '
                 '8,50 TL kur kullanılmaz.',
                 'Gümrük Vergisi = 10.000 × %9,6 = 960 USD.',
                 'KKDF yalnızca vadeli/mal mukabili kısım üzerinden hesaplanır = 8.000 × %6 = 480 USD.',
                 'ÖTV matrahı = 10.000 + 960 + 480 = 11.440 USD; ÖTV = 11.440 × %35 = 4.004 USD.',
                 'KDV matrahı = 11.440 + 4.004 = 15.444 USD = 15.444 × 8 = 123.552 TL.'],
     'sonuc_metin': '123.552 TL',
     'dayanak': 'GK 30; KKDF Kararı (88/12944); ÖTVK 11; KDVK 21',
     'guncel_kural_farki': '',
     'notlar': 'Soruda KDV oranı %8 verilmişse de (güncel indirimli oran %10) sorulan tutar KDV matrahı '
               "olduğundan sonuç değişmez. Tek döviz kuru verildiği için KKDF'de de 8 TL kullanılmıştır."},
 8: {'konu': 'Aynı eşyanın satış bedeli yöntemi (miktar ve ticari düzey düzeltmesi)',
     'siklar': {'a': 4000, 'b': 5000, 'c': 6000, 'd': 7000, 'e': 9000},
     'beklenen': 'c',
     'birim': 'USD',
     'tol': 0.5,
     'veriler': ['İthalatçı toptancı; 2.000 adet, beyan birim fiyatı 2 USD (ilişki fiyatı etkilediği için '
                 'satış bedeli reddedilmiş)',
                 'Aynı ticari düzeyde 3.000 adet emsal satış: 2,5 USD/adet',
                 'Fiyat listesi: <2.500 adet toptan 3 USD, >=2.500 adet toptan 2,5 USD, perakende 3,5 USD'],
     'adimlar': ['İthalatçı toptancı düzeyinde ve 2.000 adet (<2.500 adet) alım yapmaktadır.',
                 'GK 25/2-a ve GY 47 uyarınca aynı eşyanın satış bedelinde miktar düzeltmesi yapılarak 2.500 '
                 'adetten düşük toptan alımlara ait 3 USD birim fiyat esas alınır.',
                 'Gümrük kıymeti = 2.000 × 3 = 6.000 USD.'],
     'sonuc_metin': '6.000 USD',
     'dayanak': 'GK 25/2-a; GY 47',
     'guncel_kural_farki': '',
     'notlar': ''},
 9: {'konu': 'Kapsamlı tekstil makinesi ithalatında gümrük kıymeti (Grup 9-10)',
     'siklar': {'a': 2552000, 'b': 2552600, 'c': 2556000, 'd': 2592000, 'e': 3376000},
     'beklenen': 'a',
     'birim': 'TL',
     'tol': 0.5,
     'veriler': ['3 makine × 100.000 USD (CIF Amsterdam) = 300.000 USD',
                 'Amsterdam–Kapıkule taşıma/sigorta: 4.500 USD (Kapıkule–İstanbul: 500 USD ayrı gösterilmiş)',
                 'Satıcının borcunu üstlenme: 9.000 USD; ihraç limanı demuraj: 500 USD',
                 'Teslimat öncesi zorunlu eğitim: 2.000 USD; satış sözleşmesi gereği yazılım lisansı: 3.000 '
                 'USD',
                 'Hariç tutulanlar: 100.000 USD temettü, 3.000 USD huzur hakkı, 5.000 USD Türkiye montajı, '
                 '500 USD Türkiye liman demurajı, antrepo ardiye/fazla mesai/tahlil/müşavirlik',
                 'Kur: 1 USD = 8 TL'],
     'adimlar': ['Gümrük kıymetine dahil unsurlar: CIF Amsterdam (300.000) + Amsterdam–Kapıkule '
                 'navlun/sigorta (4.500, GK 27/1-e) + dolaylı ödeme/borç üstlenme (9.000, GK 24/3) + ihraç '
                 'limanı demurajı (500, 2009/32 Genelge) + satış koşulu teslimat öncesi eğitim (2.000, GK '
                 '24) + satış koşulu yazılım lisansı (3.000, GK 27/1-c) = 319.000 USD.',
                 'Kapıkule–İstanbul nakliye (GK 28/1-a), temettü/huzur hakkı (GY 45/4), Türkiye montajı (GK '
                 '28/1-b), Türkiye boşaltma limanı demurajı ve yurt içi gümrük/ardiye giderleri gümrük '
                 'kıymetine dahil edilmez.',
                 'Gümrük kıymeti = 319.000 × 8 = 2.552.000 TL.'],
     'sonuc_metin': '2.552.000 TL',
     'dayanak': 'GK 24, 27/1-c-e, 28/1-a-b; GY 45/4; 2009/32 sayılı Genelge',
     'guncel_kural_farki': '',
     'notlar': ''},
 10: {'konu': 'Kapsamlı tekstil makinesi ithalatında KDV matrahı (Grup 9-10)',
      'siklar': {'a': 2556600, 'b': 2556700, 'c': 2556900, 'd': 2557100, 'e': 2557400},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Gümrük kıymeti (9. sorudan): 2.552.000 TL (diğer vergiler ihmal edilmiştir)',
                  'Türkiye boşaltma limanı demurajı: 500 USD × 8 = 4.000 TL',
                  'Antrepo ardiye: tescil tarihine kadar 600 TL, tescil sonrası 400 TL',
                  'Tescil öncesi fazla mesai: 100 TL; KDV dahil tahlil: 100 TL; KDV dahil gümrük '
                  'müşavirliği: 500 TL'],
      'adimlar': ['KDV matrahına (KDVK 21) gümrük kıymeti (2.552.000 TL) üzerine tescil tarihine kadar '
                  'yapılan ve vergilendirilmeyen giderler eklenir.',
                  'Türkiye liman demurajı (500 USD × 8 = 4.000 TL, 2009/32 Genelge) + tescil öncesi antrepo '
                  'ardiyesi (600 TL) + tescil öncesi fazla mesai (100 TL) = 4.700 TL eklenir.',
                  'Tescil sonrası ardiye (400 TL) ile KDV dahil tahsil edilen tahlil (100 TL) ve gümrük '
                  'müşavirliği (500 TL) giderleri matraha dahil edilmez.',
                  'KDV matrahı = 2.552.000 + 4.000 + 600 + 100 = 2.556.700 TL.'],
      'sonuc_metin': '2.556.700 TL',
      'dayanak': 'KDVK 21/a-b-c; 2009/32 sayılı Genelge',
      'guncel_kural_farki': '',
      'notlar': "1) kaynak_cozum metninde sehven '(600 TL + 400 TL)' yazılmışsa da toplamda yalnızca tescil "
                'öncesi 600 TL eklenerek doğru sonuç 2.556.700 TL bulunmuştur (400 TL eklenseydi 2.557.100 '
                'TL olurdu). 2) II. maddedeki Kapıkule–İstanbul 500 USD ile IX. maddedeki liman demurajı 500 '
                "USD'den yalnızca biri (4.000 TL) matraha alınmıştır; tüm şıklar bu kurguya göre "
                'oluşturulmuştur.'},
 11: {'konu': '18 ayar altın yüzük ithalatında KDV özel matrahı (külçe altın istisnası)',
      'siklar': {'a': 200, 'b': 250, 'c': 350, 'd': 400, 'e': 450},
      'beklenen': 'b',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['4 gr ağırlığında 18 ayar altın yüzük, işçilik dahil CIF: 400 USD (peşin ödeme)',
                  'Has (24 ayar) altın gram fiyatı: 50 USD; GV: %0'],
      'adimlar': ['KDVK 23/e uyarınca altından mamul ziynet eşyası ithalinde KDV matrahı, külçe (has) altın '
                  'bedeli düşüldükten sonra kalan tutardır.',
                  'Yüzüğün içerdiği has altın miktarı = 4 × (18 / 24) = 3 gram.',
                  'Külçe altın bedeli = 3 × 50 = 150 USD.',
                  'KDV matrahı = 400 − 150 = 250 USD.'],
      'sonuc_metin': '250 USD',
      'dayanak': 'KDVK 23/e (Özel Matrah Şekilleri)',
      'guncel_kural_farki': '',
      'notlar': ''},
 12: {'konu': 'CFR teslimde sigorta, önceki alacak indirimi, pazarlama ve temettü (gümrük kıymeti)',
      'siklar': {'a': 39550, 'b': 40050, 'c': 44550, 'd': 45550, 'e': 46550},
      'beklenen': 'b',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['2.000 adet spor kıyafeti (1.000 kadın + 1.000 erkek) × 20 USD (CFR) = 40.000 USD',
                  'Sigorta gideri: 50 USD',
                  'Önceki işlemlerden kalan 500 USD alacak nedeniyle satış bedelinden yapılan indirim',
                  'Kendi hesabına pazarlama/reklam: 5.000 USD; temettü ödemesi: 1.000 USD'],
      'adimlar': ['CFR satış bedeli = 2.000 × 20 = 40.000 USD (navlun dahil); sigorta (50 USD, GK 27/1-e) '
                  'eklenir.',
                  'Önceki işlemlerden kalan 500 USD alacağın mahsubu şeklinde yapılan indirim bu sevkiyata '
                  'ilişkin mutat iskonto olmadığından gümrük kıymetinden düşülmez.',
                  'Kendi hesabına pazarlama/reklam (5.000 USD, GY 45/3) ve temettü (1.000 USD, GY 45/4) '
                  'kıymete dahil edilmez.',
                  'Gümrük kıymeti = 40.000 + 50 = 40.050 USD.'],
      'sonuc_metin': '40.050 USD',
      'dayanak': 'GK 24, 27/1-e; GY 45/3-4',
      'guncel_kural_farki': '',
      'notlar': ''},
 13: {'konu': 'Kısmi peşin ödemede peşin ödeme iskontosu, KKDF ve KDV matrahı',
      'siklar': {'a': 97850, 'b': 100350, 'c': 100500, 'd': 102850, 'e': 103000},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['CIF bedel: 20.000 USD (10.000 USD peşin, 10.000 USD ithalattan 3 ay sonra vadeli)',
                  "Peşin ödenen kısmın %5'i kadar (500 USD) kalan kısımdan indirim yapılmış",
                  'KKDF: %6 (muafiyet yok); başka vergi/gider yok; kur: 1 USD = 5 TL'],
      'adimlar': ['Bu sevkiyata ilişkin peşin ödeme iskontosu (10.000 × %5 = 500 USD) gümrük kıymetinden '
                  'indirilebilir; vadeli kalan kısım = 10.000 − 500 = 9.500 USD.',
                  'Gümrük kıymeti = 10.000 + 9.500 = 19.500 USD.',
                  'KKDF yalnızca vadeli (mal mukabili) kısım üzerinden hesaplanır = 9.500 × %6 = 570 USD.',
                  'KDV matrahı = 19.500 + 570 = 20.070 USD = 20.070 × 5 = 100.350 TL.'],
      'sonuc_metin': '100.350 TL',
      'dayanak': 'GK 24; GY 45; KKDF Kararı (88/12944); KDVK 21',
      'guncel_kural_farki': '',
      'notlar': ''},
 14: {'konu': 'Ayakkabı (6402) ithalatında GV, maktu İGV, depolama ve KDV tutarı',
      'siklar': {'a': 6490.88, 'b': 4864.0, 'c': 5858.08, 'd': 6627.68},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ['150 çift ayakkabı; fatura: 15.000 USD, sigorta + navlun: 1.000 USD',
                  'GV: %17, İGV: 3 USD/çift, KDV: %8; tescile kadar depolama: 100 USD',
                  'Kur: 1 USD = 3,8 TL'],
      'adimlar': ['Gümrük kıymeti (CIF) = (15.000 + 1.000) × 3,8 = 60.800 TL.',
                  'Gümrük Vergisi = 60.800 × %17 = 10.336 TL.',
                  'İlave Gümrük Vergisi (İGV) = 150 × 3 × 3,8 = 1.710 TL.',
                  'Tescile kadar depolama gideri = 100 × 3,8 = 380 TL (KDVK 21/c).',
                  'KDV matrahı = 60.800 + 10.336 + 1.710 + 380 = 73.226 TL.',
                  'KDV = 73.226 × %8 = 5.858,08 TL.'],
      'sonuc_metin': '5.858,08 TL',
      'dayanak': 'GK 24, 27/1-e, 30; İRK / İGV Kararı; KDVK 21',
      'guncel_kural_farki': "İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK); "
                            'güncel %10 KDV ile 73.226 × %10 = 7.322,60 TL olur.',
      'notlar': ''},
 15: {'konu': 'Kuruluş kanunundaki muafiyetin geçersizliği, tescil kuru, GV, ÖTV ve KDV',
      'siklar': {'a': 0.0, 'b': 61864.0, 'c': 37976.4, 'd': 41231.52},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ["BTK, 10 adet projektör (GTİP 8528), CIF 40.000 USD, 01.01.2018'de peşin ödeme (kur 3,50 "
                  'TL)',
                  'SDGB tescil tarihi: 17.01.2018 (kur 3,80 TL)',
                  'Sadece Kuruluş Kanununda tüm vergilerden muafiyet hükmü var; GV: %10, ÖTV: %37, KDV: %18'],
      'adimlar': ['KDVK 19/1 ve ÖTVK 10/1 gereği diğer kanunlardaki (kuruluş kanunu) muafiyet hükümleri bu '
                  'vergiler bakımından geçersizdir; ödeme peşin olduğundan KKDF doğmaz.',
                  'GK 30 uyarınca beyanname tescil tarihindeki kur (3,80 TL) kullanılır: CIF = 40.000 × 3,80 '
                  '= 152.000 TL.',
                  'GV = 152.000 × %10 = 15.200 TL.',
                  'ÖTV matrahı = 152.000 + 15.200 = 167.200 TL; ÖTV = 167.200 × %37 = 61.864 TL.',
                  'KDV matrahı = 167.200 + 61.864 = 229.064 TL; KDV = 229.064 × %18 = 41.231,52 TL.'],
      'sonuc_metin': '41.231,52 TL',
      'dayanak': 'GK 30, 167; KDVK 19/1, 21; ÖTVK 10/1, 11',
      'guncel_kural_farki': "KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile "
                            '229.064 × %20 = 45.812,80 TL olur.',
      'notlar': ''},
 16: {'konu': 'Peşin ödeme iskontosu ve ithalat sonrası teknik yardım bedeli (gümrük kıymeti)',
      'siklar': {'a': 11000, 'b': 10500, 'c': 10000, 'd': 9500},
      'beklenen': 'd',
      'birim': 'EUR',
      'tol': 0.5,
      'veriler': ['50 adet elektrik süpürgesi × 200 EUR/CIF İstanbul (peşin ödeme)',
                  'Peşin ödeme iskontosu: %5',
                  'İthalattan sonra satıcıya ödenen teknik yardım bedeli: 1.000 EUR'],
      'adimlar': ['Brüt CIF bedel = 50 × 200 = 10.000 EUR.',
                  'Peşin ödeme iskontosu (%5 = 500 EUR) bu sevkiyata ilişkin olduğundan gümrük kıymetinden '
                  'indirilir: 10.000 − 500 = 9.500 EUR.',
                  'İthalattan sonra verilen teknik yardım bedeli (1.000 EUR) GK 28/1-b uyarınca gümrük '
                  'kıymetine dahil edilmez.'],
      'sonuc_metin': '9.500 EUR',
      'dayanak': 'GK 24, 28/1-b; GY 45',
      'guncel_kural_farki': '',
      'notlar': "kaynak_cozum metninde 10.000 Euro yerine sehven '1.000 Euro' yazılmış, ancak doğru sonuç "
                '9.500 Euro olarak bulunmuştur.'},
 17: {'konu': 'Kültür fonu, GV, ÖTV ve KDV içeren işlemde gümrüklenmiş değer',
      'siklar': {'a': 11978, 'b': 14419, 'c': 17055, 'd': 17280},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Fatura bedeli: 10.000 TL, sigorta: 500 TL, navlun: 800 TL',
                  'GV: %6, Kültür Fonu: %2, ÖTV: %20, KDV: %18',
                  "Virgülden sonrası 0,5'ten büyükse bir üst sayıya yuvarlanacak"],
      'adimlar': ['CIF (GVM) = 10.000 + 500 + 800 = 11.300 TL.',
                  'GV = 11.300 × %6 = 678 TL; Kültür Fonu = 11.300 × %2 = 226 TL.',
                  'ÖTV matrahı = 11.300 + 678 + 226 = 12.204 TL; ÖTV = 12.204 × %20 = 2.440,80 TL.',
                  'KDV matrahı = 12.204 + 2.440,80 = 14.644,80 TL; KDV = 14.644,80 × %18 = 2.636,064 TL.',
                  "Kültür fonu 'gümrük vergileri' tanımına girmediğinden gümrüklenmiş değere doğrudan "
                  'eklenmez: Gümrüklenmiş değer = 11.300 + 678 + 2.440,80 + 2.636,064 = 17.054,864 ≈ 17.055 '
                  'TL.'],
      'sonuc_metin': '17.055 TL',
      'dayanak': 'GK 3/8-9, 24; 5607 s. KMK 2/1-a; 5846 s. FSEK 44; ÖTVK 11; KDVK 21',
      'guncel_kural_farki': "KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV ile "
                            'KDV = 2.928,96 TL, gümrüklenmiş değer = 17.347,76 ≈ 17.348 TL olur.',
      'notlar': "kaynak_cozum metninde ÖTV matrahı satırında 11.300 TL yerine sehven '1.300 TL' yazılmış, "
                'ancak toplam doğru şekilde 12.204 TL hesaplanmıştır.'},
 18: {'konu': 'Gümrük vergilerinin hesaplanmasında uygulanacak döviz kuru (Grup 18-20)',
      'siklar': {'a': 2.01, 'b': 2.014, 'c': 2.11, 'd': 2.113},
      'beklenen': 'b',
      'birim': 'TL/EUR',
      'tol': 0.0005,
      'veriler': ['SDGB BİLGE tescil tarihi: 10.01.2011; tescil memuru onay tarihi: 11.01.2011',
                  '10.01.2011 TCMB EUR alış: 2,010, satış: 2,014',
                  '11.01.2011 TCMB EUR alış: 2,110, satış: 2,113'],
      'adimlar': ["GK 15, 30 ve 181 uyarınca ithalatta gümrük yükümlülüğü SDGB'nin tescil edildiği tarihte "
                  '(10.01.2011) başlar.',
                  'GK 30 gereği yükümlülüğün başladığı tarihte yürürlükte olan TCMB döviz satış kuru '
                  'uygulanır: 2,014.'],
      'sonuc_metin': '2,014',
      'dayanak': 'GK 15, 30, 61, 181; GY 111',
      'guncel_kural_farki': '',
      'notlar': ''},
 19: {'konu': 'FOB, navlun ve sigortadan gümrük kıymeti hesabı (Grup 18-20)',
      'siklar': {'a': 53700, 'b': 53500, 'c': 53200, 'd': 53000},
      'beklenen': 'c',
      'birim': 'EUR',
      'tol': 0.5,
      'veriler': ['FOB kıymet: 50.000 EUR, navlun: 3.000 EUR, sigorta: 200 EUR',
                  'Geçici depolama ücreti: tescile kadar 300 EUR, toplam 500 EUR'],
      'adimlar': ['Gümrük kıymeti (CIF) = FOB + Navlun + Sigorta = 50.000 + 3.000 + 200 = 53.200 EUR.',
                  "Türkiye'deki geçici depolama giderleri GK 28 gereği gümrük kıymetine dahil edilmez."],
      'sonuc_metin': '53.200 EUR',
      'dayanak': 'GK 24, 27/1-e, 28',
      'guncel_kural_farki': '',
      'notlar': ''},
 20: {'konu': 'Gümrük kıymeti, GV ve tescil öncesi geçici depolamadan KDV matrahı (Grup 18-20)',
      'siklar': {'a': 58820, 'b': 59020, 'c': 59050, 'd': 59070},
      'beklenen': 'a',
      'birim': 'EUR',
      'tol': 0.5,
      'veriler': ['Gümrük kıymeti (19. sorudan): 53.200 EUR; GV oranı: %10',
                  'Geçici depolama ücreti: tescil tarihine kadar 300 EUR, toplam 500 EUR'],
      'adimlar': ['Gümrük Vergisi = 53.200 × %10 = 5.320 EUR.',
                  'KDVK 21/c uyarınca yalnızca beyanname tescil tarihine kadar yapılan 300 EUR geçici '
                  'depolama ücreti KDV matrahına eklenir (tescil sonrası 200 EUR hariç).',
                  'KDV matrahı = 53.200 + 5.320 + 300 = 58.820 EUR.'],
      'sonuc_metin': '58.820 EUR',
      'dayanak': 'KDVK 21/a-b-c',
      'guncel_kural_farki': '',
      'notlar': 'Soruda KDV oranı %8 verilmiş olsa da (güncel indirimli oran %10) sorulan tutar KDV matrahı '
                'olduğundan sonuç değişmez.'},
 21: {'konu': 'Anti-damping ve damga vergisi bulunan ithalatta gümrüklenmiş değer',
      'siklar': {'a': 1430.0, 'b': 1485.0, 'c': 1425.6, 'd': 1480.6},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ['CIF: 1.000 TL, GV: 40 TL, Anti-damping vergisi: 280 TL',
                  'Damga vergisi: 55 TL, KDV oranı: %8'],
      'adimlar': ['KDV matrahı (KDVK 21/a-b) = 1.000 + 40 + 280 + 55 = 1.375 TL (damga vergisi KDV matrahına '
                  'girer).',
                  'KDV = 1.375 × %8 = 110 TL.',
                  "Damga vergisi 'gümrük vergileri' (GK 3/8-9) tanımında yer almadığından gümrüklenmiş "
                  'değere dahil edilmez.',
                  'Gümrüklenmiş değer = 1.000 + 40 + 280 + 110 = 1.430 TL.'],
      'sonuc_metin': '1.430 TL',
      'dayanak': 'GK 3/8-9; 5607 s. KMK 2/1-a; KDVK 21/a-b',
      'guncel_kural_farki': "İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK) "
                            've gümrük beyannamesi damga vergisi her yıl yeniden değerleme oranında artar; '
                            'güncel %10 KDV ile (55 TL damga sabit kabul edilirse) KDV = 137,50 TL ve '
                            'gümrüklenmiş değer = 1.457,50 TL olur.',
      'notlar': ''},
 22: {'konu': "Fransa'dan A.TR eşliğinde sanayi ürünü ithalatında KDV tutarı",
      'siklar': {'a': 416.0, 'b': 424.0, 'c': 428.8, 'd': 438.8},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ["Fransa'dan A.TR Dolaşım Belgesi eşliğinde 9606.21.00.00.00 plastik düğme (İRK II sayılı "
                  "liste; 8 No'lu sütun %3,7)",
                  'Fatura bedeli: 4.600 TL, yurt dışı gider: 400 TL, KDV: %8',
                  'Tescile kadar yurt içi gider: 200 TL; tescil sonrası yükleme-boşaltma: 100 TL'],
      'adimlar': ['Gümrük kıymeti = 4.600 + 400 = 5.000 TL.',
                  "AB'den A.TR Dolaşım Belgesi eşliğinde gelen II sayılı liste sanayi ürünü için Gümrük "
                  "Vergisi %0 (0 TL) uygulanır (8 No'lu sütundaki %3,7 Diğer Ülkeler oranıdır); ancak A.TR "
                  'KDV muafiyeti sağlamaz.',
                  'KDV matrahı (KDVK 21) = 5.000 + 0 + 200 (tescile kadar yurt içi gider) = 5.200 TL (tescil '
                  'sonrası 100 TL hariç).',
                  'KDV = 5.200 × %8 = 416 TL.'],
      'sonuc_metin': '416 TL',
      'dayanak': '1/95 sayılı OKK; İthalat Rejimi Kararı (II sayılı liste); KDVK 21',
      'guncel_kural_farki': "İndirimli %8 KDV oranı 10.07.2023 itibarıyla %10'a çıkarılmıştır (7346 s. CK); "
                            'güncel %10 KDV ile 5.200 × %10 = 520 TL olur.',
      'notlar': ''},
 23: {'konu': 'EXW teslim, yurt dışı/yurt içi dizayn ve pazarlama giderlerinde gümrük kıymeti',
      'siklar': {'a': 262600, 'b': 271100, 'c': 331100, 'd': 263100},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['1.000 parça × 250 USD (EXW Haydarabat) = 250.000 USD',
                  'Haydarabat–Mumbai taşıma: 500 USD; Mumbai–İstanbul taşıma: 2.500 USD; sigorta: 100 USD',
                  "Paris'te yaptırılan dizayn: 10.000 USD; İstanbul'da yaptırılan dizayn: 8.000 USD",
                  'Kendi hesabına pazarlama gideri: 60.000 USD'],
      'adimlar': ['Kıymete dahil olanlar: EXW bedel (250.000) + ihraç limanına taşıma (500) + uluslararası '
                  'navlun (2.500) + sigorta (100, GK 27/1-e) + Türkiye dışında (Paris) yaptırılan dizayn '
                  '(10.000, GK 27/1-b-iv) = 263.100 USD.',
                  'Türkiye içinde (İstanbul) yaptırılan dizayn (8.000 USD, GK 27/1-b-iv) ve kendi hesabına '
                  'pazarlama gideri (60.000 USD, GY 45/3) gümrük kıymetine dahil edilmez.'],
      'sonuc_metin': '263.100 USD',
      'dayanak': 'GK 24, 27/1-b-iv, 27/1-e; GY 45/3',
      'guncel_kural_farki': '',
      'notlar': ''},
 24: {'konu': 'Satış hasılatına bağlı royaltinin yükümlü talebiyle FOB bedel üzerinden hesaplanması',
      'siklar': {'a': 10180, 'b': 10182, 'c': 10198, 'd': 10200},
      'beklenen': 'a',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['CIF kıymet: 10.000 USD (sigorta: 100 USD, navlun: 900 USD)',
                  "Satış koşulu lisans ücreti: brüt satış hasılatının %2'si",
                  'Yükümlünün FOB bedel üzerinden %2 royalti beyan talebi gümrük idaresince kabul edilmiş'],
      'adimlar': ['FOB bedel = CIF − Navlun − Sigorta = 10.000 − 900 − 100 = 9.000 USD.',
                  '2 Seri No.lu Gümrük Kıymeti Tebliği md. 11/3 uyarınca idarece kabul edilen talep '
                  'doğrultusunda royalti = 9.000 × %2 = 180 USD.',
                  'İthal anında beyan edilecek gümrük kıymeti = 10.000 + 180 = 10.180 USD.'],
      'sonuc_metin': '10.180 USD',
      'dayanak': 'GK 27/1-c; 2 Seri No.lu Gümrük Genel Tebliği (Gümrük Kıymeti) 11/3',
      'guncel_kural_farki': '',
      'notlar': "kaynak_cozum metninde son satırda 10.000 USD yerine sehven '1000 USD' yazılmış, ancak "
                'toplam doğru olarak 10.180 USD verilmiştir.'},
 25: {'konu': 'Fazla mesai, müşavirlik ve kısmen tescil öncesi depolama gideriyle KDV matrahı',
      'siklar': {'a': 25250, 'b': 26250, 'c': 26500, 'd': 26750},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['CIF kıymet: 10.000 USD; kur: 1 USD = 2,5 TL',
                  'Beyanname tescilinden önce fazla mesai: 1.000 TL',
                  'Gümrük müşavirliği hizmet bedeli: 500 TL',
                  'Depolama faturası: 500 TL (yarısı = 250 TL tescil tarihine kadar, yarısı tescil sonrası)'],
      'adimlar': ['CIF (TL) = 10.000 × 2,5 = 25.000 TL.',
                  'KDVK 21/b-c uyarınca tescil öncesi fazla mesai (1.000 TL) ve depolama faturasının tescil '
                  'tarihine kadarki yarısı (250 TL) matraha eklenir.',
                  "Gümrük müşavirliği hizmet bedeli (500 TL, yurt içi KDV'ye tabi hizmet) ve tescil sonrası "
                  'depolama (250 TL) dahil edilmez.',
                  'KDV matrahı = 25.000 + 1.000 + 250 = 26.250 TL.'],
      'sonuc_metin': '26.250 TL',
      'dayanak': 'KDVK 21/a-b-c',
      'guncel_kural_farki': '',
      'notlar': ''},
 26: {'konu': 'Belediyenin eksik kıymet beyanında vergi farkı ve GK 234/4 kamu idaresi cezası',
      'siklar': {'a': (2800, 8400), 'b': (2800, 2800), 'c': (2980, 60), 'd': (2980, 8940)},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['2015 yılında X Belediyesi ithalatında 10.000 TL tutarındaki ödeme beyan edilmemiş',
                  'GV: %10, KDV: %18'],
      'adimlar': ['Eksik GV = 10.000 × %10 = 1.000 TL.',
                  'Eksik KDV = (10.000 + 1.000) × %18 = 1.980 TL.',
                  'Tahsil edilecek vergiler toplamı = 1.000 + 1.980 = 2.980 TL.',
                  'Belediyeler 5018 s. KMYKK kapsamında genel yönetim kapsamındaki kamu idaresi olduğundan '
                  'GK 234/4 uyarınca vergi kaybı cezası (3 kat = 8.940 TL) yerine GK 241/1 usulsüzlük cezası '
                  '(soruda kanun metnindeki taban 60 TL) uygulanır.'],
      'sonuc_metin': '2.980 TL vergiler toplamı, 60 TL ceza',
      'dayanak': 'GK 234/4, 241/1-2; 5018 s. KMYKK 3/a; KDVK 21',
      'guncel_kural_farki': "1) KDV genel oranı 10.07.2023 itibarıyla %20'dir (7346 s. CK); güncel %20 KDV "
                            'ile vergiler toplamı 1.000 + 11.000×%20 = 3.200 TL olur. 2) GK 241/1 usulsüzlük '
                            'cezası GK 241/2 gereği her yıl yeniden değerleme oranında artar (sınav '
                            "kaynaklarında 2024: 828 TL, 2025: 1.191 TL; 2026/2027'de ilgili yılın yeniden "
                            'değerlenmiş tutarı uygulanır).',
      'notlar': 'Soruda 2015 yılı verilmesine rağmen şıkta 2015 yeniden değerlenmiş tutarı yerine GK 241/1 '
                'kanun metnindeki taban tutar (60 TL) kullanılmıştır.'},
 27: {'konu': 'Tam beyanlı yaygın basitleştirilmiş usulde (supalan) boşaltma gideri ve KDV matrahı',
      'siklar': {'a': 2050, 'b': 2150, 'c': 2200, 'd': 2250, 'e': 2350},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Tam beyanlı yaygın basitleştirilmiş usul (supalan) kapsamı SDGB',
                  '850 USD FOB + 100 USD nakliye + 50 USD sigorta = 1.000 USD CIF; kur: 1 USD = 2 TL',
                  "GV: %10, KKDF: 50 TL, İstanbul'da boşaltma gideri: 100 TL"],
      'adimlar': ['Gümrük kıymeti (CIF) = (850 + 100 + 50) × 2 = 2.000 TL.',
                  'Gümrük Vergisi = 2.000 × %10 = 200 TL.',
                  'Tam beyanlı yaygın basitleştirilmiş usulde (supalan) beyanname gemi tahliyesine '
                  "başlanmadan önce tescil edildiğinden, İstanbul'daki 100 TL boşaltma gideri tescil sonrası "
                  'gider olup KDVK 21/c uyarınca KDV matrahına dahil edilmez.',
                  'KDV matrahı = 2.000 + 200 + 50 (KKDF) = 2.250 TL.'],
      'sonuc_metin': '2.250 TL',
      'dayanak': 'GK 24, 27/1-e; GY 155; KDVK 21/a-b-c',
      'guncel_kural_farki': '',
      'notlar': "Soru metninde 850 USD için 'FOB İstanbul' ifadesi kullanılmışsa da 100 USD nakliye ve 50 "
                "USD sigorta eklenerek 1.000 USD CIF'e ulaşıldığından ihraç limanı FOB bedelinin "
                'kastedildiği açıktır.'},
 28: {'konu': "EXW teslim, Türkiye'de dizayn, satın alma komisyonu ve yurt içi giderlerde gümrük kıymeti",
      'siklar': {'a': 23600, 'b': 23800, 'c': 24100, 'd': 24300},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['EXW Çin makine bedeli: 10.000 USD; Çin içi ihraç limanına nakliye: 500 USD',
                  'İhraç limanı–Türkiye nakliye: 1.000 USD; sigorta: 300 USD',
                  "Hariç tutulanlar: Türkiye'de dizayn (500 TL), İstanbul–Ankara nakliye (1.000 TL), satın "
                  'alma komisyonu (100 USD), Türkiye ardiye (100 TL), gümrük müşavirliği (500 TL)',
                  'Kur: 1 USD = 2 TL'],
      'adimlar': ['Kıymete dahil olanlar: EXW (10.000) + Çin içi taşıma (500) + uluslararası navlun (1.000) '
                  '+ sigorta (300, GK 27/1-e) = 11.800 USD.',
                  "Türkiye'de yapılan dizayn (500 TL, GK 27/1-b-iv), satın alma komisyonu (100 USD, GK "
                  '27/1-a-i & 28/1-e), ithalat sonrası nakliye (1.000 TL, GK 28/1-a), ardiye (100 TL) ve '
                  'gümrük müşavirliği (500 TL) gümrük kıymetine dahil edilmez.',
                  'Gümrük kıymeti = 11.800 × 2 = 23.600 TL.'],
      'sonuc_metin': '23.600 TL',
      'dayanak': 'GK 24, 27/1-a-b-e, 28/1-a-e',
      'guncel_kural_farki': '',
      'notlar': ''},
 29: {'konu': 'Kısmi Muafiyet Geçici İthalat Rejimi — Serbest Dolaşıma Giriş',
      'siklar': {'a': 92, 'b': 147, 'c': 292, 'd': 347},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Gümrük kıymeti: 1.000 TL',
                  'Geçici ithalat tescil tarihi: 05/01/2013 (GV %10, KDV %10)',
                  'Serbest dolaşıma giriş tarihi: 25/10/2013 (GV %5, KDV %10)',
                  "05/05/2013'te yürürlüğe giren Dampinge Karşı Vergi: %20"],
      'adimlar': ['GK Md. 134 gereği geçici ithalat beyannamesinin tescil tarihindeki (05/01/2013) oranlar '
                  '(GV %10, KDV %10) esas alınır; 05/05/2013 tarihli %20 ADV ve 25/10/2013 tarihli %5 GV '
                  'dikkate alınmaz.',
                  'GV = 1.000 × %10 = 100 TL',
                  'KDV = (1.000 + 100) × %10 = 110 TL; Toplam vergi = 210 TL',
                  'Süre (05/01/2013 – 25/10/2013): 9 ay 20 gün → ay kesri tam ay sayılır = 10 ay (GK Md. '
                  '133).',
                  'Kısmi muafiyette ödenen vergi = 210 × %3 × 10 = 63 TL',
                  'Serbest dolaşıma girişte ödenecek bakiye = 210 − 63 = 147 TL'],
      'sonuc_metin': '147 TL (b)',
      'dayanak': '4458 sayılı Gümrük Kanunu Md. 133, 134',
      'guncel_kural_farki': '',
      'notlar': ''},
 30: {'konu': 'İthalatta KDV Matrahı (Grup 30-31)',
      'siklar': {'a': 11800, 'b': 12100, 'c': 11900, 'd': 12000},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['EXW satış bedeli: 10.000 TL',
                  "TGB'ye girişe kadar navlun: 1.000 TL; Sigorta: 100 TL",
                  'SDG beyannamesi tesciline kadar yurt içi tahmil-tahliye: 500 TL',
                  'SDG beyannamesi tesciline kadar antrepo ücreti: 200 TL',
                  'Ödenen Gümrük Vergisi: 100 TL; Ödenen ÖTV: 200 TL'],
      'adimlar': ['Gümrük kıymeti (CIF) = 10.000 + 1.000 + 100 = 11.100 TL',
                  'İthalat sırasındaki vergiler (GV + ÖTV) = 100 + 200 = 300 TL',
                  'Beyanname tesciline kadar yapılan yurt içi giderler = 500 + 200 = 700 TL',
                  'KDV Matrahı = 11.100 + 300 + 700 = 12.100 TL'],
      'sonuc_metin': '12.100 TL (b)',
      'dayanak': '3065 sayılı KDVK Md. 21',
      'guncel_kural_farki': '',
      'notlar': 'Kaynak çözümün son toplama satırında +100 +200 yazımı atlanmış ancak toplam 12.100 TL doğru '
                'yazılmıştır.'},
 31: {'konu': 'Gümrük Kıymeti — Satın Alma Komisyonu Hariç (Grup 30-31)',
      'siklar': {'a': 11100, 'b': 11600, 'c': 11800, 'd': 11900},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ["Soru 30'daki verilere ek olarak satın alma komisyonu: 500 TL",
                  'EXW: 10.000 TL; Navlun: 1.000 TL; Sigorta: 100 TL',
                  'Yurt içi tahmil-tahliye (500 TL), antrepo (200 TL), GV (100 TL), ÖTV (200 TL)'],
      'adimlar': ['GK Md. 27/1-a-i gereği satın alma komisyonu (500 TL) gümrük kıymetine eklenmez.',
                  'Yurt içi giderler (tahmil-tahliye, antrepo) ve ithalat vergileri (GV, ÖTV) gümrük '
                  'kıymetine dahil edilmez (GK Md. 28).',
                  'Gümrük Kıymeti = 10.000 + 1.000 + 100 = 11.100 TL'],
      'sonuc_metin': '11.100 TL (a)',
      'dayanak': '4458 sayılı Gümrük Kanunu Md. 24, 27/1-a-i, 28',
      'guncel_kural_farki': '',
      'notlar': ''},
 32: {'konu': 'Motorlu Araç Ticareti Yapan Firmanın Binek Araç İthali — ÖTV İstisnası',
      'siklar': {'a': 28000, 'b': 29800, 'c': 123640, 'd': 133640},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['İthalatçı: Motorlu araç ticareti yapan A firması (ticari satış amaçlı)',
                  'CIF bedeli: 100.000 TL',
                  'GV: %10, KDV: %18, ÖTV: %80'],
      'adimlar': ['Kayıt ve tescile tabi binek araçların motorlu araç ticareti yapanlarca satmak üzere '
                  'ithalinde gümrükte ÖTV doğmaz (ilk iktisapta vergi dairesine ödenir).',
                  'GV = 100.000 × %10 = 10.000 TL',
                  'KDV Matrahı = 100.000 + 10.000 = 110.000 TL → KDV = 110.000 × %18 = 19.800 TL',
                  'Toplam vergi = 10.000 + 19.800 = 29.800 TL'],
      'sonuc_metin': '29.800 TL (b)',
      'dayanak': '4760 sayılı ÖTVK Md. 1/1-b, 2/1-b, 3/b; ÖTV (II) Sayılı Liste Uygulama Genel Tebliği; KDVK '
                 'Md. 21',
      'guncel_kural_farki': "Genel KDV oranı 10.07.2023 tarihli 7346 sayılı CBK ile %18'den %20'ye "
                            'çıkarılmıştır (%20 KDV ile KDV 22.000 TL, toplam 32.000 TL olur). Motorlu araç '
                            "ticareti yapanların ÖTV'siz ithal kuralı geçerlidir.",
      'notlar': ''},
 33: {'konu': 'GK 167/5-a İkametgah Nakli Kullanılmış Otomobil İthali',
      'siklar': {'a': 0, 'b': 11600, 'c': 13040, 'd': 13600},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Vergiye esas gümrük kıymeti: 20.000 TL',
                  'GK Md. 167/5-a kapsamında ikametgah nakli ile kullanılmış otomobil ithali',
                  'GV: %10, KDV: %18, ÖTV: %40'],
      'adimlar': ['GK Md. 167/5-a gereği araç Gümrük Vergisinden muaftır (GV = 0 TL).',
                  'KDVK Md. 16/1-b ve ÖTVK Md. 7/6 gereği GK 167/5-a istisna kapsamı dışında tutulduğundan '
                  'ÖTV ve KDV tahsil edilir.',
                  'ÖTV = 20.000 × %40 = 8.000 TL',
                  'KDV Matrahı = 20.000 + 8.000 = 28.000 TL → KDV = 28.000 × %18 = 5.040 TL',
                  'Toplam vergi = 8.000 + 5.040 = 13.040 TL'],
      'sonuc_metin': '13.040 TL (c)',
      'dayanak': '4458 sayılı GK Md. 167/5-a; 3065 sayılı KDVK Md. 16/1-b; 4760 sayılı ÖTVK Md. 7/6',
      'guncel_kural_farki': "Genel KDV oranı %18'den %20'ye yükselmiştir (2023/7346 CBK); binek araç ÖTV "
                            'dilimleri de güncellenmiştir. İkametgah naklinde GV muafiyeti ve ÖTV+KDV '
                            'yükümlülüğü kuralı değişmemiştir.',
      'notlar': ''},
 34: {'konu': 'GK 167/5-a İkametgah Nakli Otomobil — Amortisman İndirimi ve Vergi Hesabı',
      'siklar': {'a': 59000, 'b': 62100, 'c': 73310, 'd': 124200},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['2010 model araç, 2014 yılında ithal ediliyor (GK 167/5-a)',
                  'Yeni alış faturası: 50.000 USD araç bedeli + 5.000 USD yurt dışı KDV',
                  'Kur: 1 USD = 2 TL; GV %10, KDV %18, ÖTV %90'],
      'adimlar': ['Yurt dışında ödenen 5.000 USD KDV gümrük kıymetine dahil edilmez; model yılı kıymeti = '
                  '50.000 × 2 = 100.000 TL.',
                  'Amortisman (2025/06 Genelge: model yılı hariç ilk yıl %20, müteakip yıllar %10, 6 yaşa '
                  'kadar): 2011 (%20) + 2012 (%10) + 2013 (%10) + 2014 (%10) = %50.',
                  'Gümrük kıymeti = 100.000 × (1 − 0,50) = 50.000 TL',
                  'GK 167/5-a gereği GV muaf; ÖTV = 50.000 × %90 = 45.000 TL',
                  'KDV = (50.000 + 45.000) × %18 = 17.100 TL',
                  'Toplam vergi = 45.000 + 17.100 = 62.100 TL'],
      'sonuc_metin': '62.100 TL (b)',
      'dayanak': '4458 sayılı GK Md. 167/5-a; 2025/06 sayılı Genelge; KDVK Md. 16/1-b; ÖTVK Md. 7/6',
      'guncel_kural_farki': 'Genel KDV oranı %18→%20 olmuştur (2023/7346 CBK; %20 ile KDV 19.000 TL, toplam '
                            '64.000 TL). Amortisman indirimi yöntemi (%20 ilk yıl, %10 sonraki yıllar, 6 '
                            'yaştan eski %20 kalıntı değer) 2025/06 sayılı Genelge ile halen geçerlidir.',
      'notlar': ''},
 35: {'konu': "Norveç'ten İthalat — A.TR Geçersizliği, Royalti ve Aktarma Tahliyesi (Grup 35-36)",
      'siklar': {'a': 0, 'b': 75880, 'c': 79530, 'd': 79630},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Satıcı: Norveç (EFTA üyesi, AB üyesi değil) — A.TR ibraz edilmiş',
                  'FOB: 150.000 EUR; Kur: 1 EUR = 5 TL',
                  "Satış koşulu royalti (Türkiye'deki tasarımcıya): FOB'un %5'i = 7.500 EUR",
                  'Navlun: 1.500 EUR; İtalya aktarma limanı tahliye ücreti: 200 EUR',
                  'Sigorta: 300 TL; Tescile kadar vergilendirilmemiş ardiye: 1.500 TL',
                  'GV: %10, KDV: %18'],
      'adimlar': ['Norveç AB Gümrük Birliği üyesi olmadığından A.TR dolaşım belgesi kabul edilmez ve %10 GV '
                  'uygulanır.',
                  "GK Md. 27/1-c gereği satış koşulu olan %5 royalti (Türkiye'deki hak sahibine ödense bile) "
                  've GK Md. 27/1-e gereği aktarma limanı tahliye gideri (200 EUR) kıymete eklenir.',
                  'Gümrük Kıymeti = (150.000 + 7.500 + 1.500 + 200) × 5 + 300 = 796.300 TL (ardiye yurt içi '
                  'gider olduğundan hariç).',
                  'Gümrük Vergisi = 796.300 × %10 = 79.630 TL'],
      'sonuc_metin': '79.630 TL (d)',
      'dayanak': '4458 sayılı GK Md. 27/1-c, 27/1-e; 1/95 sayılı OKK (A.TR yalnız AB ülkeleriyle geçerlidir)',
      'guncel_kural_farki': '',
      'notlar': ''},
 36: {'konu': "Norveç'ten İthalat — KDV Matrahı (Grup 35-36)",
      'siklar': {'a': 797800, 'b': 877430, 'c': 836180, 'd': 876330},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Soru 35 verileri: Gümrük Kıymeti = 796.300 TL, GV = 79.630 TL',
                  'Tescile kadar vergilendirilmemiş ardiye gideri: 1.500 TL'],
      'adimlar': ['KDVK Md. 21 gereği beyanname tesciline kadar vergilendirilmemiş yurt içi ardiye gideri '
                  '(1.500 TL) ve ödenen GV (79.630 TL) KDV matrahına eklenir.',
                  'KDV Matrahı = 796.300 + 79.630 + 1.500 = 877.430 TL'],
      'sonuc_metin': '877.430 TL (b)',
      'dayanak': '3065 sayılı KDVK Md. 21',
      'guncel_kural_farki': '',
      'notlar': ''},
 37: {'konu': 'ÖTV (III) Sayılı Liste (A) Cetveli — Şarap',
      'siklar': {'a': 28000, 'b': 30000, 'c': 6000, 'd': 42000},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['1.000 şişe × 1,5 L = 1.500 litre şarap',
                  'Birim fiyat: 40 TL → Toplam bedel: 40.000 TL',
                  'Nispi ÖTV: %70; Asgari Maktu Vergi (AMV): 20 TL/L; Alkol oranı: %20'],
      'adimlar': ['Nispi ÖTV = 40.000 × %70 = 28.000 TL',
                  'ÖTVK Md. 11/2-a gereği şarapta (22.04) AMV her bir litre üzerinden hesaplanır (alkol '
                  'oranı çarpılmaz): 1.500 × 20 = 30.000 TL',
                  'Ödenecek ÖTV = max(28.000, 30.000) = 30.000 TL'],
      'sonuc_metin': '30.000 TL (b)',
      'dayanak': '4760 sayılı ÖTVK Md. 11/2-a, 12/2-c ve (III) Sayılı Liste (A) Cetveli',
      'guncel_kural_farki': 'Günümüzde (III-A) cetvelinde şarapta nispi ÖTV oranı %0 olarak uygulanmakta '
                            'olup fiilen yalnızca litre başına güncel AMV tutarı (6 ayda bir Yİ-ÜFE ile '
                            'güncellenir) tahsil edilmektedir; kanuni max(Nispi, AMV) ve litre esası '
                            'aynıdır.',
      'notlar': ''},
 38: {'konu': 'ÖTV (III) Sayılı Liste (A) Cetveli — Alkollü Bira',
      'siklar': {'a': 900, 'b': 4000, 'c': 8000, 'd': 1000},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['500 şişe × 0,5 L = 250 litre alkollü bira',
                  'Birim fiyat: 3 TL → Toplam bedel: 1.500 TL',
                  'Nispi ÖTV: %60; AMV: 2 TL (litredeki her bir alkol derecesi başına); Alkol derecesi: %8 '
                  '(8 derece)'],
      'adimlar': ['Nispi ÖTV = 1.500 × %60 = 900 TL',
                  'ÖTVK Md. 11/2-a gereği birada (2203.00) AMV = Litre × Derece × AMV tutarı = 250 × 8 × 2 = '
                  '4.000 TL',
                  'Ödenecek ÖTV = max(900, 4.000) = 4.000 TL'],
      'sonuc_metin': '4.000 TL (b)',
      'dayanak': '4760 sayılı ÖTVK Md. 11/2-a ve (III) Sayılı Liste (A) Cetveli',
      'guncel_kural_farki': 'Hesaplama formülü aynıdır; güncel nispi oran (%63) ve AMV tutarı (6 ayda bir '
                            'Yİ-ÜFE ile güncellenir) değişmiştir.',
      'notlar': ''},
 39: {'konu': 'ÖTV (III) Sayılı Liste (B) Cetveli — Sigara',
      'siklar': {'a': 3500, 'b': 5000, 'c': 5375, 'd': 5300},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['1.000 paket × 25 dal = 25.000 dal sigara',
                  'CIF: 3.000 TL (dikkate alınmaz); Perakende satış fiyatı: 7 TL/paket → 7.000 TL',
                  "Nispi ÖTV: %50; AMV: 0,20 TL/dal; Maktu Vergi: 0,30 TL (20'li birim paket başına)"],
      'adimlar': ['Nispi ÖTV (perakende satış fiyatı üzerinden) = 7.000 × %50 = 3.500 TL',
                  'AMV = 25.000 dal × 0,20 TL = 5.000 TL',
                  "20'li birim paket sayısı = 25.000 / 20 = 1.250 paket → Maktu Vergi = 1.250 × 0,30 = 375 "
                  'TL',
                  'Toplam ÖTV = max(3.500, 5.000) + 375 = 5.375 TL'],
      'sonuc_metin': '5.375 TL (c)',
      'dayanak': '4760 sayılı ÖTVK Md. 11/2-b, 11/3, 12/5 ve (III) Sayılı Liste (B) Cetveli',
      'guncel_kural_farki': "Hesaplama yöntemi [max(Nispi, AMV) + 20'li paket esaslı Maktu Vergi] aynıdır; "
                            'güncel nispi oran, AMV ve maktu tutarlar CBK ve Yİ-ÜFE ile güncellenmiştir.',
      'notlar': ''},
 40: {'konu': 'ÖTV (III) Sayılı Liste (B) Cetveli — İçilen Tütün',
      'siklar': {'a': 4200, 'b': 10000, 'c': 10600, 'd': 10030},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['100 paket × 1 kg = 100.000 gram içilen tütün',
                  'CIF: 3.000 TL (dikkate alınmaz); Perakende satış fiyatı: 70 TL/paket → 7.000 TL',
                  'Nispi ÖTV: %60; AMV: 0,10 TL/gram; Maktu Vergi: 0,30 TL (50 g birim ambalaj başına)'],
      'adimlar': ['Nispi ÖTV = 7.000 × %60 = 4.200 TL',
                  'AMV = 100.000 gram × 0,10 TL = 10.000 TL',
                  '50 gramlık birim ambalaj sayısı = 100.000 / 50 = 2.000 paket → Maktu Vergi = 2.000 × 0,30 '
                  '= 600 TL',
                  'Toplam ÖTV = max(4.200, 10.000) + 600 = 10.600 TL'],
      'sonuc_metin': '10.600 TL (c)',
      'dayanak': '4760 sayılı ÖTVK Md. 11/2-b, 11/3, 12/5 ve (III) Sayılı Liste (B) Cetveli',
      'guncel_kural_farki': 'Hesaplama yöntemi [max(Nispi, AMV) + 50 g birim ambalaj esaslı Maktu Vergi] '
                            'aynıdır; güncel oran ve maktu tutarlar değişmiştir.',
      'notlar': ''},
 41: {'konu': 'ÖTV (III) Sayılı Liste (A) Cetveli — Viski',
      'siklar': {'a': 45000, 'b': 15000, 'c': 20000, 'd': 35000},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['500 şişe × 0,75 L = 375 litre viski',
                  'Birim fiyat: 30 TL → Toplam bedel: 15.000 TL',
                  'Nispi ÖTV: %300; AMV: 100 TL (içerdiği saf alkolün litresi başına); Alkol oranı: %40'],
      'adimlar': ['Nispi ÖTV = 15.000 × %300 = 45.000 TL',
                  'İçerdiği saf alkol miktarı = 375 L × %40 = 150 L → AMV = 150 × 100 = 15.000 TL',
                  'Ödenecek ÖTV = max(45.000, 15.000) = 45.000 TL'],
      'sonuc_metin': '45.000 TL (a)',
      'dayanak': '4760 sayılı ÖTVK Md. 11/2-a ve (III) Sayılı Liste (A) Cetveli',
      'guncel_kural_farki': 'Günümüzde yüksek alkollü içkilerde (viski vb.) nispi ÖTV oranı %0 uygulanmakta '
                            'olup fiilen yalnızca içerdiği saf alkol litresi başına güncel AMV tutarı '
                            'alınmaktadır; kanuni max(Nispi, AMV) ve saf alkol formülü aynıdır.',
      'notlar': "Kaynak çözümde '40 * 100 TL * 375 LT = 15.000' yazım hatası bulunmakta olup doğrusu 0,40 × "
                "100 × 375 = 15.000 TL'dir."},
 42: {'konu': 'TRT Bandrol Ücreti Hesabı — Müzik Seti 8527 (Grup 42-43)',
      'siklar': {'a': 15000, 'b': 17100, 'c': 18810, 'd': 15750},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['8527 Müzik Seti CIF: 100.000 TL',
                  'Beyanname tesciline kadar ardiye: 5.000 TL',
                  'GV: %9, KDV: %18, ÖTV: %10, TRT Bandrol: %15'],
      'adimlar': ['GV = 100.000 × %9 = 9.000 TL',
                  'Bandrol Matrahı (ÖTV hariç KDV matrahı) = 100.000 + 5.000 + 9.000 = 114.000 TL',
                  'Bandrol Ücreti = 114.000 × %15 = 17.100 TL'],
      'sonuc_metin': '17.100 TL (b)',
      'dayanak': '3093 sayılı TRT Gelirleri Kanunu Md. 4; 3065 sayılı KDVK Md. 21',
      'guncel_kural_farki': 'Hesaplama sırası (GV → Bandrol → ÖTV → KDV) ve Bandrol matrahı (ÖTV hariç KDV '
                            'matrahı) kuralı geçerlidir; 3093 sayılı Kanun kapsamındaki cihaz bazlı bandrol '
                            'oranları CBK kararlarıyla güncellenebilmektedir.',
      'notlar': ''},
 43: {'konu': 'ÖTV Hesabı (Bandrol Dahil Matrah) — Müzik Seti 8527 (Grup 42-43)',
      'siklar': {'a': 13110, 'b': 12900, 'c': 13281, 'd': 12975},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Soru 42 verileri: CIF = 100.000 TL, Ardiye = 5.000 TL, GV = 9.000 TL, Bandrol = 17.100 TL',
                  'ÖTV oranı: %10'],
      'adimlar': ['TRT Bandrol ücreti ithalat aşamasında alınan mali yükümlülük olduğundan ÖTV matrahına '
                  'girer.',
                  'ÖTV Matrahı = 100.000 + 5.000 + 9.000 + 17.100 = 131.100 TL',
                  'ÖTV = 131.100 × %10 = 13.110 TL'],
      'sonuc_metin': '13.110 TL (a)',
      'dayanak': '4760 sayılı ÖTVK Md. 11/3; 3065 sayılı KDVK Md. 21; 3093 sayılı Kanun Md. 4',
      'guncel_kural_farki': '',
      'notlar': ''},
 44: {'konu': 'Min-Max İlave Gümrük Vergisi (İGV) — Net Ağırlık Esası',
      'siklar': {'a': 5000, 'b': 4000, 'c': 5250, 'd': 17000},
      'beklenen': 'a',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['5407 Sentetik Filament Mensucat, CIF: 10.000 USD (GV %8)',
                  'İGV: Min 1,25 USD/kg, Max 4,25 USD/kg, Nispi %20',
                  'Brüt ağırlık: 4.200 kg; Net ağırlık: 4.000 kg'],
      'adimlar': ['Nispi İGV = 10.000 × %20 = 2.000 USD',
                  'Ağırlık esaslı vergide aksi belirtilmedikçe NET ağırlık (4.000 kg) esas alınır:',
                  'Min İGV = 4.000 × 1,25 = 5.000 USD; Max İGV = 4.000 × 4,25 = 17.000 USD',
                  'Nispi (2.000) < Min (5.000) olduğundan Min İGV = 5.000 USD uygulanır.'],
      'sonuc_metin': '5.000 USD (a)',
      'dayanak': 'İthalat Rejimi Kararı / İGV Kararı; TGTC Giriş Hükümleri (Net ağırlık esası)',
      'guncel_kural_farki': '',
      'notlar': ''},
 45: {'konu': 'Min-Max Gümrük Vergisi — Adet Esası (9101 Saat)',
      'siklar': {'a': 450, 'b': 300, 'c': 800, 'd': 3000},
      'beklenen': 'a',
      'birim': 'EUR',
      'tol': 0.5,
      'veriler': ['9101 Saat: 1.000 adet, CIF: 10.000 EUR',
                  'GV: Min 0,3 EUR/adet, Max 0,8 EUR/adet, Nispi %4,5',
                  'Brüt: 320 kg, Net: 300 kg (adet bazlı vergide kullanılmaz)'],
      'adimlar': ['Nispi GV = 10.000 × %4,5 = 450 EUR',
                  'Min GV = 1.000 × 0,3 = 300 EUR; Max GV = 1.000 × 0,8 = 800 EUR',
                  '300 ≤ 450 ≤ 800 (arada kaldığından) Nispi GV = 450 EUR uygulanır.'],
      'sonuc_metin': '450 EUR (a)',
      'dayanak': 'İthalat Rejimi Kararı ve TGTC Karma Vergi Kuralları',
      'guncel_kural_farki': '',
      'notlar': ''},
 46: {'konu': 'Dahilde İşleme Rejimi — Telafi Edici Vergi (TEV)',
      'siklar': {'a': 3200, 'b': 18000, 'c': 3160, 'd': 3840},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['İthal eşyası (Çin menşeli kumaş): CIF 8.000 USD, 1.200 m (DİİB ithalat tescil: '
                  '15.10.2021)',
                  "İhraç eşyası (Almanya'ya A.TR ile 800 pantolon): FOB 30.000 USD (İhracat tescil: "
                  '31.04.2022)',
                  'İhracat tescil tarihindeki TCMB döviz satış kuru: 4,00 TL (alış 3,95 TL)',
                  'Kumaşın ihracat tescil tarihindeki GV oranı: %10 (ithal tarihinde %12; pantolon GV %15)'],
      'adimlar': ['GK Md. 194 ve 2006/12 Tebliği Md. 33 gereği TEV, işlem görmüş ürünün ihracat '
                  'beyannamesinin tescil tarihindeki TCMB döviz satış kuru (4,00 TL) ve ithal eşyasının '
                  '(kumaş) bu tarihteki GV oranı (%10) üzerinden hesaplanır (KDV alınmaz).',
                  'Kumaş TL kıymeti = 8.000 USD × 4,00 TL = 32.000 TL',
                  'TEV = 32.000 × %10 = 3.200 TL'],
      'sonuc_metin': '3.200 TL (a)',
      'dayanak': '4458 sayılı GK Md. 194; İhracat 2006/12 sayılı Dahilde İşleme Rejimi Tebliği Md. 33',
      'guncel_kural_farki': '',
      'notlar': "Soru metninde ihracat tarihi '31.04.2022' yazılmış olup hesaplamayı etkilememektedir."},
 47: {'konu': 'GK 167/5-a İkametgah Nakli Kullanılmış Otomobil — Amortismanlı Vergi Hesabı',
      'siklar': {'a': 53840, 'b': 44400, 'c': 88800, 'd': 107680},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['2014 model (sıfır fatura 25.000 USD) araç, 2018 yılında GK 167/5-a ile ithal ediliyor',
                  'Kur: 1 USD = 4 TL; GV %10, KDV %18, ÖTV %60'],
      'adimlar': ['Model yılı kıymeti = 25.000 × 4 = 100.000 TL',
                  'Amortisman (2014 model yılı hariç): 2015 (%20) + 2016 (%10) + 2017 (%10) + 2018 (%10) = '
                  '%50 → Kıymet = 50.000 TL',
                  'GK 167/5-a gereği GV muaf; ÖTV = 50.000 × %60 = 30.000 TL',
                  'KDV = (50.000 + 30.000) × %18 = 14.400 TL',
                  'Toplam vergi = 30.000 + 14.400 = 44.400 TL'],
      'sonuc_metin': '44.400 TL (b)',
      'dayanak': '4458 sayılı GK Md. 167/5-a; 2025/06 sayılı Genelge; KDVK Md. 16/1-b; ÖTVK Md. 7/6',
      'guncel_kural_farki': "Genel KDV oranı %18→%20'ye yükselmiştir (2023/7346 CBK; %20 ile KDV 16.000 TL, "
                            'toplam 46.000 TL olur); ayrıca binek araç ÖTV dilimleri güncellenmiştir.',
      'notlar': ''},
 48: {'konu': 'Anti-Damping Vergisi — Maktu (Net Ton) ve Firma Belirtilmemesi (Grup 48-49)',
      'siklar': {'a': 5360, 'b': 105300, 'c': 80400, 'd': 7020, 'e': 115830},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['5402.33 Poliesterden tekstüre iplik, Menşe: Çin, CIF: 100.000 USD',
                  'Çin ADV oranları: Co. Ltd 268 USD/ton, Diğerleri 351 USD/ton (firma belirtilmemiş)',
                  'Brüt ağırlık: 22.000 kg; Net ağırlık: 20.000 kg (20 ton); Kur: 15 TL'],
      'adimlar': ["Üretici firma belirtilmediği için Çin 'Diğerleri' oranı (351 USD/ton) uygulanır.",
                  'Maktu ADV net ağırlık (20 ton) üzerinden hesaplanır: 20 × 351 = 7.020 USD',
                  'TL karşılığı = 7.020 × 15 = 105.300 TL'],
      'sonuc_metin': '105.300 TL (b)',
      'dayanak': '3577 sayılı İthalatta Haksız Rekabetin Önlenmesi Hakkında Kanun ve ilgili Tebliğ',
      'guncel_kural_farki': '',
      'notlar': ''},
 49: {'konu': 'Toplam İthalat Vergileri Hesabı — GV + ADV + KDV (Grup 48-49)',
      'siklar': {'a': 190588.8, 'b': 298524.0, 'c': 271632.0, 'd': 192381.6, 'e': 309896.4},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ['Soru 48 verileri: CIF = 100.000 USD × 15 TL = 1.500.000 TL',
                  'GV: %4, ADV: 105.300 TL, KDV: %8'],
      'adimlar': ['Gümrük Kıymeti = 100.000 × 15 = 1.500.000 TL',
                  'GV = 1.500.000 × %4 = 60.000 TL',
                  'ADV = 105.300 TL',
                  'KDV Matrahı = 1.500.000 + 60.000 + 105.300 = 1.665.300 TL → KDV = 1.665.300 × %8 = '
                  '133.224 TL',
                  'Toplam İthalat Vergileri = 60.000 + 105.300 + 133.224 = 298.524 TL'],
      'sonuc_metin': '298.524 TL (b)',
      'dayanak': '4458 sayılı GK; 3577 sayılı Kanun; 3065 sayılı KDVK Md. 21',
      'guncel_kural_farki': "10.07.2023 tarihli 7346 sayılı CBK ile %8 olan indirimli KDV oranı %10'a "
                            'yükselmiştir (%10 ile KDV 166.530 TL, toplam vergiler 331.830 TL olur).',
      'notlar': ''},
 50: {'konu': 'ÖTV (III) Sayılı Liste (B) Cetveli — Makaron İthalatı',
      'siklar': {'a': 500,
                 'b': 100,
                 'c': 5000,
                 'd': 'Makarona ilişkin ÖTV, perakende satış sırasında doğduğundan ithalat işlemi sırasında '
                      'ÖTV ödenmez.'},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['4813.10 Makaron: 100 paket × 100 adet = 10.000 adet',
                  'CIF: 1.000 TL; Perakende satış fiyatı: 20 TL/paket (2.000 TL)',
                  'Nispi ÖTV: 0; AMV: 0,05 TL/adet (Maktu vergi: 0)'],
      'adimlar': ['ÖTVK Md. 3/d gereği ithalatta ÖTV, gümrük yükümlülüğünün doğmasıyla birlikte ithalat '
                  'aşamasında doğar.',
                  'Nispi ÖTV = 2.000 × %0 = 0 TL',
                  'AMV = 10.000 adet × 0,05 TL = 500 TL',
                  'Ödenecek ÖTV = max(0, 500) = 500 TL'],
      'sonuc_metin': '500 TL (a)',
      'dayanak': '4760 sayılı ÖTVK Md. 3/d, 11/2-b ve (III) Sayılı Liste (B) Cetveli; ÖTV (III) Sayılı Liste '
                 'Uygulama Genel Tebliği',
      'guncel_kural_farki': 'İthalatta ÖTV doğması ve adet × AMV yöntemi aynıdır; güncel AMV tutarı Yİ-ÜFE '
                            'ile güncellenmektedir.',
      'notlar': "Kaynak çözümde maktu paket hesabı açıklamasında '10.000 Gram / 50' yazım hatası vardır "
                '(10.000 adet / 50 olmalıdır); maktu vergi 0 olduğundan sonucu etkilemez.'},
 51: {'konu': 'GK 235/1-c İdari Para Cezası — Gümrüklenmiş Değer (Damga Vergisi Hariç)',
      'siklar': {'a': 410200, 'b': 410000, 'c': 110000, 'd': 1640000},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['CE uygunluk belgesi olmadan ithalat, kurum denetimi olumsuz → GK 235/1-c cezası',
                  'CIF: 150.000 TL; GV: 15.000 TL; ÖTV: 16.000 TL; KDV: 24.000 TL',
                  'Damga Vergisi: 100 TL (gümrük vergileri tanımına girmez)'],
      'adimlar': ['Damga vergisi GK Md. 3/8-9 kapsamındaki gümrük vergileri tanımında yer almadığından '
                  'gümrüklenmiş değere dahil edilmez.',
                  'Gümrüklenmiş Değer = 150.000 + 15.000 + 16.000 + 24.000 = 205.000 TL',
                  'GK Md. 235/1-c cezası = Gümrüklenmiş Değerin 2 katı = 205.000 × 2 = 410.000 TL'],
      'sonuc_metin': '410.000 TL (b)',
      'dayanak': '4458 sayılı GK Md. 3/8-9, 235/1-c; Gümrük Yönetmeliği Md. 181',
      'guncel_kural_farki': '',
      'notlar': ''},
 52: {'konu': 'Hariçte İşleme Rejimi — İthalat Vergileri Fark Hesabı (GK Md. 141)',
      'siklar': {'a': 9400, 'b': 6504, 'c': 8200, 'd': 6072},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Geçici ihraç eşyası (kumaş): Gümrük kıymeti 20.000 TL; geçici ihraç GV %8; ithal '
                  'tarihindeki GV %6',
                  'İşlem görmüş ürün (takım elbise): Gümrük kıymeti 50.000 TL; GV %10',
                  'Her iki eşya için KDV: %8'],
      'adimlar': ['GK Md. 141 gereği işlem görmüş ürünün vergilerinden, geçici ihracat eşyasının işlem '
                  'görmüş ürünün serbest dolaşıma giriş beyannamesi tescil tarihindeki unsurlarına (%6 GV) '
                  'göre hesaplanan vergileri indirilir.',
                  'Takım elbise: GV = 50.000 × %10 = 5.000 TL; KDV = 55.000 × %8 = 4.400 TL → Toplam = 9.400 '
                  'TL',
                  'Kumaş (15.02.2018 oranlarıyla): GV = 20.000 × %6 = 1.200 TL; KDV = 21.200 × %8 = 1.696 TL '
                  '→ Toplam = 2.896 TL',
                  'Ödenecek Net Vergi = 9.400 − 2.896 = 6.504 TL'],
      'sonuc_metin': '6.504 TL (b)',
      'dayanak': '4458 sayılı GK Md. 141',
      'guncel_kural_farki': '10.07.2023 tarihli 7346 sayılı CBK ile tekstil/konfeksiyondaki %8 indirimli KDV '
                            "oranı %10'a yükselmiştir (%10 ile net KDV 3.380 TL, toplam vergi 7.180 TL "
                            'olur). GK Md. 141 kuralı değişmemiştir.',
      'notlar': ''},
 53: {'konu': 'Tam Muafiyet Geçici İthal Taşıt İhlali — GK 238/1-b Ceza ve Uzlaşma',
      'siklar': {'a': 'Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır',
                 'b': 'Ceza 7.450 TL – Uzlaşma 3 ay içinde sonuçlandırılır',
                 'c': 'Ceza 26.920 TL – Uzlaşma 45 gün içinde sonuçlandırılır',
                 'd': 'Ceza 259.600 TL – Uzlaşma 45 içinde sonuçlandırılır',
                 'e': 'Söz konusu aracı TGB dışında yerleşik kişiler kullandığından herhangi bir cezaya '
                      'hükmedilmez.'},
      'beklenen': 'a',
      'birim': '',
      'tol': 0.0,
      'veriler': ['Tam muafiyetli geçici ithal özel kullanıma mahsus taşıt kiraya verilmiş; çıkışta tespit '
                  'edilip gümrük gözetimine alınmış',
                  'Taşıt gümrük kıymeti: 100.000 TL; GV: %10, ÖTV: %60, KDV: %18'],
      'adimlar': ['GK Md. 238/1-b: Tam muafiyetli özel taşıt rejim ihlalinde gümrük vergileri tutarının '
                  "1/4'ü İPC verilir.",
                  'Geçici İthal Edilen Kara Taşıtlarına İlişkin GGT gereği taşıt gümrük gözetimine alındığı '
                  'için ÖTV dahil edilmez.',
                  'GV = 100.000 × %10 = 10.000 TL; KDV = 110.000 × %18 = 19.800 TL → Vergiler = 29.800 TL',
                  'Ceza = 29.800 / 4 = 7.450 TL',
                  'Gümrük Uzlaşma Yönetmeliği Md. 7/8: Çıkış sırasında tespit edilen kişisel kullanıma '
                  'mahsus taşıt ihlallerinde 10.000 TL sınırı uygulanmaz, uzlaşma talebi derhal '
                  'sonuçlandırılır.'],
      'sonuc_metin': 'Ceza 7.450 TL – Uzlaşma Derhal sonuçlandırılır (a)',
      'dayanak': '4458 sayılı GK Md. 238/1-b; Geçici İthal Edilen Kara Taşıtlarına İlişkin GGT; Gümrük '
                 'Uzlaşma Yönetmeliği Md. 7/8',
      'guncel_kural_farki': 'GK 238/1-b (1/4 ceza) ve Uzlaşma Yönetmeliği Md. 7/8 (derhal sonuçlandırma) '
                            'halen geçerlidir; ancak genel KDV oranı %18→%20 olduğundan güncel oranla '
                            'vergiler 32.000 TL, 1/4 ceza 8.000 TL olur.',
      'notlar': ''},
 54: {'konu': 'Gümrük Kıymeti — GK Md. 27 ve 28 Unsurları',
      'siklar': {'a': 7500, 'b': 7800, 'c': 8100, 'd': 8500, 'e': 10000},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Kur: 1 USD = 5 TL',
                  "Dahil: FOB 1.000 USD, Çin'den alınıp bedelsiz verilen koruyucu ambalaj 200 USD, nakliye "
                  '250 USD, sigorta 50 USD',
                  "Hariç: Türkiye'de dizayn 1.000 TL, Türkiye'de çoğaltma hakkı 500 USD, ithalat sonrası "
                  'taşıma 1.000 TL, giriş limanı ardiye 300 TL, müşavirlik 700 TL'],
      'adimlar': ["GK Md. 27/1-b-iv: Türkiye'de yapılan dizayn eklenmez. GK Md. 28/1-c: Türkiye'de çoğaltma "
                  'hakkı eklenmez.',
                  'İthalat sonrası iç taşıma, giriş limanı ardiye ve gümrük müşavirliği ücretleri yurt içi '
                  'gider olduğundan eklenmez (GK Md. 28).',
                  'Gümrük Kıymeti = (1.000 + 200 + 250 + 50) × 5 = 1.500 × 5 = 7.500 TL'],
      'sonuc_metin': '7.500 TL (a)',
      'dayanak': '4458 sayılı GK Md. 24, 27/1-a-iii, 27/1-b-iv, 27/1-e, 28',
      'guncel_kural_farki': '',
      'notlar': ''},
 55: {'konu': 'Gümrük Kıymeti — EXW, Yurt Dışı İç Nakliye, Satın Alma Komisyonu, Montaj',
      'siklar': {'a': 506500, 'b': 542600, 'c': 546500, 'd': 571500, 'e': 572600},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Kur: 1 USD = 5 TL',
                  "Dahil: EXW 100.000 USD, ABD fabrika-liman nakliye 300 USD, Mersin'e nakliye 900 USD, "
                  'sigorta 100 USD',
                  "Hariç: ABD'deki satın alma temsilcisine 2.000 USD, KKDF 30.000 TL, ithalat sonrası montaj "
                  '5.000 USD, antrepo ardiye (500+500 TL), fazla mesai 100 TL'],
      'adimlar': ['TGB giriş limanına kadar tüm nakliye (ABD içi 300 USD + deniz 900 USD) ve sigorta (100 '
                  'USD) kıymete eklenir (GK Md. 27/1-e).',
                  'Satın alma komisyonu (2.000 USD, GK 27/1-a-i), KKDF (30.000 TL, GK 28/1-f), ithalat '
                  'sonrası montaj (5.000 USD, GK 28/1-b), ardiye ve fazla mesai hariç tutulur.',
                  'Gümrük Kıymeti = (100.000 + 300 + 900 + 100) × 5 = 101.300 × 5 = 506.500 TL'],
      'sonuc_metin': '506.500 TL (a)',
      'dayanak': '4458 sayılı GK Md. 24, 27/1-a-i, 27/1-e, 28',
      'guncel_kural_farki': '',
      'notlar': ''},
 56: {'konu': 'Gümrük Kıymeti — Bedelsiz Sağlanan Araçlar, Yurt Dışı Mühendislik, Faiz, Satış Komisyonu',
      'siklar': {'a': 155000, 'b': 1100000, 'c': 1105000, 'd': 1110000, 'e': 1155000},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Kur: 1 USD = 5 TL',
                  'Dahil: 10 araç × 20.000 USD = 200.000 USD (bedelsiz sağlanan), modifikasyon 10 × 1.000 = '
                  "10.000 USD, ABD'de mühendislik 5.000 USD, satış komisyonu 1.000 USD, navlun+sigorta 5.000 "
                  'USD',
                  'Hariç: İthalat sonrası kiralama için isim hakkı lisansı 10.000 USD, yazılı anlaşmalı cari '
                  'faizi aşmayan %1/ay vade faizi'],
      'adimlar': ['Bedelsiz sağlanan araç bedeli (200.000 USD, GK 27/1-b-i), modifikasyon (10.000 USD), yurt '
                  'dışı mühendislik (5.000 USD, GK 27/1-b-iv), ihracatçının satış komisyonu (1.000 USD, GK '
                  '27/1-a-i) ve navlun-sigorta (5.000 USD, GK 27/1-e) eklenir.',
                  'İthalat sonrası araç kiralama hizmeti için ödenen ticari isim hakkı (satış koşulu değil) '
                  've yazılı anlaşmaya dayalı cari oranı aşmayan vade faizi (GK 28/1-ç) hariç tutulur.',
                  'Gümrük Kıymeti = (200.000 + 10.000 + 5.000 + 1.000 + 5.000) × 5 = 221.000 × 5 = 1.105.000 '
                  'TL'],
      'sonuc_metin': '1.105.000 TL (c)',
      'dayanak': '4458 sayılı GK Md. 24, 27/1-a-i, 27/1-b-i, 27/1-b-iv, 27/1-c, 27/1-e, 28/1-ç; GY Md. 53, '
                 '56',
      'guncel_kural_farki': '',
      'notlar': ''},
 57: {'konu': 'İGV hesabı ve 474 sayılı Kanun tavanı (A.TR + 3. ülke menşeli)',
      'siklar': {'a': 3615.0, 'b': 2711.25, 'c': 16575.0, 'd': 1807.5, 'e': 4518.75},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ['Mal bedeli: 1.000 EUR EXW',
                  'Fabrika-Hamburg limanı nakliye: 100 EUR',
                  'Navlun: 100 EUR, Sigorta: 5 EUR',
                  "Menşe: Malezya, Belge: A.TR (Almanya'dan)",
                  'Yurt içi: 15.000 TL tahmil tahliye, 5.000 TL+KDV acente',
                  '474 s. Kanun GV: %10, İRK GV: %5, İGV: %20, KDV: %20',
                  'Kur: 1 EUR = 15 TL'],
      'adimlar': ['Gümrük kıymeti (İGV matrahı) = (1.000 + 100 + 100 + 5) × 15 = 18.075 TL',
                  'A.TR ile gelen 3. ülke (Malezya) menşeli eşyadan İGV tahsil edilir (3351 s. Karar m. 2/2)',
                  'Soru dönemi 3351 s. Karar m. 2/3 tavanı: 474 (%10) × 1,50 = %15',
                  'İRK GV (%5) + İGV (%20) = %25 > %15 olduğundan uygulanacak İGV = %15 − %5 = %10',
                  'İGV = 18.075 × %10 = 1.807,50 TL'],
      'sonuc_metin': '1.807,50 TL (d şıkkı)',
      'dayanak': 'GK m. 27/1-e; 3351 sayılı İGV Kararı m. 2/2 ve m. 2/3 (eski metin)',
      'guncel_kural_farki': '31.12.2023 tarihli 8044 sayılı CK ile değişik 3351 s. Karar m. 2/3 uyarınca '
                            "tavan, 474 sayılı Kanun haddinin '50'ye kadar yükseltilmiş ya da %50 artırılmış "
                            "düzeyinden daha fazla olanı'dır (%10 için %50 > %15 olduğundan tavan %50'dir). "
                            'Güncel kurala göre İRK GV (%5) + İGV (%20) = %25 ≤ %50 olduğundan İGV '
                            'kısıtlanmaz ve %20 (3.615 TL, a şıkkı) uygulanır.',
      'notlar': 'A.TR nedeniyle fiilen GV tahsil edilmemesine rağmen, soru dönemi uygulamasında 3351 s. '
                "Karar m. 2/3 tavan hesabında İRK'daki GV oranı (%5) tavan (%15) içinden düşülerek İGV %10 "
                'alınmıştır.'},
 58: {'konu': "İthalatta KDV hesabı (A.TR + İGV + KDV'li/KDV'siz yurt içi gider)",
      'siklar': {'a': 6976.5, 'b': 7157.25, 'c': 7338.0, 'd': 7976.25, 'e': 8157.25},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ['Soru 57 verileri: Gümrük kıymeti 18.075 TL, A.TR mevcut',
                  'İGV: 1.807,50 TL (Soru 57)',
                  "Tahmil tahliye: 15.000 TL (tescil öncesi, KDV'siz)",
                  'Acente ücreti: 5.000 TL + KDV',
                  'KDV oranı: %20'],
      'adimlar': ['A.TR dolaşım belgesi bulunduğundan GV = 0 TL',
                  'İGV = 1.807,50 TL (Soru 57)',
                  'Tahmil tahliye (15.000 TL) KDV matrahına eklenir; +KDV faturalı acente (5.000 TL) '
                  'eklenmez',
                  'KDV matrahı = 18.075 + 0 + 1.807,50 + 15.000 = 34.882,50 TL',
                  'KDV = 34.882,50 × %20 = 6.976,50 TL'],
      'sonuc_metin': '6.976,50 TL (a şıkkı)',
      'dayanak': '3065 sayılı KDVK m. 21/a-b-c; 1/95 sayılı OKK; 3351 sayılı İGV Kararı m. 2/2-3',
      'guncel_kural_farki': '8044 sayılı CK (31.12.2023) ile değişik 3351 s. Karar m. 2/3 uyarınca İGV '
                            'tavanı %50 olduğundan İGV %20 (3.615 TL) alınır; güncel kurala göre KDV matrahı '
                            '18.075 + 3.615 + 15.000 = 36.690 TL ve KDV (%20) = 7.338 TL (c şıkkı) olur.',
      'notlar': ''},
 59: {'konu': 'Yatırım Teşvik Belgesi kapsamında vergi muafiyetleri (GV, İGV, KDV, KKDF, EMY)',
      'siklar': {'a': 6500, 'b': 10000, 'c': 16500, 'd': 30000, 'e': 46500},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["CIF: 100.000 USD (Çin menşeli makine, Almanya'dan)",
                  'Mal mukabili ödeme (KKDF %6); A.TR ve menşe belgesi yok',
                  'GV %6,5, İGV %10, EMY %30, KDV %1',
                  'Yatırım Teşvik Belgesi (YTB) ve KDV muafiyet yazısı mevcut'],
      'adimlar': ['YTB kapsamında GV muafiyeti vardır → GV = 0 USD',
                  "GV muafiyeti olan eşya İGV'den de muaftır (3351 s. Karar m. 4/6) → İGV = 0 USD",
                  'KDV muafiyet yazısı mevcuttur (KDVK m. 13/d) → KDV = 0 USD',
                  "YTB kapsamı ithalat KKDF'den muaftır → KKDF = 0 USD",
                  'EMY, YTB muafiyeti kapsamında değildir → 100.000 × %30 = 30.000 USD'],
      'sonuc_metin': '30.000 USD (d şıkkı)',
      'dayanak': '3305 s. Karar (güncel: 2025/9903 s. CK m. 13); 3351 s. İGV Kararı m. 4/6; KDVK m. 13/d; '
                 'KKDF Kararı',
      'guncel_kural_farki': '3305 sayılı Karar, 29.05.2025 tarihli 9903 sayılı Yatırımlarda Devlet '
                            'Yardımları Hakkında Karar ile yürürlükten kaldırılmıştır; ancak 9903 s. Karar '
                            '(m. 13) kapsamında da GV, İGV, KDV ve KKDF muafiyeti devam etmekte, EMY '
                            'muafiyeti bulunmamaktadır (sonuç 30.000 USD değişmez).',
      'notlar': ''},
 60: {'konu': 'YTB kapsamında GV muafiyeti sağlanmayan makine listesi (3305 Ek-8 / 9903 Ek-4)',
      'siklar': {'a': 0, 'b': 6500, 'c': 10000, 'd': 13250, 'e': 13882.5},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["CIF: 50.000 USD (2 adet forklift, Çin menşeli, Rusya'dan)",
                  'Navlun 10.000 USD, Sigorta 5.000 USD (CIF bedele dahildir)',
                  'GV %6,5, İGV %20, KDV %1',
                  'YTB ve KDV istisna yazısı mevcut; eşya 3305 s. Karar Ek-8 listesinde'],
      'adimlar': ["Teslim şekli CIF olduğundan navlun ve sigorta 50.000 USD'ye ayrıca eklenmez",
                  '3305 s. Karar Ek-8 listesinde yer alan eşyaya GV muafiyeti uygulanmaz; dolayısıyla İGV '
                  'muafiyeti de yoktur',
                  'KDV istisna yazısı bulunduğundan KDV istisnası geçerlidir → KDV = 0',
                  'GV = 50.000 × %6,5 = 3.250 USD; İGV = 50.000 × %20 = 10.000 USD',
                  'Toplam vergi = 3.250 + 10.000 = 13.250 USD'],
      'sonuc_metin': '13.250 USD (d şıkkı)',
      'dayanak': '3305 s. Karar m. 9 ve Ek-8 (güncel: 2025/9903 s. CK m. 13/2 ve Ek-4); 3351 s. Karar m. '
                 '4/6; KDVK m. 13/d',
      'guncel_kural_farki': '29.05.2025 tarihli 9903 sayılı CK ile 3305 sayılı Karar yürürlükten kalkmış, GV '
                            'muafiyeti sağlanmayan makine-teçhizat listesi Ek-8 yerine 9903 s. Karar Ek-4 '
                            '(m. 13/2) olmuştur. Kural ve hesap sonucu (13.250 USD) değişmez.',
      'notlar': ''},
 61: {'konu': 'İşlenmiş tarım ürünlerinde tarım payı (EMY) hesabı (T2, Net kg)',
      'siklar': {'a': 3712.5, 'b': 4545.5, 'c': 4620.0, 'd': 4537.5, 'e': 3780.0},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.02,
      'veriler': ["Almanya'dan Alman menşeli mısır cipsi, CIF 11.000 EUR",
                  'Tarım payı kodu: 7010 (T1 = 5,50 EUR/100 kg; T2 = 4,50 EUR/100 kg)',
                  'Net: 5.500 kg, Brüt: 5.600 kg; 1 EUR = 15 TL'],
      'adimlar': ['AB (Almanya) kaynaklı eşyada T2 maktu tarım payı (4,50 EUR/100 kg) uygulanır',
                  'Brüt ağırlığa atıf olmadığından net ağırlık (5.500 kg) esas alınır',
                  '100 kg birimi = 5.500 / 100 = 55',
                  'Tarım payı = 55 × 4,50 EUR = 247,50 EUR',
                  'TL karşılığı = 247,50 × 15 = 3.712,50 TL'],
      'sonuc_metin': '3.712,50 TL (a şıkkı)',
      'dayanak': '3350 s. İthalat Rejimi Kararı m. 4/4 ve Ek III Sayılı Liste Tarım Payı Tablosu',
      'guncel_kural_farki': '',
      'notlar': ''},
 62: {'konu': 'STA kapsamı dışında GV tahsili ve anti-dampingde menşe esası',
      'siklar': {'a': 0, 'b': 800, 'c': 1200, 'd': 2000, 'e': 2400},
      'beklenen': 'b',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["Güney Kore'den Menşe Şahadetnamesi ile Çin menşeli plastik hammadde: 20.000 USD",
                  'GV: %4',
                  'Güney Kore menşeli plastik hammaddeler için %6 anti-damping mevcut'],
      'adimlar': ['Eşya Çin menşeli olduğundan TR-Güney Kore STA tercihli tarifesi uygulanmaz → GV %4 alınır',
                  'Anti-damping yalnızca Güney Kore menşeli eşyaya uygulandığından Çin menşeli eşyaya '
                  'uygulanmaz',
                  'GV = 20.000 × %4 = 800 USD'],
      'sonuc_metin': '800 USD (b şıkkı)',
      'dayanak': 'İthalat Rejimi Kararı; TR-Güney Kore STA Menşe Protokolü; 3577 sayılı Kanun',
      'guncel_kural_farki': '',
      'notlar': ''},
 63: {'konu': 'DİİB kapsamında Telafi Edici Vergi (TEV) ve kendiliğinden bildirimde ceza (GK 234/5)',
      'siklar': {'a': 4500, 'b': 5850, 'c': 1500, 'd': 1950, 'e': 1875},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['İthal kumaş (Çin, DİİB): CIF 1.000 USD; ithal tarihi (18.12.2021) satış kuru 8,50 TL, GV '
                  '%12, KDV %8',
                  'İhracat (Almanya, A.TR, 600 pantolon): tescil 31.06.2022, satış kuru 15,00 TL, alış kuru '
                  '14,00 TL',
                  'İhracat beyannamesi tescil tarihinde kumaşın GV oranı: %10, KDV: %18',
                  'İdare tespit etmeden önce yükümlü kendiliğinden bildirmiş (gecikme zammı hariç)'],
      'adimlar': ['TEV, ithal girdinin ihracat beyannamesi tescil tarihindeki GV oranı (%10) ve TCMB döviz '
                  'satış kuru (15 TL) ile hesaplanır',
                  'TEV matrahı = 1.000 USD × 15 TL = 15.000 TL; TEV = 15.000 × %10 = 1.500 TL (KDV alınmaz)',
                  "GK m. 234/5 uyarınca TEV'in idarenin tespitinden önce kendiliğinden bildirilmesi halinde "
                  'cezaya hükmedilmez (ceza = 0 TL; 234/3 uygulanmaz)',
                  'Toplam (gecikme zammı hariç) = 1.500 TL'],
      'sonuc_metin': '1.500 TL (c şıkkı)',
      'dayanak': 'GK m. 194/1-4, m. 30, m. 234/5; DİR Tebliği (2006/12) m. 33',
      'guncel_kural_farki': '',
      'notlar': "Soru metninde ihracat beyannamesi tescil tarihi sehven '31.06.2022' yazılmıştır; "
                'hesaplamayı etkilemez.'},
 64: {'konu': 'TR-İngiltere STA menşe şartı ve gözetim kıymeti üzerinden GV + İGV',
      'siklar': {'a': 5000, 'b': 7500, 'c': 10000, 'd': 15000, 'e': 22500},
      'beklenen': 'e',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["İngiltere'den ithal edilen Hollanda menşeli sanayi ürünü (serbest dolaşıma giriş)",
                  'CIF: 50.000 USD, Net: 74.000 kg, Brüt: 75.000 kg; Menşe beyanı sunulmuş',
                  'Gözetim birim kıymeti: Brüt kg / 1 USD',
                  'GV: %10, İGV: %20'],
      'adimlar': ['Eşya İngiltere değil Hollanda menşeli olduğundan TR-BK STA kapsamında GV/İGV muafiyeti '
                  'uygulanmaz',
                  'Serbest dolaşıma giriş rejiminde gözetim kıymeti uygulanır: 75.000 kg × 1 USD = 75.000 '
                  'USD (> 50.000 USD CIF)',
                  'GV = 75.000 × %10 = 7.500 USD',
                  'İGV = 75.000 × %20 = 15.000 USD',
                  'Toplam vergi = 7.500 + 15.000 = 22.500 USD'],
      'sonuc_metin': '22.500 USD (e şıkkı)',
      'dayanak': 'TR-BK STA Menşe Protokolü; İthalatta Gözetim Mevzuatı; 3350 s. İRK; 3351 s. İGV Kararı',
      'guncel_kural_farki': '',
      'notlar': "Kaynak çözümde 'ticaret politikası önlemlerinin ekonomik etkili rejimlerde uygulanmaması' "
                'ifadesi sehven yazılmıştır; olayda serbest dolaşıma giriş rejimi söz konusu olduğundan '
                'gözetim kıymeti (75.000 USD) uygulanmaktadır.'},
 65: {'konu': 'Çevre Katkı Payı — Plastik Atık (%1 CIF)',
      'siklar': {'a': 100, 'b': 150, 'c': 200, 'd': 300, 'e': 400},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["Avrupa'dan A.TR ile plastik atık: FOB 20.000 USD, Navlun 7.000 USD, Sigorta 3.000 USD",
                  'Yurt dışı demuraj: 10.000 USD',
                  'GV %10, KDV %18, İGV %25'],
      'adimlar': ['CIF bedel = FOB (20.000) + Navlun (7.000) + Sigorta (3.000) = 30.000 USD (yurt dışı '
                  "demuraj CIF'e girmez)",
                  '2872 s. Çevre Kanunu m. 18 uyarınca kontrole tabi yakıt ve atıklarda ÇKP = CIF × %1',
                  'ÇKP = 30.000 × %1 = 300 USD'],
      'sonuc_metin': '300 USD (d şıkkı)',
      'dayanak': '2872 sayılı Çevre Kanunu m. 18',
      'guncel_kural_farki': '',
      'notlar': ''},
 66: {'konu': 'Çevre Katkı Payı — Metal Hurda (binde 5 CIF)',
      'siklar': {'a': 100, 'b': 150, 'c': 200, 'd': 300, 'e': 400},
      'beklenen': 'b',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["Avrupa'dan A.TR ile metal hurda: FOB 20.000 USD, Navlun 7.000 USD, Sigorta 3.000 USD",
                  'Yurt dışı demuraj: 10.000 USD',
                  'GV %10, KDV %18, İGV %25'],
      'adimlar': ['CIF bedel = FOB (20.000) + Navlun (7.000) + Sigorta (3.000) = 30.000 USD',
                  '2872 s. Çevre Kanunu m. 18 uyarınca kontrole tabi hurdalarda ÇKP = CIF × ‰5 (%0,5)',
                  'ÇKP = 30.000 × 0,005 = 150 USD'],
      'sonuc_metin': '150 USD (b şıkkı)',
      'dayanak': '2872 sayılı Çevre Kanunu m. 18',
      'guncel_kural_farki': '',
      'notlar': ''},
 67: {'konu': 'İthalatta KDV matrahı (KDVK m. 21/c)',
      'siklar': {'a': 9405, 'b': 10710, 'c': 52250, 'd': 57250, 'e': 59500},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['CIF: 10.000 USD (1 USD = 5 TL → 50.000 TL)',
                  'Tescil öncesi fazla mesai: 1.000 TL',
                  'Acente ödemesi: 5.000 TL + KDV',
                  'Gümrük müşaviri hizmet bedeli: 1.000 TL',
                  "Depolama faturası: 2.500 TL (1.250 TL'si tescil tarihine kadar)",
                  'KDV: %18'],
      'adimlar': ['CIF kıymet = 10.000 × 5 = 50.000 TL',
                  'Tescil öncesi fazla mesai (1.000 TL) ve tescile kadar depolama (1.250 TL) KDV matrahına '
                  'eklenir',
                  "KDV'li acente ücreti (5.000 TL), gümrük müşaviri bedeli (1.000 TL) ve tescil sonrası "
                  'depolama (1.250 TL) hariçtir',
                  'KDV matrahı = 50.000 + 1.000 + 1.250 = 52.250 TL'],
      'sonuc_metin': '52.250 TL (c şıkkı)',
      'dayanak': '3065 sayılı KDVK m. 21/a-c',
      'guncel_kural_farki': '',
      'notlar': ''},
 68: {'konu': 'Nihai kullanım izninde peşin ödenen vergi (KDV)',
      'siklar': {'a': 0, 'b': 19200, 'c': 40000, 'd': 47680, 'e': 154400},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['CIF: 48.000 USD kurutulmuş Hindistan cevizi (0801.11), 1 USD = 10 TL → 480.000 TL',
                  'Normal oranlar: GV %30, İGV %20, KDV %8; nihai kullanımda GV %0',
                  'Tescil tarihine kadar ardiye: 20.000 TL'],
      'adimlar': ["Nihai kullanım izniyle GV %0'a indiğinden İGV de uygulanmaz (3351 s. Karar m. 4/4); fark "
                  'GV, İGV ve bunlara bağlı KDV teminata bağlanır',
                  'Peşin KDV matrahı = CIF (480.000) + Ardiye (20.000) = 500.000 TL',
                  'Peşin ödenecek KDV = 500.000 × %8 = 40.000 TL'],
      'sonuc_metin': '40.000 TL (c şıkkı)',
      'dayanak': 'GK m. 16; 3351 s. İGV Kararı m. 4/4; GY m. 207-210; KDVK m. 21',
      'guncel_kural_farki': 'Sorudaki %8 KDV oranı eski indirimli orandır: 13.02.2022 tarihli 5189 s. CK ile '
                            "08. fasıl (kurutulmuş Hindistan cevizi dahil) temel gıda maddelerinde KDV %1'e "
                            'indirilmiş, ayrıca 07.07.2023 tarihli 7346 s. CK ile genel indirimli %8 dilimi '
                            "%10'a çıkarılmıştır. Güncel %1 oranla peşin KDV 5.000 TL (%10 dilimle 50.000 "
                            'TL) olur.',
      'notlar': ''},
 69: {'konu': 'Yazılım yüklü bilgi taşıyıcısının ihracat gümrük kıymeti (GY m. 54)',
      'siklar': {'a': 10, 'b': 11, 'c': 1010, 'd': 1011, 'e': 182.98},
      'beklenen': 'a',
      'birim': 'USD',
      'tol': 0.02,
      'veriler': ['CD üzerine kayıtlı bilgisayar yazılımı ihracatı',
                  'Faturada ayrı gösterilen kıymetler: Taşıyıcı ortam (CD) 10 USD, Yazılım 1.000 USD',
                  'GV %10, KDV %18'],
      'adimlar': ['GY m. 54 uyarınca bilgisayarlarda kullanılan veri/komut yüklü bilgi taşıyıcılarında '
                  'veri/komut bedeli faturada ayrı gösterilmişse kıymete dahil edilmez',
                  'Yalnızca taşıyıcı ortamın kıymeti beyan edilir = 10 USD'],
      'sonuc_metin': '10 USD (a şıkkı)',
      'dayanak': 'Gümrük Yönetmeliği m. 54/1; GK m. 1',
      'guncel_kural_farki': '',
      'notlar': ''},
 70: {'konu': "Sinematografik film kayıtlı CD'nin gümrük kıymeti (GY m. 54/2-b)",
      'siklar': {'a': 50000, 'b': 50100, 'c': 100, 'd': 49900, 'e': 110},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['CIF teslim sinematografik film ithalatı',
                  'Faturada ayrı gösterilen bedeller: Film 50.000 TL, CD 100 TL',
                  'GV %10, KDV %18'],
      'adimlar': ["GY m. 54/2-b uyarınca 'veri veya komutlar' deyimi ses, sinematografik veya video "
                  'kayıtlarını kapsamaz',
                  'Dolayısıyla film bedeli de taşıyıcı ortam kıymetine eklenir',
                  'Gümrük kıymeti = 50.000 + 100 = 50.100 TL'],
      'sonuc_metin': '50.100 TL (b şıkkı)',
      'dayanak': 'Gümrük Yönetmeliği m. 54/2-b',
      'guncel_kural_farki': '',
      'notlar': ''},
 71: {'konu': 'Gümrük Kontrolü Altında İşleme (9100→4091) — ithal kıymeti + işleme maliyeti yöntemi',
      'siklar': {'a': 120000, 'b': 125000, 'c': 130000, 'd': 135000, 'e': 160000},
      'beklenen': 'e',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['İthal deri: FOB 100.000 TL, Navlun 10.000 TL, Sigorta 3.000 TL, Y.dışı demuraj 7.000 TL, '
                  'Satın alma komisyonu 7.000 TL',
                  'Yurt içi girdiler: Kulp 10.000 TL (KDV dahil), Fermuar 5.000 TL',
                  'Dizayn giderleri: Roma 10.000 TL, Mersin 8.000 TL',
                  'Tercih edilen yöntem: İthal eşyasının kıymeti ile işleme maliyetinin toplamı'],
      'adimlar': ['GK m. 31, GY m. 375/1-ç ve GGT (GKAİ) Seri No: 3 m. 4/A-2 gereği tüm yurt dışı ve yurt '
                  'içi girdi/işleme maliyetleri toplanır',
                  'Gümrük kıymeti = 100.000 + 10.000 + 3.000 + 7.000 + 7.000 + 10.000 + 5.000 + 10.000 + '
                  '8.000 = 160.000 TL'],
      'sonuc_metin': '160.000 TL (e şıkkı)',
      'dayanak': 'GK m. 31; GY m. 375/1-ç; GGT (Gümrük Kontrolü Altında İşleme) Seri No: 3 m. 4/A-2',
      'guncel_kural_farki': '',
      'notlar': 'GGT Seri No: 3 m. 4/A-2 kapsamında satın alma komisyonu ve KDV dahil yurt içi kulp dahil '
                'tüm maliyetler gümrük vergisine esas kıymete dahil edilmiştir (KDV matrahı aşamasında '
                "KDV'si ödenmiş yurt içi girdiler YMM raporu ile düşülebilir)."},
 72: {'konu': 'Kısmi muafiyet suretiyle geçici ithalat (%3/ay) — gözetim ve dampinge karşı vergi',
      'siklar': {'a': 3996, 'b': 7725, 'c': 46350, 'd': 211150, 'e': 257500},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ["Çin'den forklift (8427.10.10.00.00): CIF 20.000 USD, Net 25.000 kg, Brüt 26.000 kg",
                  '6 aylık kısmi muafiyetli geçici ithalat izni',
                  'Gözetim kıymeti: 2 USD/kg; Dampinge karşı vergi (ADV) %20',
                  'GV %10, İGV %20, KDV %1; 1 USD = 10 TL'],
      'adimlar': ["GK m. 133/1 uyarınca serbest dolaşıma girseydi alınacak vergilerin her ay için %3'ü "
                  'hesaplanır',
                  'Gözetim kıymeti (net 25.000 kg × 2 USD) = 50.000 USD × 10 TL = 500.000 TL (> CIF 200.000 '
                  'TL)',
                  'GV = 50.000 TL; İGV = 100.000 TL; ADV = 100.000 TL; KDV = (500.000 + 250.000) × %1 = '
                  '7.500 TL',
                  'Toplam vergi = 50.000 + 100.000 + 100.000 + 7.500 = 257.500 TL',
                  'Aylık %3 = 257.500 × %3 = 7.725 TL; 6 aylık toplam = 7.725 × 6 = 46.350 TL'],
      'sonuc_metin': '46.350 TL (c şıkkı)',
      'dayanak': 'GK m. 133/1; KDVK m. 21',
      'guncel_kural_farki': '',
      'notlar': "Soruda gözetim 'GK 2-$/Kg' olarak verilmiş ve kaynak çözüm net ağırlık (25.000 kg) esas "
                "almıştır (brüt 26.000 kg ile 48.204 TL çıkar, şıklarda yoktur). Kaynak çözümde '128.750 * "
                "%3 = 7,725 TL' yazım hatası vardır; doğru ifade 257.500 × %3 = 7.725 TL'dir."},
 73: {'konu': 'GK m. 75 lehe vergi oranı (tarımsal mali yük istisnası) + kıymet unsurları',
      'siklar': {'a': 16350, 'b': 23500, 'c': 23750, 'd': 27000, 'e': 27500},
      'beklenen': 'c',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["Çin'den badem (0802.12.90.00.00): Net 25.000 kg (25 ton), Brüt 26.000 kg",
                  'FOB 50.000 USD, Navlun 8.000 USD, Sigorta 2.000 USD',
                  "Satıcı komisyoncusuna %10 satış komisyonu (5.000 USD); ABD'den bedelsiz özel ambalaj "
                  '(10.000 USD)',
                  'Geç teslim %10 sözleşme cezası (temerrüt faizi)',
                  'Tescil (01.05.2022): GV %10, EMY 800 USD/ton; vergi ödenmeden (04.05.2022) GV %5, EMY 500 '
                  'USD/ton'],
      'adimlar': ['Satış komisyonu (5.000 USD) ve özel ambalaj (10.000 USD) kıymete eklenir; geç teslim '
                  'cezası indirilmez',
                  'Gümrük kıymeti = 50.000 + 8.000 + 2.000 + 10.000 + 5.000 = 75.000 USD',
                  'GK m. 75/1 gereği tarımsal mali yükler hariç lehe oran uygulanır: GV %5, EMY tescil '
                  'tarihindeki 800 USD/ton',
                  'GV = 75.000 × %5 = 3.750 USD; EMY = 25 ton × 800 USD = 20.000 USD',
                  'Toplam vergi = 3.750 + 20.000 = 23.750 USD'],
      'sonuc_metin': '23.750 USD (c şıkkı)',
      'dayanak': 'GK m. 75/1, m. 27/1-a',
      'guncel_kural_farki': '',
      'notlar': ''},
 74: {'konu': 'Gümrüklenmiş değer hesabı (yurt dışı demuraj ve kültür fonu ayrımı)',
      'siklar': {'a': 152537, 'b': 154537, 'c': 152480, 'd': 152516, 'e': 160237},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Fatura: 100.000 TL, Navlun: 10.000 TL, Sigorta: 3.000 TL, Yurt dışı demuraj: 2.000 TL',
                  'GV: %10, Kültür Fonu: %5, ÖTV: %20, KDV: %1'],
      'adimlar': ['CIF = 100.000 + 10.000 + 3.000 = 113.000 TL; GVM = CIF + 2.000 (y.dışı demuraj) = 115.000 '
                  'TL',
                  'GV = 115.000 × %10 = 11.500 TL; Kültür Fonu = 115.000 × %5 = 5.750 TL',
                  'ÖTV matrahı = 115.000 + 11.500 + 5.750 = 132.250 TL → ÖTV = 132.250 × %20 = 26.450 TL',
                  'KDV matrahı = 132.250 + 26.450 = 158.700 TL → KDV = 158.700 × %1 = 1.587 TL',
                  'Gümrüklenmiş değer (GK m. 3/26) = CIF (113.000) + GV (11.500) + ÖTV (26.450) + KDV '
                  '(1.587) = 152.537 TL (y.dışı demuraj ve kültür fonu hariç)'],
      'sonuc_metin': '152.537 TL (a şıkkı)',
      'dayanak': 'GK m. 3/26; 2009/32 s. Genelge; 5846 s. FSEK m. 44; ÖTVK m. 11; KDVK m. 21',
      'guncel_kural_farki': '',
      'notlar': "Kaynak çözümde KDV matrahı satırında '158.750 TL * %1 = 1.587 TL' yazım hatası vardır; "
                "doğru matrah 158.700 TL olup %1'i tam 1.587 TL'dir."},
 75: {'konu': 'Gümrük kıymeti — bedelsiz aksam/parça ve taşıması (GK m. 27/1-b)',
      'siklar': {'a': 56000, 'b': 56500, 'c': 59000, 'd': 60000, 'e': 60500},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["Japonya'dan 100 TV × FOB 500 USD = 50.000 USD",
                  'Japonya-Türkiye navlun ve sigorta: 5.000 USD',
                  "Çin'den satın alınıp Japonya'ya bedelsiz gönderilen aksam: 4.000 USD + taşıma: 1.000 USD",
                  "Türkiye'de tanıtım ve reklam kampanyası: 500 USD"],
      'adimlar': ['FOB = 100 × 500 = 50.000 USD; CIF = 50.000 + 5.000 = 55.000 USD',
                  'Yurt dışından alınıp üreticiye bedelsiz gönderilen aksam (4.000 USD) ve taşıması (1.000 '
                  'USD) kıymete eklenir',
                  "Türkiye'de yapılan reklam gideri (500 USD) kıymete eklenmez (GY m. 45)",
                  'Gümrük kıymeti = 55.000 + 4.000 + 1.000 = 60.000 USD'],
      'sonuc_metin': '60.000 USD (d şıkkı)',
      'dayanak': 'GK m. 27/1-b-i, m. 27/1-e; GY m. 43, m. 45',
      'guncel_kural_farki': '',
      'notlar': ''},
 76: {'konu': 'Gümrük kıymetine dahil edilmeyecek giderler (çoğaltma hakkı, ithal sonrası montaj, pazarlama)',
      'siklar': {'a': 509000, 'b': 510000, 'c': 519000, 'd': 520000, 'e': 525000},
      'beklenen': 'a',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["Hindistan'dan FOB 500.000 USD, nakliye 8.000 USD, sigorta 1.000 USD",
                  "Türkiye'de çoğaltma hakkı royaltisi: 10.000 USD",
                  "İthal sonrası İzmir'de montaj (ayrı faturalandırılacak): 1.000 USD",
                  'Kendi adına pazarlama/reklam: 5.000 USD'],
      'adimlar': ['Çoğaltma hakkı (10.000 USD), ithal sonrası ayrı faturalı montaj (1.000 USD) ve pazarlama '
                  '(5.000 USD) kıymete eklenmez',
                  'Gümrük kıymeti = 500.000 + 8.000 + 1.000 = 509.000 USD'],
      'sonuc_metin': '509.000 USD (a şıkkı)',
      'dayanak': 'GK m. 27/1-e, m. 28/1-b, m. 28/1-d; GY m. 45, m. 56/4',
      'guncel_kural_farki': '',
      'notlar': ''},
 77: {'konu': 'Gümrük kıymeti — satış koşulu olan ticari marka ve dağıtım/tekrar satış royaltisi',
      'siklar': {'a': 5000, 'b': 6000, 'c': 7000, 'd': 8000, 'e': 13000},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["ABD'den 1.000 adet spor çanta, birim CIF 5 USD (toplam 5.000 USD)",
                  'Satış koşulu: 2 USD/adet ticari marka lisansı + 1 USD/adet dağıtım ve tekrar satış hakkı '
                  'lisansı',
                  'Çoğaltma hakkı ödemesi: toplam 5.000 USD'],
      'adimlar': ['CIF = 1.000 × 5 = 5.000 USD',
                  'Ticari marka lisansı (2 USD/adet) ve satış koşulu olan dağıtım/tekrar satış lisansı (1 '
                  'USD/adet) eklenir: 1.000 × 3 = 3.000 USD',
                  'Çoğaltma hakkı (5.000 USD) hiçbir durumda kıymete eklenmez (GK m. 28/1-d)',
                  'Gümrük kıymeti = 5.000 + 3.000 = 8.000 USD'],
      'sonuc_metin': '8.000 USD (d şıkkı)',
      'dayanak': 'GK m. 27/1-c, m. 28/1-d; GY m. 56/4-5',
      'guncel_kural_farki': '',
      'notlar': ''},
 78: {'konu': "Toplam ithalat vergileri — satın alma komisyonu, bedelsiz malzeme ve Türkiye'deki planlar",
      'siklar': {'a': 420000, 'b': 452000, 'c': 455200, 'd': 466200, 'e': 471200},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ["Çin'den elektronik eşya: CIF 90.000 USD",
                  "Türkiye'de alınan planlar (dahili vergisi ödenmiş): 5.000 USD",
                  "Çin'de temsilciye ödenen satın alma komisyonu: 1.000 USD",
                  "Çin'den tedarik edilip üreticiye bedelsiz gönderilen malzeme: 10.000 USD",
                  'Gümrük müşaviri: 1.000 TL (KDV dahil); GV %10, ÖTV %20, KDV %10; 1 USD = 10 TL'],
      'adimlar': ["Gümrük kıymeti = 90.000 (CIF) + 10.000 (Çin'den bedelsiz malzeme) = 100.000 USD",
                  'GV = 100.000 × %10 = 10.000 USD',
                  "Satın alma komisyonu (1.000 USD) GVM'ye girmez ama vergilendirilmemiş gider olarak ÖTV ve "
                  "KDV matrahına girer; Türkiye'deki planlar (dahili vergili) ve KDV'li müşavir ücreti "
                  'girmez',
                  'ÖTV matrahı = 100.000 + 10.000 + 1.000 = 111.000 USD → ÖTV (%20) = 22.200 USD',
                  'KDV matrahı = 111.000 + 22.200 = 133.200 USD → KDV (%10) = 13.320 USD',
                  'Toplam vergi = (10.000 + 22.200 + 13.320) × 10 = 455.200 TL'],
      'sonuc_metin': '455.200 TL (c şıkkı)',
      'dayanak': 'GK m. 27/1-b-i, 27/1-b-iv, 28/1-e; ÖTVK m. 11/3; KDVK m. 21/a-b-c',
      'guncel_kural_farki': '',
      'notlar': ''},
 79: {'konu': 'GK m. 234/1-b ve 234/3 — kendiliğinden bildirimde KDV para cezası',
      'siklar': {'a': 1000, 'b': 3000, 'c': 4500, 'd': '241/1 uygulanır.', 'e': 30000},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['2021 yılı SDG beyannamesinde kıymet sehven eksik beyan edilmiş',
                  "GV'den muaf eşyada noksan KDV: 10.000 TL",
                  'İdare tespit etmeden önce yükümlü kendiliğinden bildirmiş'],
      'adimlar': ['GK m. 234/1-b uyarınca kıymet noksanlığı cezası = 10.000 × 3 = 30.000 TL',
                  'GK m. 234/3 uyarınca idarenin tespitinden önce kendiliğinden bildirimde ceza %10 '
                  'nispetinde uygulanır',
                  'Uygulanacak ceza = 30.000 × %10 = 3.000 TL'],
      'sonuc_metin': '3.000 TL (b şıkkı)',
      'dayanak': 'GK m. 234/1-b, m. 234/3; 3065 sayılı KDVK m. 51',
      'guncel_kural_farki': '',
      'notlar': ''},
 80: {'konu': 'Gümrük kıymeti — 3. ülkedeki patent sahibine royalti vs montaj ve üretim planı',
      'siklar': {'a': 750, 'b': 850, 'c': 1350, 'd': 1750, 'e': 2350},
      'beklenen': 'b',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["ABD'den 10 adet demonte makine, toplam CIF 750 USD",
                  'Satıcının talebiyle 3. ülkedeki patent sahibine royalti: 10 USD/adet',
                  'İthal sonrası montaj teknisyeni: 500 USD',
                  "Makinelerin Türkiye'de üretilmesi için plan/tasarım royaltisi: 1.000 USD"],
      'adimlar': ['Satıcının talebiyle ödenen patent royaltisi satış koşulu olduğundan eklenir: 10 × 10 = '
                  '100 USD',
                  "İthal sonrası montaj (500 USD) ve Türkiye'de üretim/çoğaltma plan royaltisi (1.000 USD) "
                  'eklenmez',
                  'Gümrük kıymeti = 750 + 100 = 850 USD'],
      'sonuc_metin': '850 USD (b şıkkı)',
      'dayanak': 'GK m. 27/1-c, m. 28/1-b, m. 28/1-d; GY m. 56',
      'guncel_kural_farki': '',
      'notlar': ''},
 81: {'konu': 'Bedelsiz/eski model araç ithali — KDV ve diplomatik indirim + amortisman',
      'siklar': {'a': 27000, 'b': 31500, 'c': 32400, 'd': 35000, 'e': 36000},
      'beklenen': 'b',
      'birim': 'EUR',
      'tol': 0.5,
      'veriler': ["Diplomatik pasaportlu kamu görevlisi, 2020 model araç (2020'de alınıp 2022'de ithal)",
                  '%10 KDV dahil fiyat: 55.000 EUR; %10 diplomatik indirim (tüm unsurlar faturada ayrı)',
                  'Navlun ve sigorta ihmal'],
      'adimlar': ['KDV hariç fiyat = 55.000 / 1,10 = 50.000 EUR',
                  '%10 diplomatik indirim sonrası alış fiyatı = 50.000 × 0,90 = 45.000 EUR',
                  'Amortisman (model yılı 2020 hariç): 2021 (%20) + 2022 (%10) = %30 → 45.000 × %30 = 13.500 '
                  'EUR',
                  'Vergilere esas kıymet = 45.000 − 13.500 = 31.500 EUR'],
      'sonuc_metin': '31.500 EUR (b şıkkı)',
      'dayanak': 'GK m. 24; 2009/15481 s. Karar; 2025/06 sayılı Genelge (ilk yıl %20, sonraki yıllar %10, 6 '
                 'yaşa kadar)',
      'guncel_kural_farki': '',
      'notlar': ''},
 82: {'konu': 'Sigara ÖTV hesabı (ÖTVK III-B: nispi, asgari maktu ve maktu vergi)',
      'siklar': {'a': 7200, 'b': 16000, 'c': 16900, 'd': 18000, 'e': 18900},
      'beklenen': 'e',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['24.02 GTİP: 1.000 paket × 20 adet = 20.000 adet sigara, CIF 8.000 TL',
                  'Perakende satış fiyatı: 30 TL/paket (toplam 30.000 TL)',
                  'GV %50, Nispi ÖTV %60, Asgari Maktu 0,80 TL/adet, Maktu 0,90 TL/paket'],
      'adimlar': ['Nispi ÖTV (perakende satış fiyatı üzerinden) = (1.000 × 30) × %60 = 18.000 TL',
                  'Asgari Maktu ÖTV = 20.000 adet × 0,80 TL = 16.000 TL',
                  'max(Nispi, AMV) = max(18.000, 16.000) = 18.000 TL',
                  'Maktu ÖTV = 1.000 paket × 0,90 TL = 900 TL',
                  'Toplam ÖTV = 18.000 + 900 = 18.900 TL'],
      'sonuc_metin': '18.900 TL (e şıkkı)',
      'dayanak': '4760 sayılı ÖTVK m. 11/2-b, m. 12 (III sayılı liste B cetveli)',
      'guncel_kural_farki': 'Hesaplama yöntemi [maktu + max(nispi, asgari maktu)] güncel mevzuatta aynen '
                            'geçerlidir; sorudaki nispi (%60), asgari maktu (0,80 TL) ve maktu (0,90 TL) '
                            'değerleri dönem tutarları olup 6 aylık dönemlerde güncellenmektedir.',
      'notlar': ''},
 83: {'konu': 'Viski ÖTV hesabı (ÖTVK III-A: nispi vs saf alkol litresi başına asgari maktu)',
      'siklar': {'a': 50, 'b': 180, 'c': 230, 'd': 240, 'e': 450},
      'beklenen': 'b',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['22.08 GTİP viski: %40 alkol, 0,75 L (1 şişe), CIF 10 USD (1 USD = 10 TL → 100 TL)',
                  'Nispi ÖTV: %50, Asgari Maktu: 600 TL/litre (saf alkol litresi başına)',
                  'Diğer vergiler ihmal'],
      'adimlar': ['Nispi ÖTV = 100 TL × %50 = 50 TL',
                  'Asgari Maktu ÖTV = 0,75 L × %40 × 600 TL/L = 180 TL',
                  'Asgari maktudan az olmamak üzere nispi vergi uygulanır → max(50, 180) = 180 TL'],
      'sonuc_metin': '180 TL (b şıkkı)',
      'dayanak': '4760 sayılı ÖTVK m. 11-12; ÖTV (III) Sayılı Liste Uygulama Genel Tebliği (III/B/1.4)',
      'guncel_kural_farki': 'Güncel uygulamada 22.08 yüksek alkollü içkilerde nispi ÖTV oranı %0 olup '
                            'doğrudan saf alkol litresi üzerinden AMV uygulanır (sorudaki verilerle de AMV '
                            'daha yüksek olduğundan sonuç 180 TL değişmez; AMV tutarı 6 aylık dönemlerde '
                            'güncellenmektedir).',
      'notlar': "Kaynak çözümde CIF satırı sehven '10 TL' ve '%50' oranı 'G.V.' olarak yazılmıştır; AMV "
                'hesabı (180 TL) doğrudur.'},
 84: {'konu': 'Saat ithalatında Min-Max maktu sınırlı nispi GV + İGV',
      'siklar': {'a': 1000, 'b': 1450, 'c': 2500, 'd': 5000, 'e': 6500},
      'beklenen': 'c',
      'birim': 'EUR',
      'tol': 0.5,
      'veriler': ['91.02 GTİP saat: 5.000 adet × 2 EUR = 10.000 EUR',
                  'GV: %4,5 MIN 0,3 EUR/Adet MAX 0,8 EUR/Adet',
                  'İGV: %10'],
      'adimlar': ['Nispi GV = 10.000 × %4,5 = 450 EUR',
                  'Minimum maktu GV = 5.000 × 0,3 = 1.500 EUR; Maximum maktu GV = 5.000 × 0,8 = 4.000 EUR',
                  'Nispi (450) < Min (1.500) olduğundan uygulanacak GV = 1.500 EUR',
                  'İGV = 10.000 × %10 = 1.000 EUR',
                  'Toplam GV + İGV = 1.500 + 1.000 = 2.500 EUR'],
      'sonuc_metin': '2.500 EUR (c şıkkı)',
      'dayanak': '3350 s. İthalat Rejimi Kararı Ek II Sayılı Liste; 3351 s. İGV Kararı',
      'guncel_kural_farki': '',
      'notlar': ''},
 85: {'konu': 'Gümrük kıymeti (EXW, GK 27/28 unsurları)',
      'siklar': {'a': 105500, 'b': 106000, 'c': 106500, 'd': 108500, 'e': 111500},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['EXW eşya bedeli: 80.000 USD (içinde ayrı gösterilen ve alıcı lehine düşülen 1.000 USD '
                  'ihraç ülkesi dahili vergisi var)',
                  'Satıcının üçüncü kişiye (Y) borcunun üstlenilmesi: 20.000 USD',
                  'ABD fabrika-liman ara nakliye: 500 USD; İzmir limanına navlun: 900 USD; sigorta: 100 USD',
                  'Satış komisyonu: 3.000 USD; ihraç limanı demuraj: 500 USD',
                  "Sözleşme koşulu eğitim gideri: 1.000 USD; Japonya'dan bedelsiz sağlanan kumanda paneli: "
                  '1.500 USD',
                  'İthalattan sonra montaj: 5.000 USD; TR boşaltma limanı demuraj: 500 USD',
                  'Antrepo ardiyesi: tescil öncesi 500 TL + tescil sonrası 500 TL; tescil öncesi fazla '
                  'mesai: 500 TL',
                  'Gümrük müşaviri: 1.000 TL; boşaltma limanı-Ankara nakliye: 5.000 TL; Kur: 1 USD = 1 TL'],
      'adimlar': ['İhraç ülkesi dahili vergisi faturada ayrı gösterilip alıcı lehine düşüldüğünden net eşya '
                  'bedeli = 80.000 - 1.000 = 79.000 USD (GY 45/1-b).',
                  'Satıcı borcunun ödenmesi (+20.000), yurt dışı ara nakliye (+500), navlun+sigorta '
                  '(+1.000), satış komisyonu (+3.000), ihraç limanı demurajı (+500), satış koşulu eğitim '
                  "(+1.000) ve Japonya'dan sağlanan kumanda paneli (+1.500) kıymete eklenir.",
                  "İthalattan sonra montaj (5.000), Türkiye'de demuraj (500), ardiye (500+500), fazla mesai "
                  '(500), müşavirlik (1.000) ve yurt içi nakliye (5.000) GK 28 gereği kıymete dahil edilmez.',
                  'Gümrük kıymeti = 79.000 + 20.000 + 500 + 1.000 + 3.000 + 500 + 1.000 + 1.500 = 106.500 '
                  'TL.'],
      'sonuc_metin': '106.500 TL (C)',
      'dayanak': '4458 s. GK m.24/3-a, m.27/1-a-b-e, m.28; GY m.45/1-b; 2009/32 sayılı Genelge',
      'guncel_kural_farki': '',
      'notlar': ''},
 86: {'konu': 'İthalatta KDV matrahı (KDVK 21)',
      'siklar': {'a': 107000, 'b': 107500, 'c': 107700, 'd': 108000, 'e': 110000},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Soru 85 gümrük kıymeti: 106.500 TL (diğer vergiler ihmal)',
                  "Türkiye'de boşaltma limanı demurajı: 500 USD (= 500 TL)",
                  'Beyanname tescil tarihine kadar ardiye: 500 TL (tescil sonrası 500 TL hariç)',
                  'Beyanname tescil öncesi fazla mesai ücreti: 500 TL',
                  'Gümrük müşaviri (1.000 TL), yurt içi nakliye (5.000 TL) ve ithalat sonrası montaj (5.000 '
                  'USD) hariç'],
      'adimlar': ['KDVK m.21/a uyarınca gümrük kıymeti = 106.500 TL.',
                  'KDVK m.21/c uyarınca beyanname tescil tarihine kadar yapılan ve vergilendirilmeyen '
                  'giderler eklenir: TR demuraj (+500), tescil öncesi ardiye (+500), tescil öncesi fazla '
                  'mesai (+500).',
                  "Gümrük müşavirliği (KDV'li hizmet), yurt içi nakliye (tescil sonrası/KDV'li), tescil "
                  'sonrası ardiye ve ithalattan sonra montaj KDV matrahına girmez.',
                  'KDV matrahı = 106.500 + 500 + 500 + 500 = 108.000 TL.'],
      'sonuc_metin': '108.000 TL (D)',
      'dayanak': '3065 s. KDVK m.21/a-c; 2009/32 sayılı Genelge',
      'guncel_kural_farki': '',
      'notlar': ''},
 87: {'konu': 'Gümrük kıymeti (EXW, ara nakliye, bağımsız test, antrepo)',
      'siklar': {'a': 5070000, 'b': 5080000, 'c': 5085000, 'd': 5100000, 'e': 5105000},
      'beklenen': 'a',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['5 adet tıbbi cihaz toplam EXW bedeli: 500.000 USD',
                  'Fabrikadan Şanghay limanı antreposuna ara nakliye: 2.000 USD',
                  'Satış sözleşmesinden bağımsız olarak (Y) firmasına ödenen test ücreti: 1.000 USD',
                  'Çin-İskenderun navlun ve sigorta: 5.000 USD',
                  'İskenderun antrepo kalış ücreti: 2.000 USD (500 USD tescil sonrası)',
                  'İskenderun-Konya yurt içi nakliye: 5.000 TL; Kur: 1 USD = 10 TL'],
      'adimlar': ['EXW bedel (500.000 USD) + yurt dışı ara nakliye (2.000 USD) + Çin-İskenderun navlun ve '
                  'sigorta (5.000 USD) = 507.000 USD (GK 27/1-e).',
                  'Satış sözleşmesinden bağımsız alıcı hesabına yapılan test ücreti (1.000 USD), antrepo '
                  'ardiyesi (2.000 USD) ve yurt içi nakliye (5.000 TL) gümrük kıymetine dahil edilmez.',
                  'TL karşılığı = 507.000 × 10 = 5.070.000 TL.'],
      'sonuc_metin': '5.070.000 TL (A)',
      'dayanak': '4458 s. GK m.24, m.27/1-e, m.28, m.30',
      'guncel_kural_farki': '',
      'notlar': ''},
 88: {'konu': 'İthalatta KDV matrahı (bağımsız test ve tescil öncesi antrepo)',
      'siklar': {'a': 5070000, 'b': 5080000, 'c': 5085000, 'd': 5095000, 'e': 5150000},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Soru 87 gümrük kıymeti: 507.000 USD (= 5.070.000 TL)',
                  'Sözleşmeden bağımsız test ücreti (tescil öncesi): 1.000 USD (= 10.000 TL)',
                  'İskenderun antrepo kalış ücreti: toplam 2.000 USD; tescil sonrası 500 USD -> tescil '
                  'öncesi 1.500 USD (= 15.000 TL)',
                  'İskenderun-Konya yurt içi nakliye (tescil sonrası): 5.000 TL; Kur: 1 USD = 10 TL'],
      'adimlar': ['Gümrük kıymeti = 507.000 USD = 5.070.000 TL.',
                  'Tescil öncesi yapılan ve vergilendirilmeyen bağımsız test ücreti (+1.000 USD = +10.000 '
                  'TL) ve tescil öncesi antrepo ardiyesi (+1.500 USD = +15.000 TL) KDVK 21/c gereği KDV '
                  'matrahına eklenir.',
                  'Tescil sonrası antrepo ücreti (500 USD) ve yurt içi nakliye (5.000 TL) KDV matrahına '
                  'dahil edilmez.',
                  'KDV matrahı = (507.000 + 1.000 + 1.500) × 10 = 509.500 × 10 = 5.095.000 TL.'],
      'sonuc_metin': '5.095.000 TL (D)',
      'dayanak': '3065 s. KDVK m.21/a-c',
      'guncel_kural_farki': '',
      'notlar': ''},
 89: {'konu': 'Kendi kendini taşıyan deniz taşıtının gümrük kıymeti',
      'siklar': {'a': 5000000, 'b': 5100000, 'c': 5130000, 'd': 5131000, 'e': 5141000},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['Dökme yük gemisi alış bedeli (Güney Kore): 5.000.000 USD',
                  'Yolculuk öncesi bakım ve servis hizmeti: 10.000 USD',
                  'Güney Kore-Türkiye akaryakıt masrafı: 100.000 USD',
                  'Liman hizmeti: 1.000 USD; personel gideri: 30.000 USD'],
      'adimlar': ['2008/24 sayılı Genelge uyarınca kendi kendini taşımak suretiyle gelen hava ve deniz '
                  "taşıtlarının Türkiye'deki giriş limanına kadar sarf ettikleri akaryakıt, o sefere mahsus "
                  'yer/liman hizmetleri ve personel giderleri nakliye gideri olarak kıymete eklenir.',
                  'Yolculuk öncesi bakım ve servis gideri (10.000 USD) bu kapsama girmediğinden kıymete '
                  'dahil edilmez.',
                  'Gümrük kıymeti = 5.000.000 + 100.000 + 1.000 + 30.000 = 5.131.000 USD.'],
      'sonuc_metin': '5.131.000 USD (D)',
      'dayanak': '4458 s. GK m.27/1-e; 2008/24 sayılı Genelge',
      'guncel_kural_farki': '',
      'notlar': ''},
 90: {'konu': 'Serbest bölgeden ithalatta gümrük kıymeti ve depolama gideri',
      'siklar': {'a': 13500, 'b': 14500, 'c': 15000, 'd': 15500, 'e': 16000},
      'beklenen': 'b',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ["(M.A) firmasının Tayvan'dan alış maliyeti: 10.000 USD EXW + 3.000 USD navlun/sigorta + "
                  '500 USD komisyoncu',
                  "(M.A)'nın Mersin Serbest Bölgesinden ithalatçı (B)'ye satış faturası: 15.500 USD",
                  'Satış faturasında ayrı gösterilen serbest bölge depolama masrafı: 1.000 USD'],
      'adimlar': ["(B) firmasının ithalatında Türkiye'ye ihraç amaçlı son satış olan serbest bölge satış "
                  "fiyatı (15.500 USD) satış bedeli yöntemine esas alınır; (M.A)'nın önceki alış maliyetleri "
                  'esas alınmaz.',
                  'GK m.161/1 uyarınca serbest bölgede kalış süreleri içinde depolanma ve muhafaza '
                  'masrafları fiilen ödenen fiyattan ayrı gösterildiği için gümrük kıymetine dahil edilmez '
                  've fiyattan düşülür.',
                  'Gümrük kıymeti = 15.500 - 1.000 = 14.500 USD.'],
      'sonuc_metin': '14.500 USD (B)',
      'dayanak': '4458 s. GK m.24, m.161/1',
      'guncel_kural_farki': '',
      'notlar': ''},
 91: {'konu': 'Gözetim kıymetinde vergiler dahil toplam ödeme',
      'siklar': {'a': 1250, 'b': 1254, 'c': 1270, 'd': 1300, 'e': 1320},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Miktar: 10 adet; gerçek CIF birim kıymet: 95 USD (toplam fiili ödeme 950 USD)',
                  'Gözetim birim kıymeti: 100 USD (beyan edilen gümrük kıymeti 1.000 USD)',
                  'Gümrük Vergisi: %10; KDV: %20; Kur: 1 USD = 1 TL'],
      'adimlar': ['Vergiler gözetim kıymeti (1.000 TL) üzerinden hesaplanır.',
                  'Gümrük Vergisi = 1.000 × %10 = 100 TL.',
                  'KDV matrahı = 1.000 + 100 = 1.100 TL -> KDV = 1.100 × %20 = 220 TL.',
                  'Firmanın fiilen ödediği eşya bedeli (950 TL) + GV (100 TL) + KDV (220 TL) = 1.270 TL.'],
      'sonuc_metin': '1.270 TL (C)',
      'dayanak': 'İthalatta Gözetim Uygulanması Hakkında Mevzuat; 3065 s. KDVK m.21',
      'guncel_kural_farki': '',
      'notlar': '7846 sayılı CB Kararı gereği gözetim farkı (50 TL + 5 TL GV) üzerinden ödenen 11 TL KDV '
                'indirilemez ancak firmanın nakden ödediği toplam tutar (1.270 TL) değişmez.'},
 92: {'konu': 'Gümrük kıymeti (alıcı destekleri, yurt içi yazılım, reklam, montaj, test)',
      'siklar': {'a': 5032000, 'b': 5033000, 'c': 5037000, 'd': 5042000, 'e': 5047000},
      'beklenen': 'a',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['100 adet tekstil makinesi CIF İstanbul fatura bedeli: 5.000.000 USD',
                  'Üreticinin aldığı 30.000 USD girdinin alıcı tarafından üreticiye ödenen yarısı: 15.000 '
                  'USD',
                  "Tayvan'dan alınıp üreticiye bedelsiz verilen kontrol panelleri: 10.000 USD",
                  "Türkiye'den tedarik edilip ücretsiz gönderilen yazılım: 10.000 USD",
                  "Hindistan'dan teknik donanım (alıcı ödedi): 7.000 USD; yazılım (üretici ödedi): 8.000 USD",
                  'Türkiye satış reklam/tanıtım: 10.000 USD; ithalat sonrası montaj: 5.000 USD; ithalat '
                  'sonrası bağımsız test: 1.000 USD'],
      'adimlar': ['Esas CIF bedel = 5.000.000 USD.',
                  "Alıcının ayrıca üreticiye ödediği girdi payı (+15.000), Tayvan'dan bedelsiz sağlanan "
                  "kontrol panelleri (+10.000) ve Hindistan'dan alıcı tarafından karşılanan teknik donanım "
                  '(+7.000) GK 24/3-a ve GK 27/1-b-i gereği kıymete eklenir.',
                  "Türkiye'de tedarik edilen yazılım (10.000, GK 27/1-b-iv), üretici tarafından karşılanan "
                  "yazılım (8.000, CIF fiyata dahil), Türkiye'deki reklam (10.000), ithalat sonrası montaj "
                  '(5.000, GK 28/1-b) ve ithalat sonrası bağımsız test (1.000) kıymete eklenmez.',
                  'Gümrük kıymeti = 5.000.000 + 15.000 + 10.000 + 7.000 = 5.032.000 USD.'],
      'sonuc_metin': '5.032.000 USD (A)',
      'dayanak': '4458 s. GK m.24/3-a, m.27/1-b, m.28/1-b',
      'guncel_kural_farki': '',
      'notlar': ''},
 93: {'konu': 'Motorlu araç distribütörü ithalatında ödenecek vergiler (ÖTV II sayılı liste)',
      'siklar': {'a': 16000, 'b': 19000, 'c': 22000, 'd': 27500, 'e': 32800},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Motorlu araç ticareti yapan distribütör, satmak üzere 1 adet 87.03 araç ithal ediyor',
                  'Gümrük kıymeti: 50.000 USD; Kur: 1 USD = 1 TL',
                  'GV: %10; İGV: %10; ÖTV: %15; KDV: %20'],
      'adimlar': ['4760 s. ÖTVK m.1/1-b ve m.2/1-b uyarınca motorlu araç ticareti yapanların satmak amacıyla '
                  "kayıt ve tescile tabi 87.03 aracı ithal etmeleri 'ilk iktisap' sayılmaz; ithalatta ÖTV "
                  'alınmaz (ÖTV = 0 TL).',
                  'GV = 50.000 × %10 = 5.000 TL.',
                  'İGV = 50.000 × %10 = 5.000 TL.',
                  'KDV matrahı = 50.000 + 5.000 + 5.000 = 60.000 TL -> KDV = 60.000 × %20 = 12.000 TL.',
                  'Toplam ödenecek vergiler = 5.000 + 5.000 + 12.000 = 22.000 TL.'],
      'sonuc_metin': '22.000 TL (C)',
      'dayanak': '4760 s. ÖTVK m.1/1-b, m.2/1-b; 3065 s. KDVK m.21',
      'guncel_kural_farki': '',
      'notlar': ''},
 94: {'konu': 'Gümrük kıymeti (finansman faizi ve önceki yıl özel indirimi)',
      'siklar': {'a': 90000, 'b': 91500, 'c': 100000, 'd': 101500, 'e': 110000},
      'beklenen': 'c',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['Eşyanın toplam satış bedeli: 100.000 USD',
                  '3 ay gecikmeli ödeme için yazılı anlaşmayla İngiltere cari faiz oranı (%6/yıl) üzerinden '
                  'ayrı gösterilen faiz: 1.500 USD (toplam fatura 101.500 USD)',
                  'Önceki yılki satışlara istinaden tanınan özel indirim: 10.000 USD'],
      'adimlar': ['GK m.28/1-c ve GY m.51/1-c uyarınca yazılı finansman anlaşmasına dayanan, fiyattan ayrı '
                  'gösterilen ve finansman ülkesi cari faiz oranını aşmayan 1.500 USD faiz kıymete dahil '
                  'edilmez.',
                  "Önceki yıl satışlarına dayalı 10.000 USD'lik özel indirim, bu sevkiyata özgü mutat "
                  'iskonto olmadığından gümrük kıymetinden düşülemez (GY m.45).',
                  'Gümrük kıymeti = 100.000 USD.'],
      'sonuc_metin': '100.000 USD (C)',
      'dayanak': '4458 s. GK m.28/1-c; GY m.45, m.51/1-c',
      'guncel_kural_farki': '',
      'notlar': ''},
 95: {'konu': 'Gümrük kıymeti (yeniden satış net kârından satıcıya hasıla payı)',
      'siklar': {'a': 10700, 'b': 11000, 'c': 11700, 'd': 12900, 'e': 15250},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['FOB bedel: 10.000 USD; yurt dışı navlun ve sigorta: 1.000 USD (Kur: 1 USD = 1 TL)',
                  'Yurt içi taşıma: 200 TL; yeniden satış elleçleme: 500 TL; ambalajlama: 500 TL',
                  'Tekrar satış fiyatı: 15.000 TL (vergiler ihmal)',
                  "Sözleşme gereği tüm giderler düşüldükten sonra net kârın %25'i satıcıya ödenecek"],
      'adimlar': ['Başlangıç CIF bedeli = 10.000 + 1.000 = 11.000 TL.',
                  'İşlemle ilgili toplam giderler = 10.000 + 1.000 + 200 + 500 + 500 = 12.200 TL.',
                  'Net kâr = 15.000 - 12.200 = 2.800 TL.',
                  'Satıcıya aktarılacak hasıla payı = 2.800 × %25 = 700 TL (GK m.27/1-d gereği kıymete '
                  'eklenir).',
                  'Nihai gümrük kıymeti = 11.000 + 700 = 11.700 TL.'],
      'sonuc_metin': '11.700 TL (C)',
      'dayanak': '4458 s. GK m.27/1-d, m.27/1-e',
      'guncel_kural_farki': '',
      'notlar': ''},
 96: {'konu': 'Gümrük kıymeti (EXW, ihracat kotası, özel ambalaj, marka lisansı)',
      'siklar': {'a': 580500, 'b': 605500, 'c': 630500, 'd': 631000, 'e': 631500},
      'beklenen': 'c',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['50.000 adet spor kıyafeti × 10 USD (EXW Hindistan) = 500.000 USD',
                  'Fabrika-ihraç limanı nakliye: 500 USD; Hindistan-İstanbul deniz taşıması (sigorta dahil): '
                  '5.000 USD; İstanbul-Ankara taşıma: 2.500 TL',
                  "Sevkiyat öncesi Hindistan'da özel şirkete ödenen analiz/inceleme ücreti: 1.000 USD",
                  'İhracat kotası ücreti (satış koşulu): 50.000 × 1 USD = 50.000 USD',
                  'Özel ambalaj (ayrıca fatura edilen): 50.000 × 1 USD = 50.000 USD',
                  "Marka lisans ücreti (satış sözleşmesi gereği ABD'deki Y'ye): 50.000 × 0,50 USD = 25.000 "
                  'USD',
                  'Gümrük Laboratuvarı tahlil: 2.000 TL; tescil öncesi tahliye: 1.000 TL; tescil öncesi '
                  'memur yolluğu: 3.000 TL; Kur: 1 USD = 1 TL'],
      'adimlar': ['Eşya bedeli (500.000) + yurt dışı ara nakliye (500) + deniz taşıması/sigorta (5.000) + '
                  'satış koşulu ihracat kotası (50.000) + özel ambalaj (50.000) + marka lisansı (25.000) '
                  'kıymete dahildir.',
                  'Alıcının kendi hesabına yaptırdığı sevkiyat öncesi analiz/inceleme (1.000), '
                  'İstanbul-Ankara taşıma (2.500), tahlil ücreti (2.000), tescil öncesi tahliye (1.000) ve '
                  'memur yolluğu (3.000) kıymete girmez.',
                  'Gümrük kıymeti = 500.000 + 500 + 5.000 + 50.000 + 50.000 + 25.000 = 630.500 TL.'],
      'sonuc_metin': '630.500 TL (C)',
      'dayanak': '4458 s. GK m.24/3-a, m.27/1-a-c-e, m.28',
      'guncel_kural_farki': '',
      'notlar': "Kaynak çözümde 1.000 USD'lik mahallinde analiz/inceleme ücreti 'satın alma komisyonu' "
                'şeklinde adlandırılmışsa da hukuki nitelikçe alıcı hesabına yapılan kalite kontrol/inceleme '
                "gideridir; her iki durumda da GK'ye girmez, KDV matrahına girer."},
 97: {'konu': 'İthalatta KDV matrahı (tescil öncesi analiz, tahliye, memur yolluğu)',
      'siklar': {'a': 584500, 'b': 610500, 'c': 631500, 'd': 635500, 'e': 636500},
      'beklenen': 'd',
      'birim': 'TL',
      'tol': 0.5,
      'veriler': ['Soru 96 gümrük kıymeti: 630.500 TL (diğer vergiler ihmal)',
                  'Sevkiyat öncesi analiz/inceleme ücreti: 1.000 USD (= 1.000 TL)',
                  'Beyanname tescil öncesi tahliye ücreti: 1.000 TL',
                  'Beyanname tescil öncesi memur yolluğu: 3.000 TL',
                  'Gümrük Laboratuvarı tahlil (2.000 TL, tescil sonrası) ve İstanbul-Ankara nakliye (2.500 '
                  'TL) hariç'],
      'adimlar': ['Gümrük kıymeti = 630.500 TL (KDVK 21/a).',
                  'Beyanname tesciline kadar yapılan ve vergilendirilmeyen giderler eklenir (KDVK 21/c): '
                  'sevkiyat öncesi analiz (+1.000), tescil öncesi tahliye (+1.000), tescil öncesi memur '
                  'yolluğu (+3.000).',
                  'Tescil sonrası yapılan Gümrük Laboratuvarı tahlil ücreti (2.000 TL) ve İstanbul-Ankara '
                  'nakliye (2.500 TL) KDV matrahına dahil edilmez.',
                  'KDV matrahı = 630.500 + 1.000 + 1.000 + 3.000 = 635.500 TL.'],
      'sonuc_metin': '635.500 TL (D)',
      'dayanak': '3065 s. KDVK m.21/a-c',
      'guncel_kural_farki': '',
      'notlar': ''},
 98: {'konu': 'Aynı eşyanın satış bedeli yöntemi — miktar düzeltmesi',
      'siklar': {'a': 13000, 'b': 15000, 'c': 19500, 'd': 21000, 'e': 24000},
      'beklenen': 'c',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['İthal edilen miktar: 300 adet (beyan: 50 USD/adet, satış bedeli yöntemi uygulanamıyor)',
                  'Emsal ithalat (B firması): aynı ticari düzeyde 200 adet için 70 USD/adet',
                  'Satıcının geçerli fiyat listesi: 1-100 adet -> 80 USD; 101-200 adet -> 70 USD; 201+ adet '
                  '-> 65 USD'],
      'adimlar': ['GK m.25/2-a ve GY m.46 uyarınca aynı eşyanın satış bedeli yönteminde farklı miktarlar '
                  'için nesnel ve kanıtlanabilir verilere (satıcının geçerli fiyat listesine) göre düzeltme '
                  'yapılır.',
                  "300 adet ithalat '201 adet ve üstü' dilimine girdiğinden birim kıymet 65 USD olarak "
                  'belirlenir.',
                  'Toplam gümrük kıymeti = 300 × 65 = 19.500 USD.'],
      'sonuc_metin': '19.500 USD (C)',
      'dayanak': '4458 s. GK m.25/2-a; GY m.46',
      'guncel_kural_farki': '',
      'notlar': ''},
 99: {'konu': 'Kullanılmış araç ithalatında amortisman indirimi (fatura yılı > model yılı + 1)',
      'siklar': {'a': 4000, 'b': 5000, 'c': 6000, 'd': 7000, 'e': 8000},
      'beklenen': 'd',
      'birim': 'USD',
      'tol': 0.5,
      'veriler': ['GK m.167 yurda kesin dönüş kapsamında 1 adet kullanılmış araç',
                  'Model yılı: 2018; kullanılmış satın alma (fatura) yılı: 2020; ithalat yılı: 2023',
                  '2020 tarihli fatura kıymeti: 10.000 USD'],
      'adimlar': ['Model yılı (2018) ile fatura yılı (2020) arasında 1 yıldan fazla fark bulunduğundan araç '
                  'kullanılmış olarak satın alınmıştır; ilk yıl %20 indirimi uygulanmaz.',
                  '2025/06 sayılı Genelge ve 15.02.2013/03051 sayılı tasarruflu yazı uyarınca fatura yılı '
                  '(2020) için amortisman yapılmaz; takip eden her yıl (6 yaş dahil) için %10 amortisman '
                  'düşülür (aracın yaşı 2023 - 2018 = 5 ≤ 6).',
                  'Amortisman: 2021 (%10) + 2022 (%10) + 2023 (%10) = toplam %30 -> 10.000 × %30 = 3.000 '
                  'USD.',
                  'Gümrük kıymeti = 10.000 - 3.000 = 7.000 USD.'],
      'sonuc_metin': '7.000 USD (D)',
      'dayanak': '4458 s. GK m.167; 2025/06 sayılı Genelge; 15.02.2013/03051 sayılı Tasarruflu Yazı',
      'guncel_kural_farki': '',
      'notlar': ''},
 100: {'konu': 'GK 234/1-b ve 234/3 (başka gümrükte tespit sonrası kendiliğinden bildirim)',
       'siklar': {'a': 7500, 'b': 11250, 'c': 12500, 'd': 25000, 'e': 75000},
       'beklenen': 'e',
       'birim': 'TL',
       'tol': 0.5,
       'veriler': ['(X) Gümrük Müdürlüğünde düşük kıymet beyanı nedeniyle 25.000 TL eksik vergi tespit '
                   'edilmiş',
                   'Aynı ticari işlem kapsamındaki diğer yarı sevkiyat (Y) Gümrük Müdürlüğünden ithal '
                   'edilmiş (25.000 TL eksik vergi)',
                   "Yükümlü, (X)'teki tespit üzerine (Y)'ye başvurarak GK m.234/3 talep etmiş"],
       'adimlar': ["GGM'nin 22.09.2014/2888552 sayılı yazısı gereğince başka gümrük idarelerinde son 6 ay "
                   'içinde aynı konudaki aykırılığa ilişkin tespit yapılmışsa GK m.234/3 (kendiliğinden '
                   'bildirim indirimi) uygulanmaz.',
                   'Bu nedenle (Y) Gümrük Müdürlüğü, GK m.234/1-b uyarınca vergi farkının 3 katı para cezası '
                   'uygular.',
                   'Ceza tutarı = 25.000 × 3 = 75.000 TL.'],
       'sonuc_metin': '75.000 TL (E)',
       'dayanak': '4458 s. GK m.234/1-b, m.234/3; GGM 22.09.2014/2888552 sayılı Yazı',
       'guncel_kural_farki': '',
       'notlar': 'Şıklardaki 7.500 TL güncel GK 234/3 oranına (%10), 11.250 TL ise 7190 s.K. öncesi eski '
                 'orana (%15) karşılık gelen çeldiricilerdir; 234/3 hiç uygulanmadığından doğru cevap 75.000 '
                 "TL'dir."},
 101: {'konu': 'Uzlaşılan idari para cezasında peşin ödeme indirimi',
       'siklar': {'a': 6000, 'b': 18000, 'c': 40000, 'd': 45000, 'e': 60000},
       'beklenen': 'e',
       'birim': 'TL',
       'tol': 0.5,
       'veriler': ['Uzlaşma sonucunda üzerinde uzlaşılan idari para cezası: 60.000 TL',
                   'Yükümlü 5326 s. Kabahatler Kanunu uyarınca peşin ödeme indirimi (%25) talep ediyor'],
       'adimlar': ['4458 s. GK m.244/6 ve Gümrük Uzlaşma Yönetmeliği m.23/1 uyarınca üzerinde uzlaşılan '
                   'cezalar hakkında 5326 sayılı Kabahatler Kanunu uyarınca ayrıca peşin ödeme indiriminden '
                   'yararlanılamaz.',
                   "Ödenecek tutar uzlaşılan tutarın tamamı olan 60.000 TL'dir."],
       'sonuc_metin': '60.000 TL (E)',
       'dayanak': '4458 s. GK m.244/6; Gümrük Uzlaşma Yönetmeliği m.23/1',
       'guncel_kural_farki': '',
       'notlar': ''},
 102: {'konu': 'Gümrük kıymeti (EXW, demuraj, satış komisyonu, özel kılıf, lisans)',
       'siklar': {'a': 51000, 'b': 58250, 'c': 54000, 'd': 54750, 'e': 55000},
       'beklenen': 'd',
       'birim': 'TL',
       'tol': 0.5,
       'veriler': ['1.000 adet el çantası × 50 USD (EXW Çin) = 50.000 USD',
                   'Fabrika-ihraç limanı nakliye: 250 USD; Çin-Mersin deniz taşıması (sigorta dahil): 500 '
                   'USD; Mersin-Ankara taşıma: 250 TL',
                   'İhraç limanı demurajı: 500 USD; Türkiye giriş limanı demurajı: 600 USD',
                   'Satıcı adına çalışan komisyoncuya satış komisyonu: 500 USD',
                   "(Y)'den alınıp bedelsiz gönderilen özel kılıf: 1.000 × 2 USD = 2.000 USD",
                   "Marka lisans ücreti (satış sözleşmesi gereği ABD'deki Z'ye): 1.000 × 1 USD = 1.000 USD",
                   'Laboratuvar tahlil: 3.000 TL; tescil öncesi tahliye: 1.000 TL; ardiye: tescil öncesi '
                   '1.000 TL + tescil sonrası 2.000 TL; Kur: 1 USD = 1 TL'],
       'adimlar': ['Eşya bedeli (50.000) + yurt dışı ara nakliye (250) + deniz taşıması/sigorta (500) + '
                   'ihraç limanı demurajı (500) + satış komisyonu (500) + özel kılıf (2.000) + lisans ücreti '
                   '(1.000) kıymete eklenir.',
                   'Mersin-Ankara nakliye (250), Türkiye giriş limanı demurajı (600), laboratuvar tahlili '
                   '(3.000), tahliye (1.000) ve ardiye (1.000 + 2.000) gümrük kıymetine dahil edilmez.',
                   'Gümrük kıymeti = 50.000 + 250 + 500 + 500 + 500 + 2.000 + 1.000 = 54.750 TL.'],
       'sonuc_metin': '54.750 TL (D)',
       'dayanak': '4458 s. GK m.24, m.27/1-a-b-c-e, m.28; 2009/32 sayılı Genelge',
       'guncel_kural_farki': '',
       'notlar': ''},
 103: {'konu': 'İthalatta KDV matrahı (TR demuraj, tescil öncesi tahliye ve ardiye)',
       'siklar': {'a': 57350, 'b': 52750, 'c': 59100, 'd': 61000, 'e': 61850},
       'beklenen': 'a',
       'birim': 'TL',
       'tol': 0.5,
       'veriler': ['Soru 102 gümrük kıymeti: 54.750 TL (diğer vergiler ihmal)',
                   'Türkiye giriş limanı demurajı: 600 USD (= 600 TL)',
                   'Beyanname tescil öncesi tahliye ücreti: 1.000 TL',
                   'Beyanname tescil öncesi ardiye ücreti: 1.000 TL (tescil sonrası 2.000 TL hariç)',
                   'Mersin-Ankara taşıma (250 TL) ve laboratuvar tahlil ücreti (3.000 TL, tescil sonrası) '
                   'hariç'],
       'adimlar': ['Gümrük kıymeti = 54.750 TL (KDVK 21/a).',
                   'KDVK m.21/c ve 2009/32 Genelgesi gereği TR demurajı (+600), tescil öncesi tahliye '
                   '(+1.000) ve tescil öncesi ardiye (+1.000) KDV matrahına eklenir.',
                   'Tescil sonrası ardiye (2.000 TL), yurt içi taşıma (250 TL) ve beyanname tescili sonrası '
                   'yapılan tahlil ücreti (3.000 TL) KDV matrahına dahil edilmez.',
                   'KDV matrahı = 54.750 + 600 + 1.000 + 1.000 = 57.350 TL.'],
       'sonuc_metin': '57.350 TL (A)',
       'dayanak': '3065 s. KDVK m.21/a-c; 2009/32 sayılı Genelge',
       'guncel_kural_farki': '',
       'notlar': "Kaynak çözümün son satırında 'GÜMRÜK KIYMETİ:' ifadesi yazım hatası olarak yer almaktadır; "
                 'hesaplanan tutar (57.350 TL) KDV matrahıdır.'},
 104: {'konu': 'İlişkili kişiden ithalatta yurt dışı transferler (dolaylı ödeme, temettü)',
       'siklar': {'a': 1000, 'b': 1500, 'c': 2500, 'd': 3500, 'e': 4500},
       'beklenen': 'b',
       'birim': 'USD',
       'tol': 0.5,
       'veriler': ['CIF ithalat faturası için (X) firmasına transfer: 1.000 USD',
                   'Söz konusu eşya ithali nedeniyle satıcının üçüncü kişilere borcu için transfer: 500 USD',
                   'Satıcıdan yapılan diğer eşya ithalatları için transfer: 2.000 USD',
                   'Temettü ödemesi: 1.000 USD; ilişkinin fiyatı etkilemediği belirlenmiş'],
       'adimlar': ['CIF fatura bedeli (1.000 USD) ve bu eşyanın ithali nedeniyle satıcı yararına üçüncü '
                   'kişiye yapılan borç ödemesi (500 USD, GK 24/3-a) gümrük kıymetine dahildir.',
                   'Diğer eşya ithalatlarına ilişkin transferler (2.000 USD) kıymeti belirlenecek eşya ile '
                   'ilgili olmadığından, temettü ödemesi (1.000 USD) ise ithal eşyası bedeli niteliğinde '
                   'olmadığından (GY 45) kıymete eklenmez.',
                   'Gümrük kıymeti = 1.000 + 500 = 1.500 USD.'],
       'sonuc_metin': '1.500 USD (B)',
       'dayanak': '4458 s. GK m.24/1, m.24/3-a; GY m.45',
       'guncel_kural_farki': '',
       'notlar': ''},
 105: {'konu': 'CFR teslimde gümrük kıymeti (sigorta, satın alma komisyonu, reklam)',
       'siklar': {'a': 50000, 'b': 50100, 'c': 50500, 'd': 50600, 'e': 51600},
       'beklenen': 'b',
       'birim': 'USD',
       'tol': 0.5,
       'veriler': ['5.000 çift spor ayakkabı × 10 USD (CFR) = 50.000 USD',
                   'Satın alma komisyonu: 500 USD',
                   'Nakliye sigortası: 100 USD',
                   'İthalatçının kendi hesabına pazarlama ve reklam gideri: 1.000 USD'],
       'adimlar': ['CFR fiyata navlun dahil, sigorta hariçtir; nakliye sigortası (+100 USD) GK 27/1-e gereği '
                   'kıymete eklenir.',
                   'Satın alma komisyonu (500 USD, GK 27/1-a-i & GK 28/1-e) ve alıcının kendi hesabına '
                   'yaptığı pazarlama/reklam giderleri (1.000 USD, GY 45) kıymete dahil edilmez.',
                   'Gümrük kıymeti = 50.000 + 100 = 50.100 USD.'],
       'sonuc_metin': '50.100 USD (B)',
       'dayanak': '4458 s. GK m.27/1-a-i, m.27/1-e, m.28/1-e; GY m.45',
       'guncel_kural_farki': '',
       'notlar': ''},
 106: {'konu': 'Bedelsiz ithalatta 6 yaşından büyük otomobilin gümrük kıymeti',
       'siklar': {'a': 3000, 'b': 6000, 'c': 9000, 'd': 20000, 'e': 30000},
       'beklenen': 'b',
       'birim': 'Avro',
       'tol': 0.5,
       'veriler': ['Kesin dönüş kapsamında bedelsiz ithal edilecek 2015 model (2015 sıfır alış) otomobil',
                   '2015 tarihli fatura bedeli: 30.000 Avro; ithalat yılı: 2024'],
       'adimlar': ['Aracın yaşı = 2024 - 2015 = 9 yaş (> 6 yaş).',
                   '2025/06 sayılı Genelge uyarınca 6 yaşından daha eski modeller için model yılındaki '
                   "kıymetinin %20'si gümrük vergilerine esas kıymet olarak alınır.",
                   'Gümrük kıymeti = 30.000 × %20 = 6.000 Avro.'],
       'sonuc_metin': '6.000 Avro (B)',
       'dayanak': '4458 s. GK m.167; 2025/06 sayılı Genelge',
       'guncel_kural_farki': '',
       'notlar': "Kaynak çözümde para birimi yazım hatasıyla 'USD' yazılmışsa da soru metni ve cevap birimi "
                 "Avro'dur."},
 107: {'konu': 'Sonradan kontrolde royalti kıymet noksanlığı ve 3 yıllık zamanaşımı',
       'siklar': {'a': 10000, 'b': 17000, 'c': 18000, 'd': 23000, 'e': 25000},
       'beklenen': 'a',
       'birim': 'USD',
       'tol': 0.5,
       'veriler': ['İnceleme yılı: 2024',
                   '31/1/2024 SDGB: 10.000 USD ticari marka hakkı royaltisi (sözleşme gereği)',
                   "31/1/2022 SDGB: 8.000 USD ithal eşyasının Türkiye'de çoğaltılması hakkı royaltisi",
                   '31/1/2020 SDGB: 5.000 USD telif hakkı; 31/1/2018 SDGB: 2.000 USD patent ödemesi'],
       'adimlar': ['31/1/2024 tarihli 10.000 USD ticari marka royaltisi GK m.27/1-c gereği kıymete dahildir '
                   've 3 yıllık zamanaşımı süresi içindedir.',
                   "31/1/2022 tarihli 8.000 USD ödeme ithal eşyasının Türkiye'de çoğaltılması hakkına "
                   'ilişkin olduğundan GK m.28/1-d gereği gümrük kıymetine dahil edilmez.',
                   "31/1/2020 (5.000 USD) ve 31/1/2018 (2.000 USD) tarihli beyannameler için GK m.197/2'deki "
                   '3 yıllık tahakkuk zamanaşımı 2024 yılı itibarıyla dolmuştur.',
                   'Toplam gümrük kıymeti noksanlığı = 10.000 USD.'],
       'sonuc_metin': '10.000 USD (A)',
       'dayanak': '4458 s. GK m.27/1-c, m.28/1-d, m.197/2',
       'guncel_kural_farki': '',
       'notlar': ''},
 108: {'konu': '91.02 kol saatlerinde nispi + MIN/MAX maktu gümrük vergisi',
       'siklar': {'a': 60, 'b': 110, 'c': 160, 'd': 450, 'e': 472.5},
       'beklenen': 'b',
       'birim': 'Avro',
       'tol': 0.02,
       'veriler': ['1. kalem: 100 adet kol saati × 100 Avro (CIF) = 10.000 Avro',
                   '2. kalem: 100 adet kol saati × 5 Avro (CIF) = 500 Avro',
                   'GV oranı: %4,5 MIN 0,3 EUR/Adet MAX 0,8 EUR/Adet'],
       'adimlar': ['Her iki kalem için de MIN = 100 × 0,3 = 30 Avro, MAX = 100 × 0,8 = 80 Avro.',
                   '1. kalem nispi GV = 10.000 × %4,5 = 450 Avro -> 450 > 80 olduğundan MAX = 80 Avro '
                   'uygulanır.',
                   '2. kalem nispi GV = 500 × %4,5 = 22,5 Avro -> 22,5 < 30 olduğundan MIN = 30 Avro '
                   'uygulanır.',
                   'Toplam gümrük vergisi = 80 + 30 = 110 Avro.'],
       'sonuc_metin': '110 Avro (B)',
       'dayanak': 'İthalat Rejimi Kararı II Sayılı Liste (91. Fasıl nispi + min/max maktu kuralı)',
       'guncel_kural_farki': '',
       'notlar': ''},
 109: {'konu': 'İthalatta ödenecek KDV (GV, İGV, ÖTV, KDV zinciri)',
       'siklar': {'a': 2000, 'b': 2700, 'c': 2835, 'd': 2970, 'e': 3070},
       'beklenen': 'c',
       'birim': 'USD',
       'tol': 0.5,
       'veriler': ['33.07 tıraş köpüğü CIF bedeli: 8.500 USD',
                   'Sözleşme gereği ticari marka royaltisi: 1.000 USD; koruyucu ambalaj: 500 USD',
                   'Kendi hesabına pazarlama/reklam: 1.000 USD; gümrük müşaviri ücreti: 500 USD',
                   'Vergi oranları: GV %10, İGV %25, ÖTV %5, KDV %20'],
       'adimlar': ['Gümrük kıymeti = 8.500 (CIF) + 1.000 (royalti, GK 27/1-c) + 500 (koruyucu ambalaj, GK '
                   '27/1-a-iii) = 10.000 USD. Pazarlama/reklam ve gümrük müşaviri ücreti dahil edilmez.',
                   'GV = 10.000 × %10 = 1.000 USD; İGV = 10.000 × %25 = 2.500 USD.',
                   'ÖTV matrahı = 10.000 + 1.000 + 2.500 = 13.500 USD -> ÖTV = 13.500 × %5 = 675 USD.',
                   'KDV matrahı = 13.500 + 675 = 14.175 USD -> KDV = 14.175 × %20 = 2.835 USD.'],
       'sonuc_metin': '2.835 USD (C)',
       'dayanak': '4458 s. GK m.27; 4760 s. ÖTVK m.11; 3065 s. KDVK m.21',
       'guncel_kural_farki': '',
       'notlar': "Gerçek ÖTV IV sayılı listede 33.07 pozisyonu %20 ÖTV'ye tabi olmakla birlikte soruda "
                 'hesaplama için %5 oranı varsayımsal olarak verilmiştir; soru verilerine göre çözüm '
                 'yapılmıştır.'},
 110: {'konu': 'Gümrük kıymeti (bedelsiz sağlanan ana eşya/donanım, satış komisyonu, navlun)',
       'siklar': {'a': 113500, 'b': 118500, 'c': 119000, 'd': 119500, 'e': 120000},
       'beklenen': 'd',
       'birim': 'USD',
       'tol': 0.5,
       'veriler': ["ABD'den alınıp Kanada'daki (X)'e bedelsiz gönderilen 10 standart kamyon: 10 × 10.000 = "
                   '100.000 USD',
                   "(X)'in kar küreme ekipmanı/donanım ekleme bedeli: 10 × 1.000 = 10.000 USD",
                   "Kanada'daki (Z)'den alınıp (X)'e bedelsiz gönderilen elektronik donanım ve yazılım: "
                   '6.000 USD',
                   "(X)'in aracılık eden komisyoncusuna ödenen satış komisyonu: 1.000 USD",
                   'Kanada-Türkiye navlun ve sigorta: 2.500 USD; Türkiye ithalat limanı geç tahliye: 500 '
                   'USD'],
       'adimlar': ['Bedelsiz sağlanan kamyonlar (+100.000, GK 27/1-b-i), ekipman/işçilik bedeli (+10.000), '
                   'yurt dışından bedelsiz sağlanan elektronik donanım ve yazılım (+6.000, GK 27/1-b), satış '
                   'komisyonu (+1.000, GK 27/1-a-i) ve navlun+sigorta (+2.500, GK 27/1-e) kıymete eklenir.',
                   "Türkiye'deki ithalat limanında geç tahliye gideri (500 USD, varış sonrası demuraj) "
                   '2009/32 Genelgesi uyarınca gümrük kıymetine dahil edilmez.',
                   'Gümrük kıymeti = 100.000 + 10.000 + 6.000 + 1.000 + 2.500 = 119.500 USD.'],
       'sonuc_metin': '119.500 USD (D)',
       'dayanak': '4458 s. GK m.24, m.27/1-a-b-e, m.28; 2009/32 sayılı Genelge',
       'guncel_kural_farki': '',
       'notlar': ''},
 111: {'konu': 'Gümrük kıymeti (patent kullanım bedeli, kurulum ve bağımsız anlaşma)',
       'siklar': {'a': 75000, 'b': 76000, 'c': 77000, 'd': 78000, 'e': 79000},
       'beklenen': 'c',
       'birim': 'USD',
       'tol': 0.5,
       'veriler': ['5 adet sınai makine × 15.000 USD (CIF) = 75.000 USD',
                   'İthalattan sonra kurulum hizmeti: 5 × 200 = 1.000 USD',
                   'Makineler için patent hakkı kullanım bedeli: 2.000 USD',
                   'Bağımsız ayrı anlaşmayla tescilli üretim süreçlerine göre üretilen ürün satışından '
                   'ödeme: 1.000 USD'],
       'adimlar': ['CIF bedel (75.000 USD) + makinelerle ilgili patent kullanım bedeli (2.000 USD, GK '
                   '27/1-c) kıymete dahildir.',
                   'İthalattan sonra kurulum gideri (1.000 USD, GK 28/1-b) ve kıymeti belirlenecek eşyanın '
                   'satış koşulu olmayan bağımsız ayrı anlaşmaya dayalı ödeme (1.000 USD, GY 56) kıymete '
                   'dahil edilmez.',
                   'Gümrük kıymeti = 75.000 + 2.000 = 77.000 USD.'],
       'sonuc_metin': '77.000 USD (C)',
       'dayanak': '4458 s. GK m.27/1-c, m.28/1-b; GY m.56',
       'guncel_kural_farki': '',
       'notlar': ''},
 112: {'konu': 'Gözetim uygulamasında indirime konu edilebilecek KDV (7846 s. CB Kararı)',
       'siklar': {'a': 18000, 'b': 19800, 'c': 20000, 'd': 22000, 'e': 28000},
       'beklenen': 'b',
       'birim': 'TL',
       'tol': 0.5,
       'veriler': ['Gerçek CIF fatura bedeli: 90.000 TL',
                   'Gözetim kıymetine ulaşmak için ilave edilen (tevsik edilemeyen) tutar: 10.000 TL (beyan: '
                   '100.000 TL)',
                   'Gümrük Vergisi: %10; başkaca ithalat vergisi yok; KDV: %20'],
       'adimlar': ['23/11/2023 tarihli ve 7846 sayılı CB Kararı m.1/1 uyarınca gözetim nedeniyle beyan '
                   'edilen tevsik edilemeyen tutar (10.000 TL) ile bu tutardan doğan GV (1.000 TL) üzerinden '
                   'ödenen KDV indirilemez.',
                   "Toplam ödenen KDV = (100.000 + 10.000) × %20 = 22.000 TL; indirilemeyen gözetim KDV'si = "
                   '(10.000 + 1.000) × %20 = 2.200 TL.',
                   'İndirime konu edilebilecek KDV = 22.000 - 2.200 = 19.800 TL (eşdeğer: gerçek 90.000 + '
                   '9.000 GV = 99.000 × %20 = 19.800 TL).'],
       'sonuc_metin': '19.800 TL (B)',
       'dayanak': '23/11/2023 tarihli ve 7846 sayılı CB Kararı m.1/1; 3065 s. KDVK m.21, m.30',
       'guncel_kural_farki': '',
       'notlar': ''}}


def _yakin(a, b, tol: float) -> bool:
    if isinstance(a, (tuple, list)) or isinstance(b, (tuple, list)):
        if not (isinstance(a, (tuple, list)) and isinstance(b, (tuple, list))) or len(a) != len(b):
            return False
        return all(_yakin(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, str) or isinstance(b, str):
        return str(a).strip().lower() == str(b).strip().lower()
    return abs(float(a) - float(b)) <= tol


def eslestir(deger, siklar: dict, tol: float = 0.5):
    for harf, sik_deger in siklar.items():
        if _yakin(deger, sik_deger, tol):
            return harf
    return None


def fmt(v) -> str:
    if isinstance(v, (tuple, list)):
        return " / ".join(fmt(x) for x in v)
    if isinstance(v, str):
        return v
    f = float(v)
    if abs(f - round(f)) < 1e-9:
        return f"{int(round(f)):,}".replace(",", ".")
    s = f"{f:,.3f}".rstrip("0").rstrip(".")
    # En az 2 ondalık kuruş gösterimi (kur/oran hariç 3 hane korunur)
    if "." in s and len(s.split(".")[1]) == 1:
        s += "0"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def dogrula_hepsi(yazdir: bool = True) -> dict:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sonuclar = {}
    tamam = 0
    fark = 0
    gkf_say = 0
    for n in range(1, 113):
        fn = globals()[f"s{n:03d}"]
        m = META[n]
        deger = fn()
        tol = m.get("tol", 0.5)
        eslesen = eslestir(deger, m["siklar"], tol)
        beklenen = m["beklenen"]
        durum = "TAMAM" if eslesen == beklenen else "FARK"
        if durum == "TAMAM":
            tamam += 1
        else:
            fark += 1
        if m.get("guncel_kural_farki"):
            gkf_say += 1
        sonuclar[n] = {
            "deger": deger,
            "eslesen": eslesen,
            "beklenen": beklenen,
            "durum": durum,
        }
        if yazdir:
            gkf_tag = " [GUNCEL_KURAL_FARKI]" if m.get("guncel_kural_farki") else ""
            birim = m.get("birim", "")
            val_txt = f"{fmt(deger)} {birim}".strip()
            print(
                f"S{n:03d} | hesap={val_txt:>24} | eşleşen={(eslesen or '-').upper()} "
                f"| beklenen={beklenen.upper()} | {durum}{gkf_tag}"
            )
    if yazdir:
        print("-" * 88)
        print(
            f"ÖZET: Toplam={len(sonuclar)} | TAMAM={tamam} | FARK={fark} | "
            f"GUNCEL_KURAL_FARKI={gkf_say}"
        )
    return sonuclar


if __name__ == "__main__":
    res = dogrula_hepsi(yazdir=True)
    if any(r["durum"] != "TAMAM" for r in res.values()):
        sys.exit(1)
