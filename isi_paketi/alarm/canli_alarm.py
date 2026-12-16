# -*- coding: utf-8 -*-
"""#5 Canli Degisiklik Alarmi Motoru: mevzuathabercisi/js/data.js x ISI_HARITASI sicak maddeler.
Kullanim: python araclar/canli_alarm.py [--gun 30] [--cikti yol.md]
Her haberi sicak madde eslesmesine gore siniflar:
  - YUKSEK SINAV RISKI (sicaklik >= 4 veya 2027 kritik tutar/yonetmelik)
  - ORTA RISKI (sicaklik 1-3)
  - DUSUK / SOGUK (sinavda cikmayan urun/sektorel haber)
"""
import argparse, datetime, json, re, sys
from pathlib import Path
sys.path.insert(0, __import__("os").path.dirname(__file__))
from ortak import ROOT, tr_lower

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("--gun", type=int, default=60, help="Son kac gunluk haberler taransin")
ap.add_argument("--cikti", default=None)
args = ap.parse_args()

# 1) mevzuathabercisi/js/data.js icindeki haber objelerini cikart
data_js = (ROOT / "mevzuathabercisi/js/data.js").read_text(encoding="utf-8")
# { id: "...", date: "2026-...", cat: "...", title: "...", ... }
# Node veya basit JS parser yerine regex + json degil, kesin parse icin python ile NEWS array'ini bulalim
m = re.search(r"const\s+(?:NEWS|ITEMS|HABERLER|ARTICLES)\s*=\s*\[", data_js)
haberler = []
# data.js icindeki her id/date/cat/title/summary/source bloklarini oku
blocks = re.findall(r"\{\s*id:\s*\"([^\"]+)\"[^\{\}]*?\}", data_js, re.S)
# Daha genel: her `{ id: "..."` baslangicindan eslesen `}`'a kadar tara
for m in re.finditer(r'\{\s*id:\s*"([^"]+)"', data_js):
    pos = m.start()
    depth, end = 0, pos
    in_str, esc = False, False
    for j in range(pos, min(len(data_js), pos + 12000)):
        ch = data_js[j]
        if in_str:
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == '"': in_str = False
        else:
            if ch == '"': in_str = True
            elif ch == "{": depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0: end = j + 1; break
    blk = data_js[pos:end]
    def getf(k):
        mm = re.search(rf'\b{k}:\s*"((?:[^"\\]|\\.)*)"', blk)
        return mm.group(1).replace('\\"', '"').replace("\\n", " ") if mm else ""
    hid = getf("id")
    dt = getf("d") or getf("date")
    cat_m = re.search(r'\bcat:\s*\[([^\]]*)\]', blk)
    cats = re.findall(r'"([^"]+)"', cat_m.group(1)) if cat_m else []
    cat = ",".join(cats)
    title = getf("title")
    summary = getf("spot") or getf("summary")
    src = " · ".join(x for x in [getf("tur"), f"R.G. {getf('rg')}" if getf("rg") else "", f"Yürürlük: {getf('yur')}" if getf("yur") else ""] if x)
    if hid and title and dt:
        haberler.append({"id": hid, "date": dt, "cat": cat, "cats": cats, "title": title, "summary": summary, "src": src})

# 2) Sicak madde kural sozlugu (ISI_HARITASI 592 ana madde agirliklarina bagli)
KURALLAR = [
    ("GK 241 · Usulsüzlük Cezası", 10, ["usulsüzlük", "241", "seri no: 219", "1.909"]),
    ("GY 500 · Geri Verme Yetki Sınırı", 5, ["gy 500", "geri verme", "kaldırma yetki", "6.046"]),
    ("15481 md. 122 · Fazla Çalışma", 4, ["fazla çalışma", "seri no: 219"]),
    ("Sonradan Kontrol & GK 234/235", 13, ["sonradan kontrol", "ikincil kontrol", "veri analitiği"]),
    ("GK 167 / 15481 md. 97 · Deniz-Hava Muafiyeti", 6, ["deniz ve hava", "muafiyet", "2026/12", "97dnz"]),
    ("GK 198 / 6183 · Gecikme Zammı & Tecil Faizi", 10, ["gecikme zammı", "tecil faizi", "taksit", "tahsilat"]),
    ("GİKY / YYS · Karşılıklı Tanıma", 6, ["yys", "aeo", "yetkilendirilmiş yükümlü", "karşılıklı tanıma"]),
    ("Menşe & STA (Ukrayna / PEM)", 9, ["sta", "serbest ticaret", "ukrayna", "menşe", "kümülasyon", "eur.1"]),
    ("GK 108 / DİR · Dahilde İşleme", 12, ["dahilde işleme", "diib", "dir ", "telafi edici vergi"]),
    ("GK 27 / GY 51 · Kıymet & Sigorta", 28, ["gümrük kıymet", "abonman", "ykts", "sigorta poliçe", "royalti"]),
    ("KDVK 21 · İthalatta KDV", 14, ["kdv matrah", "katma değer", "21/ç"]),
    ("ÖTVK 4760 · ÖTV Listeleri", 8, ["ötv", "özel tüketim", "asgari maktu", "bira"]),
    ("Transit / TIR / Özet Beyan (GK 35, 84)", 9, ["ncts", "tir-epd", "ön beyan", "gürbulak", "transit"]),
    ("Posta / Hızlı Kargo / E-İhracat (md. 62, 126)", 8, ["e-ihracat", "hızlı kargo", "etgb", "basitleştirilmiş beyan", "m-pid"]),
    ("Kambiyo 32 s.K. & KKDF", 9, ["kkdf", "döviz dönüşüm", "kambiyo", "32 sayılı", "kıymetli maden"]),
    ("İthalat Rejimi / EMY / Damping / Korunma", 6, ["korunma önlemi", "damping", "ilave gümrük", "ek mali yükümlülük", "ithalat rejimi"]),
    ("İhracat Mevzuatı & Kayda Bağlı Mallar", 5, ["kayda bağlı", "ihracat", "yeşil mutabakat", "skdm", "cbam"]),
    ("Teknik Düzenlemeler / ÜGD / Karantina / İhtisas", 5, ["ügd", "karantina", "ihtisas gümrük", "pil", "akü", "seri no: 220"]),
    ("Yeniden Değerleme / Damga Vergisi / Harç", 5, ["yeniden değerleme", "vuk 599", "damga vergisi", "harç"]),
    ("5607 Kaçakçılık", 14, ["kaçakçılık", "5607", "müsadere"]),
]

