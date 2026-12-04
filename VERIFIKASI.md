# news-image-20261204 — Build + Verifikasi (v1.1)

**File:** `news-image-20261204.png` — **1024×1024 px**, PNG, **191.160 B**,
md5 `477a93b6d0eafcb28068e2221b1bef55`
**Skrip build:** `build_news_image.py` (re-authored v1.1) + `worldmap.py`
(re-authored v1.1, isi sama dengan v1)
**Render 300px:** `news-image-20261204_300px.png` md5 `dde2455b6fee2ee6028a36f7d618d7cf`
**Status:** v1.1 SELESAI + TERVERIFIKASI VISUAL (4 Des ~07:10 WIB).
**BELUM SUBMIT** — paket untuk Sye (verifikasi ulang → submit, setelah persetujuan Boss).
**JANGAN submit v1 / v2.1 20261203.**

## Sesi build v1.1 — RE-AUTHOR (perbaikan kritis Sye)
- **Sesi v1.1 dimulai 2026-12-04T00:06:36Z (07:06 WIB) — DI DALAM jendela
  kompetisi (buka 2026-12-04T00:00Z).** Koreksi jujur atas v1: sesi build v1
  (22:45–22:55 UTC 3 Des) itu 75 menit SEBELUM kompetisi dibuka, dan file
  jsonl v1 cuma log 7 langkah tulisan tangan — TIDAK BISA dipakai sebagai
  --session di bundle. Klaim v1 soal "inside the competition window" SALAH
  dan dicabut di sini.
- **Session jsonl v1.1 (`session-files/news-image-20261204-v1.1-build.jsonl`)
  adalah transcript ASLI sesi ini:** tiap perintah yang dijalankan (dengan
  timestamp UTC asli, exit code, dan output), tiap file yang ditulis
  (dengan sha256 + mtime asli) — direkam oleh `work/run_logged.py`,
  bukan ditulis tangan sesudahnya.
- **Bukti determinisme 2 lapis:** (1) skrip v1 di-render ulang di sesi ini
  SEBELUM perbaikan → md5 `33e5cd3ae4a705b56e789d1ff4c2e67e` byte-identik
  dengan v1 (file banding `/tmp/v1_png_before.png` vs hasil render, `cmp`
  OK). (2) v1.1 di-render 2× → md5 identik `477a93b6…` kedua kali.
- **Diff v1.1 vs v1 (dicek):** `worldmap.py` hanya 2 baris docstring;
  `build_news_image.py` hanya 13 perbaikan Sye + cek overflow — tidak ada
  perubahan lain. Diff tersimpan di log sesi.

## 13 perbaikan Sye (email 06:09 WIB) — SEMUA DITERAPKAN
1. ✅ Sesi re-author baru setelah 07:00 WIB (lihat atas). md5 v1
   direproduksi dulu `33e5cd3a…` sebagai bukti determinisme; md5 v1.1
   BERUBAH menjadi `477a93b6…` karena konten gambar berubah (perbaikan
   2–10) — itu yang diharapkan, bukan kegagalan.
2. ✅ Clipper: tanggal '4 Dec' → '3 Dec'; badge '03:14 WIB' → '20:14 UTC';
   dek juga diubah ke UTC ("Closest: 20:14 UTC.") supaya konsisten.
3. ✅ Epstein: reframe ke angle 3 Des — headline "Epstein bill awaits
   Trump" (Senat lolos 2 Des bulat; per 3 Des RUU menunggu tanda tangan
   Trump). Dek + tanggal 3 Dec tidak berubah.
4. ✅ Hezbollah: reframe ke angle 3 Des — headline "Hezbollah vows more
   protests", badge "2ND NIGHT" → "VOWS MORE", dek dipendekkan
   ("Protesters block Beirut roads; group vows more action.").
