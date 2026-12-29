# Konsep Tulisan Pengantar — `iiijul.id`

> **Metadata Terbit (The SEO Framework / WordPress.com `iiijul.id`)**
> - **Judul Utama:** Di Balik Angka 5 Persen: Membaca Pertumbuhan Ekonomi Indonesia Lewat Data Lapangan (2011–2026)
> - **Alternatif Judul Singkat:** Membaca Angka Pertumbuhan Ekonomi Indonesia Lewat Data Lapangan
> - **Slug:** `membaca-pertumbuhan-ekonomi-indonesia`
> - **Kategori / Penempatan:** Portfolio `#04` (Halaman Interaktif) atau Esai Data Ekonomi
> - **Ringkasan / Meta Description (`<= 155 karakter`):** Membandingkan angka pertumbuhan PDB resmi BPS (2011–2026, 63 kuartal) dengan 12 indikator sektor riil dan survei pengeluaran rumah tangga.

---

## Naskah Pengantar (Gaya Editorial `iiijul.id`)

Setiap kali Badan Pusat Statistik mengumumkan pertumbuhan ekonomi kuartalan di kisaran 5 persen, reaksi yang muncul di ruang publik hampir selalu serupa: angka di atas kertas terlihat stabil, tetapi obrolan di warung kopi, laporan penjualan ritel, hingga angka konsumsi semen kerap bercerita lain.

Pertanyaan ini sebenarnya bukan soal percaya atau tidak percaya pada statistik resmi. Neraca nasional memang disusun dengan kaidah akuntansi makro yang luas, sementara warga dan pelaku usaha merasakan ekonomi lewat transaksi harian yang jauh lebih sempit. Karena itu, alih-alih berhenti pada debat kesan, saya mencoba merapikan data terbuka sepanjang 63 kuartal (2011 Q2 hingga 2026 Q4*) ke dalam satu halaman kerja interaktif agar siapa pun bisa membandingkannya sendiri.

Dashboard di bawah ini mengumpulkan Berita Resmi Statistik (BRS) BPS, survei Bank Indonesia (Penjualan Eceran, Keyakinan Konsumen, Harga Properti Residensial, dan kredit perbankan), laporan APBN KiTa Kementerian Keuangan, data penjualan semen ASI, penjualan mobil Gaikindo, PMI Manufaktur S&P Global, serta data kelas pengeluaran Susenas dan ketenagakerjaan Sakernas.

### Apa yang bisa Anda periksa di dalamnya?

Halaman ini dibagi menjadi tiga bagian utama yang saling terhubung. Kuartal yang Anda pilih di pojok kanan atas otomatis berlaku di seluruh grafik dan tabel:

1. **Komponen PDB dan Pos Penyeimbang (`01`)**  
   Bagian ini membedah lima komponen utama pengeluaran (konsumsi rumah tangga, investasi, belanja pemerintah, ekspor, dan impor) serta memperlihatkan peran pos inventori dan selisih statistik. Pada data 2017–2026 di luar tahun pandemi, pos penyeimbang ini berkorelasi negatif sangat kuat (`r = −0,98`) terhadap jumlah lima komponen utama. Ketika lima komponen utama bergejolak tajam—seperti lonjakan 6,51% pada kuartal III 2025—pos penyeimbang menahannya kembali mendekati 5,04%.

2. **Angka BPS vs Data Lapangan (`02`)**  
   Ini adalah inti perbandingan. Tanpa memasukkan asumsi awal buatan, model statistik memetakan pola hubungan historis indikator lapangan dengan konsumsi rumah tangga, investasi bangunan, dan investasi mesin (dengan rentang statistik 95% sebagai acuan awal). Pada mode **Perkiraan Sebelum Rilis**, indikator dikelompokkan menjadi empat faktor ringkas berbasis data normal `2011 Q2–2024 Q4` ex-COVID (`N = 47`, tanpa imputasi paksa) ditambah kanal fiskal belanja APBN yang dihitung eksplisit agar lonjakan belanja pemerintah seperti `2026 Q1` (`+0,21 poin`) dan `2026 Q2` (`+0,20 poin`) ikut tercermin. Dari sini terlihat kuartal yang selaras, yang **perlu dicermati**—misalnya kuartal II 2025 (BPS `5,12%` vs data lapangan `4,61%`, selisih `+0,51 poin` di dekat batas atas `±0,57%`, saat investasi bangunan tumbuh `4,89%` padahal semen turun `2,2%` dan properti melemah `3,8%`)—hingga yang melampaui batas atas 95% seperti kuartal I dan II 2026 (`5,61%` vs `4,91%` dan `5,29%` vs `4,66%`). Anda juga bisa menggeser nilai tiap indikator untuk melihat dampaknya sendiri.

