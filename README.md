# Ekonomibeda — Membaca Pertumbuhan Ekonomi Indonesia Lewat Data Lapangan (2011–2026)

Observatorium ekonometrika dan dashboard interaktif berbasis data terbuka untuk membandingkan rilis pertumbuhan PDB kuartalan resmi BPS (`2011 Q2 – 2026 Q4*`, 63 kuartal) dengan 12 indikator sektor riil, kanal fiskal APBN, serta survei pengeluaran rumah tangga Susenas dan ketenagakerjaan Sakernas.

- **Live Dashboard:** https://iiijul.id/membaca-pertumbuhan-ekonomi-indonesia/
- **Portfolio Index:** https://iiijul.id/portfolio/

## Fitur Utama Dashboard

1. **Komponen PDB & Pos Penyeimbang (`01`)** — Dekomposisi lima komponen utama pengeluaran (konsumsi rumah tangga, investasi, belanja pemerintah, ekspor, impor) serta peran inventori dan selisih statistik (*r = −0,98* terhadap agregat 5 komponen utama pada data ex-COVID 2017–2026).
2. **Angka BPS vs Data Lapangan (`02`)** — Perbandingan rilis resmi BPS dengan model *Centered LOOCV Ridge* dan *Dynamic Factor PCA* berbasis data normal `2011 Q2 – 2024 Q4` ex-COVID (`N = 47`, 0% imputasi) ditambah kanal fiskal belanja APBN eksplisit, lengkap dengan interval prediksi 95% dan simulator *slider* interaktif.
3. **Kelas Menengah & Daya Beli Warga (`03`)** — Analisis penyusutan porsi kelas menengah (Susenas), efisiensi investasi (ICOR), pekerja informal (Sakernas), serta perbandingan pertumbuhan PDB berbobot rupiah terhadap pertumbuhan rata-rata per penduduk.

## Struktur Repositori

| File / Folder | Deskripsi |
| :--- | :--- |
| `pipeline_ekonometrika.py` | Pipeline pembersihan data, pemodelan ekonometrika (Ridge & PCA), dan dekomposisi akuntansi |
| `build_dashboard_and_notebook.py` | Generator dashboard HTML mandiri (`dashboard_ekonometrika_terpadu_2017_2026.html`), notebook Jupyter, dan bundel plugin WordPress |
| `test_pipeline_and_dashboard.py` | 8 uji otomatis identitas akuntansi, ekonometrika, provenans data, UI Swiss, dan plugin WP |
| `leading_indicators_dan_susenas_2011_2026.csv` | Dataset utama 63 kuartal (2011–2026) |
| `leading_indicators_dan_susenas_2016_2026.csv` | Subset kuartalan 2016–2026 |
| `hasil_nowcasting_dan_dekomposisi_2017_2026.csv` | Output hasil nowcasting dan dekomposisi kuartalan |
| `data_provenance_2016_2026.json` | Metadata sumber data (BPS, BI, Kemenkeu, ASI, Gaikindo, S&P Global) dan aturan agregasi |
| `model_bundle_2017_2026.json` | Parameter model, koefisien, dan metrik kalibrasi |
| `wp-plugin/ekonomibeda-audit-dashboard/` | Plugin WordPress `[ekonomibeda_audit_dashboard]` untuk deployment di `iiijul.id` |
| `konsep_tulisan_pengantar_iiijul_id.md` | Naskah pengantar editorial dan blok Gutenberg |

## Menjalankan Ulang Pipeline & Uji Verifikasi

```bash
python3 pipeline_ekonometrika.py
python3 build_dashboard_and_notebook.py
python3 test_pipeline_and_dashboard.py
```

## Sumber Data & Kredit

Data dikompilasi dari rilis publik BPS (BRS PDB Triwulanan ADHK 2010, Susenas, Sakernas, Ekspor-Impor BEC), Bank Indonesia (SPE/IPR, SK/IKK, SHPR, SEKI), Kementerian Keuangan (APBN KiTa & LKPP), Asosiasi Semen Indonesia (ASI), Gaikindo, dan S&P Global Indonesia Manufacturing PMI.

Kerangka substansi ekonomi dan struktur analisis dikembangkan bersama [Muhamad Ameer Noor](https://www.linkedin.com/in/muhamad-ameer-noor/).

> *Catatan:* Proyek ini merupakan alat pembanding berbasis data terbuka, bukan pengganti perhitungan resmi neraca nasional BPS.