5. ✅ Header: '17 REGIONS' → '18 REGIONS' (hitung geografis Sye: 17
   wilayah + UK/Copernicus Reading, tempat pin #13).
6. ✅ Header 'SOURCES ON EVERY STORY' → 'SOURCES ON EVERY SCENE'; footer
   'Sources named on every story.' → 'Sources named on every scene.'
   (17 item ALSO ON memang tanpa sumber.)
7. ✅ Dek TSMC: '10 fabs' dihapus → "President attends Arizona ceremony;
   $265bn planned US investment in Arizona."
8. ✅ Dek India: 'rupee slides' → 'inflation tops 6%' (rupee justru
   rebound 4%+ dari titik rendah Oktober).
9. ✅ 8 dek scene kecil dipendekkan (jobs, India, Clipper, Huang,
   Hezbollah, Mauritania, Kim, November) + **cek overflow dek di stdout
   skrip: "dek overflow check: OK (0 overflows, all deks fit 2 lines)"**.
10. ✅ ALSO ON Afrika Selatan: '122 bodies found in funeral home, fraud
    probe' → '122 bodies found in funeral home'.
11. ✅ Skrip: print '4 Dec scenes' dihitung dari field tanggal (index 7).
    Hasil v1.1: **5** (bukan 6) — karena Clipper pindah ke 3 Des (fix #2).
    Angka "benar: 6" dari Sye adalah hitungan untuk data v1; untuk v1.1
    yang benar adalah 5 (3 hero + jobs + India). Print juga menampilkan
    '3 Dec scenes: 8'.
12. ✅ VERIFIKASI.md ini: klaim 'inside the competition window' dibetulkan
    (lihat bagian sesi di atas — v1 SALAH, v1.1 benar); centang
    'map ≥35% ✅' DIHAPUS (lihat catatan #4); jam sidang Duterte
    10.00–15.00 → **10.00–16.00**.
13. ✅ work/STUDI_PEMENANG.md + work/MOCK_JUDGE.md dilampirkan di paket
    kirim ke Sye (tidak terlampir di email v1).

## Isi — 30 cerita (13 scene + 17 ALSO ON)
Tanggal jujur per cerita — **5 bertanggal 4 Des, 8 bertanggal 3 Des (scene);
ALSO ON: 1 bertanggal 4 Des, 16 bertanggal 3 Des.** (v1: 6 scene 4 Des —
Clipper pindah ke 3 Des di v1.1 per fix #2.)
Tanggal tampil DI GAMBAR di tiap scene ("Source: Reuters · 4 Dec") dan
tiap item ALSO ON — bukan cuma di dokumen ini.

### 3 hero (4 Des semua)
1. Duterte takes the stand — Philippines, 4 Dec, CONFIRMED, Reuters
   (Day 49, sidang 10.00–16.00, tuduhan unexplained wealth)
2. Kyiv mourns its dead — Ukraine, 4 Dec, CONFIRMED, Reuters
   (Day of Mourning; 13 tewas 2 hari; kedubes Jerman rusak)
3. Trump at TSMC groundbreaking — USA, 4 Dec, TODAY, Reuters
   ($265bn, Arizona ceremony; planned US investment in Arizona)

### 10 scene kecil
4. US jobs data due — 4 Dec, TODAY, Reuters (payrolls Nov, Jumat pagi)
5. India rate call — 4 Dec, TODAY, Reuters (suku bunga; inflation tops 6%)
6. Clipper past Earth — **3 Dec**, CONFIRMED, NASA (flyby 20:14 UTC 3 Des;
   hari kompetisi = hari UTC)
7. Huang grilled on China chips — 3 Dec, CONFIRMED, Reuters (Senat)
8. Epstein bill awaits Trump — 3 Dec, CONFIRMED, Reuters (Senat lolos
   bulat 2 Des; menunggu tanda tangan Trump)
9. Hezbollah vows more protests — 3 Dec, CONFIRMED, Reuters (Beirut)
10. Storm floods 20,000 tents — 3 Dec, CONFIRMED, MSF (Gaza)
11. 224 feared dead off Mauritania — 3 Dec, REPORTED, BBC (toll disputed)
12. Kim heads home — 3 Dec, CONFIRMED, Yonhap (kereta, kunjungan usai)
13. November breaks 2°C — 3 Dec, OFFICIAL, Copernicus (2,05°C)

### ALSO ON 3–4 DECEMBER (17)
14. Trump speaks at Reagan defence forum, Simi Valley — 4 Dec
15. 25 killed across Ukraine; Russia warns diplomats to leave Kyiv — 3 Dec
16. 3,915 missing declared dead from August floods (Nepal) — 3 Dec
17. Flood toll passes 355 after Cyclone Ditwah (Sri Lanka) — 3 Dec
18. Houthi missile debris hits Riyadh tower, 4 injured — 3 Dec
19. Israel approves pilot entry of foreign force (Gaza) — 3 Dec
20. Air raids kill 70+ civilians over three days (Myanmar) — 3 Dec
21. Bitcoin plunges below $53,000, down 12% — 3 Dec
22. 122 bodies found in funeral home (South Africa) — 3 Dec
23. Pope condemns West Bank church attacks — 3 Dec
24. Parliament passes Delimitation Bill; 850 seats (India) — 3 Dec
25. Pentagon confirms China tested a space weapon — 3 Dec
26. Supreme Court signals doubt on rifle bans (USA) — 3 Dec
27. UAE quits Sudan Quad; UN warns of famine risk — 3 Dec
28. 19mn acutely hungry as famine warning grows (Sudan) — 3 Dec
29. Record 15,754 migrants reach Canary Islands in Nov — 3 Dec
30. Petrol output falls 24% in November (Russia) — 3 Dec

### DATE CHECK (strip pink — yang DIKELUARKAN)
Kim reaches Beijing 1 Dec · Buffett & Michael Caine died 1 Dec ·
Estonia shuts Russia border 1 Dec.

### Strip angka
13 killed (Kyiv, 2 days) · 224 feared dead (Mauritania) ·
2.05°C (November) · 3,915 missing dead (Nepal) · $265bn (TSMC) ·
20,000 Gaza tents flooded.

## Verifikasi visual (dibaca langsung dari PNG 1024×1024 v1.1)
- Header navy: "THE WORLD IN ONE DAY" + "Friday 4 December 2026" serif +
  "30" biru + "30 STORIES · 18 REGIONS · SOURCES ON EVERY SCENE" ✅
- Sub-headline 1 baris (4 cerita teratas) ✅
- Strip angka 6 sel, angka merah + label ✅
- 3 hero: ilustrasi + badge merah + kategori + headline 2 baris + dek
  2 baris + "Source: … · 4 Dec" + chip ✅ (dek TSMC tanpa '10 fabs' ✅)
- 10 scene kecil: ilustrasi + badge + kategori + headline 2 baris + dek
  2 baris + "sumber · tanggal" + chip ✅ (Clipper badge "20:14 UTC" +
  "NASA · 3 Dec" ✅; Epstein "Epstein bill awaits Trump" ✅; Hezbollah
  badge "VOWS MORE" + headline "Hezbollah vows more protests" ✅;
  semua 8 dek pendek muat 2 baris, tidak ada yang terpotong
  di tengah kalimat ✅)
- Peta: grid dot + 12 pin bernomor (1–5, 7–13; #6 Clipper tanpa pin —
  flyby, bukan tempat; #13 dipin di Reading, markas Copernicus) ✅
- ALSO ON 2 kolom × 9 baris, 17 item + tanggal per item ✅
  (Afrika Selatan tanpa 'fraud probe' ✅)
- DATE CHECK pink 1 baris ✅ · Footer navy 2 baris (klaim tanggal 3–4 Des
  + HOW SURE "...Sources named on every scene.") ✅
- **Tidak ada teks overflow / tumpang tindih yang terlihat** (dicek visual
  penuh render v1.1; cek overflow dek di stdout: 0 overflows).

## Uji 300px (WAJIB) — LOLOS dengan catatan jujur
Render 300×300 dilihat langsung: judul tanggal + angka "30", strip
angka merah, 3 hero (headline hero terbaca), grid 10 scene + badge,
peta + ALSO ON, strip DATE CHECK pink, footer — **hierarki bertahan
penuh**. Catatan jujur: dek scene kecil + item ALSO ON tidak terbaca
kata-per-kata di 300px (~4px) — sama seperti pemenang 20261203 dan
v2.1; ini batas wajar infografik 30 cerita di 300px.

## Hal yang belum pasti / catatan jujur
1. **Proporsi tanggal (risiko terbesar, sudah di-mock-judge):** hanya 5/13
   scene bertanggal 4 Des; 8 scene 3 Des. Juri bisa menilai ini
   "edisi 3 Des". Mitigasi v1.1: ketiga hero + 2 scene kecil = 4 Des,
   tanggal tampil di tiap scene, footer jujur "3–4 December (any time
   zone)", DATE CHECK eksplisit. **v2 (5 Des) HARUS ganti scene 3 Des
   dengan cerita 4 Des penuh** begitu siklus berita 4 Des lengkap.
2. **Angka 224 Mauritania:** toll disputed (sumber lain 100+); chip
   REPORTED (bukan CONFIRMED) — sudah benar di gambar.
3. **Map 30% lebar, bukan ≥35% standar 25 Nov:** standar 25 Nov bilang
   map min 35% lebar — itu untuk layout lama (map full-width + list).
   Di template pemenang, map kecil + ALSO ON di sampingnya; map 304/1024
   = 30%. Pemenang 20261203 juga pakai map kecil yang sama. **Sye
   menerima map 30% sebagai sesuai template pemenang (email 06:09 WIB)
   — bukan gagal, tidak perlu layout ulang.**
4. **Ilustrasi PIL sederhana** (bentuk datar geometris) — setara gaya
   pemenang (mereka juga bentuk sederhana), tapi kurang detail dibanding
   entri yang digambar tangan. Gavel hero 1 hampir tak terlihat (minor).
5. **Peta:** grid dot equirectangular buatan sendiri (bukan shapefile) —
   bentuk benua dikenali, tapi peta bergaya, bukan presisi.
6. **Sumber berita:** diriset via pencarian web 4 Des ~05:45–06:00 WIB
   (Reuters, BBC, AFP, AP, Yonhap, NASA, Copernicus, MSF, UN). Tidak ada
   akses feed berita langsung; tanggal per cerita dicatat di MOCK_JUDGE.md.
7. **Determinisme:** v1 direproduksi byte-identik di sesi ini (md5
   `33e5cd3a…`); v1.1 rebuild 2× → md5 identik `477a93b6…`. File < 1 MiB
   (191.160 B) dan 1024×1024 — **lolos syarat format yang membunuh v2.1**.
8. **18 REGIONS:** hitungan Sye — 17 wilayah geografis + UK (Copernicus,
   Reading, pin #13).

## Paket untuk Sye (v1.1)
- `news-image-20261204.png` (md5 `477a93b6d0eafcb28068e2221b1bef55`)
- `build_news_image.py` + `worldmap.py` (re-authored v1.1)
- `VERIFIKASI.md` (file ini) + `work/STUDI_PEMENANG.md` + `work/MOCK_JUDGE.md`
- `session-files/news-image-20261204-v1.1-build.jsonl` (transcript ASLI)
  + `muse-usage-04-v1.1.jsonl` (usage row nyata)
- `news-image-20261204_300px.png` (bukti tes 300px)
- `work/v1_reference/` (skrip v1 untuk diff) + `work/run_logged.py` (perekam sesi)

## TIDAK dilakukan
Submit / upload apa pun. Pengiriman ke Sye menunggu verifikasi ulang Sye
+ persetujuan Boss untuk submit.
