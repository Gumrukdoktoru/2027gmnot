# Anki Bilgi Kartları — İçe Aktarım Rehberi (2021–2026)

| Deste Dosyası | Kart Sayısı | Kapsam |
|---|---:|---|
| `GM_Anki_Kartlari_600.tsv` | **600** | GM 2021–2026 tüm gümrük soruları (2026 dahil) |
| `GMY_Anki_Kartlari_480.tsv` | **480** | GMY 2021–2026 tüm gümrük mevzuatı soruları (2026 dahil) |
| `Ortak_Cekirdek_Anki.tsv` | **368** | Hem GM hem GMY'de çıkan **82 ortak ana madde** (en yüksek verimli hızlı tekrar destesi) |

## Özellikler
- **24 eski sınav sorusunda sarı `⚠️ 2026/2027 GÜNCEL KURAL UYARISI` kutusu** otomatik eklendi (`Guncel_2027_Uyari` etiketiyle filtrelenebilir).
- Olumsuz köklü sorular `⚡ Tuzak soru kalıbı`, hesaplama soruları `🧮 Hesaplama kuralı` etiketiyle işaretlendi.
- Dosyaların başında Anki 2.1.54+ otomatik başlık satırları (`#separator:tab`, `#html:true`, `#tags column:3`) yer alır.

## Anki'ye Nasıl Yüklenir?
1. Anki'de **Dosya → İçe Aktar (Import)** menüsünü açın ve ilgili `.tsv` dosyasını seçin.
2. **Alan ayırıcı:** Sekme (Tab), **HTML'ye izin ver:** Açık (otomatik algılanır).
3. Alan 1 → **Ön (Front)**, Alan 2 → **Arka (Back)**, Alan 3 → **Etiketler (Tags)**.
4. Çalışırken etiket filtresiyle yalnızca `Guncel_2027_Uyari`, `Ortak_Cekirdek`, `Yil_2026` veya `Kalip_YANLIŞ` kartlarını çalışabilirsiniz.
