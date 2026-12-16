# -*- coding: utf-8 -*-
"""Hesaplama bankası çekirdeği: kayıt (decorator), şık eşleştirme ve koşucu.

Parça dosyaları (parca/gm_YYYY.py) şu şekilde yazılır:

    from hesap_cekirdek import soru, hesap_degil

    @soru("GM-2026-036", konu="KDV matrahı", resmi="A",
          siklar={"A": 72840, "B": 73000, "C": 73200, "D": 74400, "E": 75600},
          birim="TL", kalip=["KDV_MATRAH", "OTV_NISPI"])
    def gm_2026_036():
        cif = 60_000
        ...
        return {"ana": kdv_matrahi,
                "ara": {"ÖTV matrahı": otv_matrahi, "ÖTV": otv},          # ara sonuçlar (opsiyonel)
                "alternatifler": {"ardiye KDV matrahına girmez": 72_700}}  # opsiyonel

    hesap_degil("GM-2021-018", "OKSB işçi sayısı bilgisi; aritmetik yok")

- Fonksiyon sayı, tuple (çok değerli şık; ör. (KDV, toplam)) veya yukarıdaki dict'i döndürebilir.
- "ana": mevzuata göre doğru bulunan çözüm. "alternatifler": denenen diğer yorumlar.
- Şık değerleri sayı ya da tuple olabilir.
"""
from __future__ import annotations

SORULAR: dict = {}
HESAP_DEGIL: dict = {}

KALIPLAR = {
    "KIYMET_UNSUR": "Gümrük kıymeti: GK 27 ekle / GK 28 ekleme",
    "KIYMET_YONTEM": "Aynı/benzer eşya, indirgeme, hesaplanmış kıymet, son yöntem",
    "KULLANILMIS_TASIT": "Kullanılmış taşıt / eski model amortismanı",
    "KDV_MATRAH": "İthalde KDV matrahı (KDVK 21)",
    "OTV_NISPI": "ÖTV nispi (II, III, IV listeler)",
    "OTV_MAKTU": "ÖTV (I) / (III) maktu ve asgari maktu",
    "EMY": "Ek mali yükümlülük",
    "IGV": "İlave gümrük vergisi",
    "MIN_MAX": "Nispi vergide asgari/azami maktu sınırları",
    "CEZA_234": "GK 234 vergi farkı cezası (3 kat)",
    "CEZA_235": "GK 235 gümrüklenmiş değer cezası",
    "CEZA_241": "GK 241 usulsüzlük cezası",
    "EKSIK_KIYMET_CEZA": "Eksik kıymet beyanı cezası",
    "PISMANLIK_INDIRIM": "Kendiliğinden bildirim (GK 234/3) / ihbar indirimi",
    "PESIN_ODEME": "Peşin ödeme indirimi (5326 s. K. 17/6)",
    "UZLASMA": "Uzlaşmaya konu tutar",
    "TEK_MAKTU": "Tek ve maktu vergi",
    "ZAMANASIMI": "Tahakkuk zamanaşımı / süre-tarih hesabı",
    "TEMINAT": "Teminat hesabı (antrepo götürü vb.)",
    "FAIZ": "Gecikme zammı / faiz / kısmi muafiyet %3",
    "GUMRUKLENMIS_DEGER": "Gümrüklenmiş değer (CIF + ithalde alınan vergiler)",
    "KKDF": "KKDF kesintisi",
    "DOVIZ": "Döviz kuru çevirimi",
}


def soru(id, konu, resmi, siklar, birim="TL", tol=1.0, kalip=None):
    def deco(f):
        SORULAR[id] = dict(id=id, f=f, konu=konu, resmi=resmi, siklar=siklar,
                           birim=birim, tol=tol, kalip=list(kalip or []))
        return f
    return deco


def hesap_degil(id, gerekce):
    HESAP_DEGIL[id] = gerekce


def _yakin(a, b, tol):
    if isinstance(a, (tuple, list)) or isinstance(b, (tuple, list)):
        if not (isinstance(a, (tuple, list)) and isinstance(b, (tuple, list))) or len(a) != len(b):
            return False
        return all(_yakin(x, y, tol) for x, y in zip(a, b))
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return a == b


def esles(deger, siklar, tol=1.0):
    for k, v in siklar.items():
        if _yakin(deger, v, tol):
            return k
    return None


def coz(id):
    m = SORULAR[id]
    r = m["f"]()
    if isinstance(r, dict):
        ana, ara, alt = r.get("ana"), r.get("ara", {}), r.get("alternatifler", {})
    else:
        ana, ara, alt = r, {}, {}
    sik = esles(ana, m["siklar"], m["tol"])
    if sik is None:
        durum = "SIKLARDA_YOK"
    elif sik == m["resmi"]:
        durum = "TAMAM"
    else:
        durum = "FARK"
    alt_sonuc = {ad: (v, esles(v, m["siklar"], m["tol"])) for ad, v in alt.items()}
    return dict(id=id, konu=m["konu"], resmi=m["resmi"], resmi_deger=m["siklar"].get(m["resmi"]),
                ana=ana, sik=sik, durum=durum, ara=ara, alternatifler=alt_sonuc,
                birim=m["birim"], kalip=m["kalip"])


def fmt(v):
    if isinstance(v, (tuple, list)):
        return " / ".join(fmt(x) for x in v)
    try:
        f = float(v)
    except (TypeError, ValueError):
        return str(v)
    if abs(f - round(f)) < 1e-9:
        return f"{int(round(f)):,}".replace(",", ".")
    s = f"{f:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def kos(ids=None, ayrinti=False):
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    ids = ids or sorted(SORULAR)
    sayac = {}
    for i in ids:
        s = coz(i)
        sayac[s["durum"]] = sayac.get(s["durum"], 0) + 1
        print(f"{s['id']:<14} hesaplanan={fmt(s['ana']):>22} {s['birim']:<4} -> şık {s['sik'] or '-'} | "
              f"resmî {s['resmi']} ({fmt(s['resmi_deger'])}) | {s['durum']}")
        if ayrinti or s["durum"] != "TAMAM":
            for k, v in s["ara"].items():
                print(f"{'':16}ara: {k} = {fmt(v)}")
            for ad, (v, sk) in s["alternatifler"].items():
                isr = " <== RESMÎ CEVABI VERİR" if sk == s["resmi"] else ""
                print(f"{'':16}alt: {ad} = {fmt(v)} -> şık {sk or '-'}{isr}")
    print("-" * 80)
    print("Özet:", ", ".join(f"{k}={v}" for k, v in sorted(sayac.items())),
          f"| toplam={len(ids)} | HESAP_DEGIL={len(HESAP_DEGIL)}")
    return sayac
