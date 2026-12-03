# news-image-20261203 — The World in One Day

[![Make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/Biose-dot/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/Biose-dot/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

Entri kompetisi make.fun **news-image-20261203** ($100, judged, tutup 5 Desember 2026 07:00 WIB)
oleh **Biose-dot**.

## Deskripsi

Satu halaman koran 1024×1024 piksel — **"The World in One Day"** — yang merangkum
seluruh berita penting Kamis, 3 Desember 2026 dalam satu halaman: **35 cerita**
dari setiap benua.

- **Lead story:** serangan rudal Rusia menewaskan 24 orang di seluruh Ukraina,
  sementara NATO terpecah soal rencana Polandia menembak jatuh rudal Rusia.
  Ilustrasi kotak sederhana di bawah deck menampilkan globe dengan angka korban
  Kharkiv (6 tewas) dan total nasional (24 tewas).
- **Second lead:** UEA keluar dari kelompok perdamaian Sudan pimpinan AS.
- **The Day in Brief** (5 item): kerusuhan Papua, Kim bertemu Xi di Beijing,
  Wall Street berakhir campuran, yen menembus 160 per dolar, dan Trump meminta
  anggaran pertahanan $1,5 triliun.
- **WORLD** (10 item): dari perpecahan NATO sampai serangan Houthi ke Riyadh.
- **MARKETS & TECH** (10 item): Huang di hadapan Senat, Bitcoin di bawah $60.000,
  Gemini 4 Live, DeepSeek DeepInfer, sampai saham Cerebras naik 25%.
- **SPORT & SCIENCE** (8 item): Newcastle mengalahkan Man Utd 2-1, comeback
  Chelsea di masa injury time, peringatan gelombang 2,5 m dari BMKG, dan
  wafatnya bintang Uganda, Chameleone.

## Cara membuat

```bash
python3 generate.py   # menghasilkan entry.png (1024x1024, <= 1 MiB)
```

`generate.py` memakai Python + PIL saja dengan font DejaVu sistem
(`/usr/share/fonts/truetype/dejavu/`). `main.ts` (Node 22 stdlib only) menyalin
`entry.png` ke `$MAKEFUN_OUTPUT_DIR` (default `/output`) dan memvalidasi ukuran
serta dimensinya.

## Catatan

- **Layout:** frame luar (10,10)–(1013,1013); dateline y=26; masthead serif bold
  58 di y=60; garis ganda y=152/156; blok lead x=28 lebar 600 mulai y=168;
  kolom "THE DAY IN BRIEF" x=652 lebar 344; garis pemisah y=460/464; tiga kolom
  mulai y=478 (lebar 306, gap 19, x=28/353/678); footer garis y=968, teks y=976.
- **Warna:** latar (248,244,233), tinta (17,17,17), merah (163,18,18),
  biru (26,58,107), abu (90,86,76).
- **Jumlah cerita:** 1 lead + 1 second lead + 5 brief + 10 WORLD + 10 MARKETS & TECH
  + 8 SPORT & SCIENCE = **35 cerita**, sesuai footer.
- **Sumber:** Reuters, AP, BBC, Kyiv Post, TechCrunch, MLSSoccer.com.
- Kolom WORLD memakai judul 12pt (line-height 14) dan fakta 11pt (line-height 13)
  agar 10 item berakhir sebelum y=960.
