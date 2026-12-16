# -*- coding: utf-8 -*-
"""GM/GMY 2027 deneme sinavi otomatik yapi, sik dengesi ve eski tutar denetleyicisi.
Kullanim: python deneme_kontrol.py <deneme_dosyasi.md>
"""
import re, sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
if len(sys.argv) < 2:
    print("Kullanim: python deneme_kontrol.py <deneme.md>"); sys.exit(2)

txt = Path(sys.argv[1]).read_text(encoding="utf-8")

# Cevap anahtari satirlarini yakala (**Cevap: X** veya | N | X | veya Soru N ... Cevap: X)
ans_inline = re.findall(r"(?:Cevap|Doğru Cevap)\s*[:\-]\s*\*?\*?([A-E])\b", txt)
soru_baslik = re.findall(r"(?m)^(?:#{2,4}\s*)?(?:Soru\s+|S)?(\d{1,3})[.)\s]", txt)
siklar = Counter(ans_inline)

print(f"Dosya: {Path(sys.argv[1]).name} ({len(txt):,} karakter)")
print(f"Tespit edilen cevap sayisi: {len(ans_inline)}")
print(f"Sik dagilimi: {dict(sorted(siklar.items()))}")

# Eski tutar/kural uyari taramasi (yalniz uyari amacli - cozumlerde karsilastirma olarak gecebilir)
ESKI = [
    ("1.494", "2026 GK 241 tutari (2027: 1.909 TL)"),
    ("4.730.000", "2026 GY 500/1-a siniri (2027: 6.046.000 TL)"),
    ("47.397.000", "2026 GY 500/1-b siniri (2027: 60.587.000 TL)"),
    ("%3,7", "Eski gecikme zammi (27.11.2026: %3,2)"),
    ("%39", "Eski tecil faizi (27.11.2026: %29)"),
    ("2012/3305", "Mulga Yatirim Tesvik Karari (yeni: 2025/9903)"),
    ("14,4937", "Eski bira AMV (13.12.2026: 17,8270 TL)"),
]
print("\nEski tutar/kural taramasi (celdirici/karsilastirma disinda dogru cevapta olmamali):")
for pat, acik in ESKI:
    c = txt.count(pat)
    if c:
        print(f"  [!] '{pat}' -> {c} kez geciyor ({acik})")

# Ardisik 3+ ayni cevap kontrolu
ardisik = []
for i in range(len(ans_inline) - 2):
    if ans_inline[i] == ans_inline[i+1] == ans_inline[i+2]:
        ardisik.append((i+1, ans_inline[i]))
if ardisik:
    print(f"  [!] 3 ardisik ayni cevap: {ardisik}")
else:
    print("  [OK] 3 ardisik ayni cevap yok.")
