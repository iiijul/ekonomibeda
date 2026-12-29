# Panduan & Blok Siap Pakai Deployment ke `iiijul.id` (`wpcom_site: 68432455`)

Paket plugin WordPress telah dibundel di `wp-plugin/ekonomibeda-audit-dashboard.zip` (v1.0.0), selaras penuh dengan desain Swiss International Typographic `iiijul.id` (*in litera, in cortice*) dan alur kerja `iiijul-deploy-portfolio`.

## 1. Langkah Aktivasi Plugin & Halaman Baru
1. Unggah dan aktifkan `wp-plugin/ekonomibeda-audit-dashboard.zip` pada **WP Admin → Plugins → Add New → Upload Plugin**.
2. Buat Halaman WordPress baru dengan slug `audit-pertumbuhan-ekonomi` (Judul: `Audit Forensik & Nowcasting PDB Indonesia (2017–2026)`) berisi blok shortcode:

```html
<!-- wp:shortcode -->
[ekonomibeda_audit_dashboard]
<!-- /wp:shortcode -->
```

## 2. Blok Kartu Portfolio `#04` untuk Halaman `Portfolio` (Page ID `1265`)
Tambahkan di bawah item `#03` pada `https://iiijul.id/portfolio/`:

```html
<!-- wp:group {"style":{"border":{"bottom":{"color":"rgba(17,17,17,0.12)","style":"solid","width":"1px"}},"spacing":{"margin":{"top":"0","bottom":"24px"},"padding":{"top":"24px","bottom":"24px"}}},"layout":{"type":"flow"}} -->
<div class="wp-block-group" style="border-bottom-color:rgba(17,17,17,0.12);border-bottom-style:solid;border-bottom-width:1px;margin-top:0;margin-bottom:24px;padding-top:24px;padding-bottom:24px">
<!-- wp:paragraph {"className":"swiss-section-label","style":{"spacing":{"margin":{"bottom":"8px"}}}} -->
<p class="swiss-section-label" style="margin-bottom:8px">04 · Ekonomi &amp; Ekonometrika</p>
<!-- /wp:paragraph -->

<!-- wp:heading {"style":{"spacing":{"margin":{"top":"0","bottom":"12px"}}}} -->
<h2 class="wp-block-heading" style="margin-top:0;margin-bottom:12px"><a href="https://iiijul.id/audit-pertumbuhan-ekonomi/">Audit Forensik &amp; Dual-Mode Nowcasting PDB Indonesia (2017–2026)</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Observatorium ekonometrika interaktif bebas bias prior (<em>Centered LOOCV Ridge</em> &amp; <em>Dynamic Factor PCA</em>) untuk menguji plausibilitas rilis pertumbuhan ekonomi kuartalan BPS terhadap indikator fisik sektoral, mengurai perataan Diskrepansi Statistik (<em>r = −0,98</em>), membedah investasi bangunan vs mesin/impor barang modal, serta membandingkan pertumbuhan PDB berbobot Rupiah dengan pertumbuhan demokratis rumah tangga Susenas.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {"style":{"spacing":{"margin":{"top":"16px","bottom":"0"}}}} -->
<p style="margin-top:16px;margin-bottom:0"><strong><a href="https://iiijul.id/audit-pertumbuhan-ekonomi/">Buka observatorium interaktif →</a></strong> &nbsp;·&nbsp; <a href="https://iiijul.id/wp-content/plugins/ekonomibeda-audit-dashboard/assets/index.html?v=1.0.0" target="_blank" rel="noopener">Mode layar penuh ↗</a></p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
```

## 3. Sinkronisasi Navigasi `HALAMAN` (Nav ID `973`)
Tambahkan tautan submenu di bawah dropdown `Portfolio ⌄` menuju `https://iiijul.id/audit-pertumbuhan-ekonomi/` dengan label `Audit Forensik PDB Indonesia`.