3. **Kelas Menengah dan Daya Beli Warga (`03`)**  
   Bagian terakhir menjawab pertanyaan mengapa pertumbuhan 5 persen sering terasa lambat di sebagian besar rumah tangga. PDB resmi menimbang setiap rupiah pengeluaran, sehingga bobotnya condong ke kelompok pengeluaran atas dan sektor padat modal. Jika kita menimbang setiap warga secara setara berdasarkan porsi penduduk Susenas—dan menghitung beban penyusutan porsi kelas menengah dari 21,45% pada 2019 menjadi sekitar 16,55%—terlihat jelas mengapa laju pertumbuhan yang dirasakan rata-rata penduduk berada di bawah angka makro nasional.

### Catatan keterbatasan

Alat ini dibuat sebagai lembar kerja pembanding data terbuka, bukan pengganti perhitungan resmi neraca nasional BPS. Beberapa hal perlu dibaca dengan jujur: indikator bulanan tidak mencakup seluruh sektor jasa non-formal; beberapa *slider* pada model komponen diberi tanda `β = 0` karena efeknya terserap oleh indikator lain yang lebih dominan dalam regularisasi Ridge; data Susenas dirilis resmi pada kuartal I (Maret) dan Sakernas pada Februari serta Agustus sehingga kuartal antaranya merupakan hasil interpolasi; sementara angka kuartal IV 2026 bertanda bintang (`2026 Q4*`) masih bersifat perkiraan sementara dari data parsial akhir tahun.

Dengan latar belakang hukum, tentu saya tidak menyusun kerangka substansi ekonomi di balik halaman ini sendirian. Kontribusi besar dalam perumusan analisis dan struktur datanya datang dari rekan saya, [Muhamad Ameer Noor](https://www.linkedin.com/in/muhamad-ameer-noor/).

Silakan mulai dari tab **00 Pengantar & Panduan** di bawah untuk melihat cuplikan cepat, atau langsung loncat ke salah satu kuartal yang ingin Anda periksa.

---

## Blok Gutenberg Siap Tempel ke WordPress (`iiijul.id`)

```html
<!-- wp:paragraph -->
<p>Setiap kali Badan Pusat Statistik mengumumkan pertumbuhan ekonomi kuartalan di kisaran 5 persen, reaksi yang muncul di ruang publik hampir selalu serupa: angka di atas kertas terlihat stabil, tetapi obrolan sehari-hari, laporan penjualan ritel, hingga angka konsumsi semen kerap bercerita lain.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Pertanyaan ini sebenarnya bukan soal percaya atau tidak percaya pada statistik resmi. Neraca nasional disusun dengan kaidah akuntansi makro yang luas, sementara warga dan pelaku usaha merasakan ekonomi lewat transaksi harian yang jauh lebih konkret. Alih-alih berhenti pada debat kesan, halaman ini merapikan data terbuka 2011–2026 (63 kuartal) ke dalam satu dashboard interaktif agar siapa pun bisa membandingkannya sendiri.</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"level":3} -->
<h3 class="wp-block-heading">Tiga hal yang bisa Anda cek</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul class="wp-block-list">
<li><strong>Komponen PDB dan pos penyeimbang (01):</strong> melihat sumbangan konsumsi, investasi, belanja pemerintah, ekspor, dan impor, serta bagaimana pos inventori dan selisih statistik meredam gejolak PDB ke kisaran 5 persen.</li>
<li><strong>Angka BPS vs data lapangan (02):</strong> membandingkan rilis resmi BPS dengan pola 12 indikator sektor riil (menggunakan acuan awal rentang statistik 95%, empat faktor ringkas, dan kanal fiskal APBN yang dihitung terpisah), lengkap dengan simulasi interaktif serta penanda <code>β = 0</code> pada indikator yang tidak aktif di model komponen.</li>
<li><strong>Kelas menengah dan daya beli warga (03):</strong> menghitung pengaruh susutnya porsi kelas menengah (Susenas), efisiensi investasi (ICOR), dan pekerja informal (Sakernas), serta membandingkan PDB berbobot rupiah dengan rata-rata pertumbuhan per warga.</li>
</ul>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p><em>Catatan:</em> Dashboard ini adalah alat pembanding berbasis data publik (BPS, Bank Indonesia, Kemenkeu, ASI, Gaikindo, dan S&amp;P Global), bukan pengganti perhitungan resmi neraca nasional BPS. Kuartal bertanda bintang (2026 Q4*) masih berupa perkiraan sementara. Dengan latar belakang hukum, kerangka substansi ekonomi di balik halaman ini tidak saya susun sendiri—peran besarnya datang dari rekan saya, <a href="https://www.linkedin.com/in/muhamad-ameer-noor/" target="_blank" rel="noopener noreferrer">Muhamad Ameer Noor</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[ekonomibeda_audit_dashboard]
<!-- /wp:shortcode -->
```