ALAKALI_CATS = {"gumruk", "disticaret", "vergi", "lojistik", "depolama", "denetim", "finansman", ""}

def kw_hit(kw: str, hay: str) -> bool:
    k = tr_lower(kw.strip())
    if len(k) <= 4 or " " not in k:
        return bool(re.search(r"(?<![a-zçğıöşü0-9])" + re.escape(k) + r"(?![a-zçğıöşü0-9])", hay))
    return k in hay

yuksek, orta, dusuk = [], [], []
for h in sorted(haberler, key=lambda x: x["date"], reverse=True):
    hay = tr_lower(f"{h['title']} {h['summary']} {h['src']} {h['id'].replace('-', ' ')}")
    hits = []
    max_s = 0
    for ad, sic, kws in KURALLAR:
        if any(kw_hit(kw, hay) for kw in kws):
            hits.append((ad, sic))
            max_s = max(max_s, sic)
    if max_s >= 6 and (any(c in ("gumruk", "disticaret", "vergi", "lojistik", "depolama", "denetim", "finansman") for c in h["cats"]) or not h["cats"]):
        yuksek.append((max_s, h, hits))
    elif max_s >= 1 or any(c in ("gumruk", "disticaret") for c in h["cats"]):
        orta.append((max_s, h, hits))
    else:
        dusuk.append((max_s, h, hits))

yuksek.sort(key=lambda x: (-x[0], x[1]["date"]), reverse=False)
yuksek.sort(key=lambda x: (x[1]["date"], x[0]), reverse=True)

bugun = datetime.date.today().isoformat()
cikti = Path(args.cikti) if args.cikti else (ROOT / f"calisma/isi_haritasi_paket/alarm/ALARM_{bugun}.md")
cikti.parent.mkdir(parents=True, exist_ok=True)

L = []
L.append(f"# Canlı Mevzuat × Isı Haritası Sınav Alarmı ({bugun})\n")
L.append(f"Taranan `mevzuathabercisi` haberi: **{len(haberler)}** · 🔴 Yüksek Sınav Riski: **{len(yuksek)}** · 🟠 Orta Risk: **{len(orta)}** · ⚪ Düşük/Soğuk (gürültü filtrelendi): **{len(dusuk)}**\n")
L.append("> **Nasıl okunur?** Yalnızca ısı haritasında yüksek ağırlıklı (`🔥🔥` / `🔥🔥🔥`) bir maddeye veya 2027 güncel sınav kuralına dokunan haberler kırmızı alarma alınır.\n")

L.append("## 🔴 Yüksek Sınav Riski — Sıcak Maddeleri Doğrudan Etkileyen Değişiklikler\n")
L.append("| Tarih | Haber | Etkilenen Sıcak Madde(ler) | Sıcaklık | Özet |")
L.append("|---|---|---|---:|---|")
for ms, h, hits in yuksek:
    maddeler = ", ".join(a for a, _ in hits[:3])
    L.append(f"| {h['date']} | **{h['title']}** (`{h['id']}`) | {maddeler} | 🔥🔥🔥 ({ms}) | {h['summary'][:160]} |")

L.append("\n## 🟠 Orta Risk — İkincil / Ürün Bazlı Gümrük ve Dış Ticaret Haberleri\n")
L.append("| Tarih | Haber | Eşleşme |")
L.append("|---|---|---|")
for ms, h, hits in orta[:25]:
    maddeler = ", ".join(a for a, _ in hits[:2]) if hits else f"Alan: {h['cat']}"
    L.append(f"| {h['date']} | {h['title']} (`{h['id']}`) | {maddeler} |")

cikti.write_text("\n".join(L), encoding="utf-8")
print(f"#5 Canli Alarm yazildi: {cikti} | Yuksek={len(yuksek)}, Orta={len(orta)}, Dusuk={len(dusuk)}")
