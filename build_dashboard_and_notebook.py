#!/usr/bin/env python3
"""
Generator Dashboard HTML Swiss Editorial (iiijul.id Ready), Paket Plugin WordPress & Notebook
=============================================================================================
Menghasilkan:
  1. `dashboard_ekonometrika_terpadu_2017_2026.html`
     - Desain Swiss International Typographic selaras `iiijul.id` (in litera, in cortice):
       Paper `#F7F7F5`, Ink `#111111`, Hairline `#D8D8D4`, Swiss Red `#C41E14`, Deep Teal `#0F6E5E`,
       tipografi `Plus Jakarta Sans` + `Helvetica Neue` + `JetBrains Mono` (`tabular-nums`).
     - Bebas horizontal overflow di mobile (`<= 781px` / `390px`), tinggi kontrol seragam pada grid 4px,
       sumbu Y interval manusiawi (`0,5%` step), garis batas Kalibrasi vs Out-of-Sample Audit,
       serta matriks Dumbbell/Bar Horizontal untuk bedah komponen (menggantikan grafik batang ganda yang bising).
     - Deteksi otomatis `iframe` (`window.self !== window.top`) + `ResizeObserver` `postMessage` auto-height
       untuk penyematan mulus tanpa *double-scrollbar* di WordPress.com Atomic (`iiijul.id`).
  2. `wp-plugin/ekonomibeda-audit-dashboard/` & `wp-plugin/ekonomibeda-audit-dashboard.zip`
     - Paket plugin WordPress mandiri (`[ekonomibeda_audit_dashboard]`) siap unggah ke `iiijul.id`,
       lengkap dengan tombol "Buka layar penuh ↗" (`?v=1.0.0`, bebas parameter terlarang `?m=`) & snippet blok Gutenberg.
  3. Sinkronisasi Notebook `.ipynb`.
"""

from __future__ import annotations
import glob
import json
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PLUGIN_VERSION = "1.0.0"


def build_html(bundle: dict) -> str:
    clean_bundle = json.loads(json.dumps(bundle, ensure_ascii=False))
    status_replacements = {
        "Anomali Upside Kuat (>+0,50 pp; Konsensus Multi-Model)": "Di Atas Pola Kuat (>+0,50%; 4 Model Sepakat)",
        "Tidak Wajar / Klaim Berlebih (>Batas PI 95%)": "Di Atas Rentang Wajar (95%)",
        "Waspada / Divergensi Upside (0,30–0,50 pp)": "Perlu Dicermati (+0,30 s.d. +0,50%)",
        "Waspada Upside (+0,30 s.d. +0,50 pp)": "Perlu Dicermati (+0,30 s.d. +0,50%)",
        "Moderasi / Di Bawah Indikator (-0,30 s.d. -0,50 pp)": "Sedikit di Bawah Pola (-0,30 s.d. -0,50%)",
        "Konservatif / Di Bawah Indikator (<-0,50 pp)": "Di Bawah Pola (<-0,50%)",
        "Konservatif (<-0,50 pp)": "Di Bawah Pola (<-0,50%)",
        "Wajar / Selaras (≤±0,30 pp)": "Sesuai Pola",
        "Wajar / Selaras": "Sesuai Pola",
    }
    for rec in clean_bundle.get("records", []):
        st = rec.get("plaus_status", "")
        if st in status_replacements:
            rec["plaus_status"] = status_replacements[st]
    bundle_json = json.dumps(clean_bundle, ensure_ascii=False)
    html_template = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Membaca Angka Pertumbuhan Ekonomi Indonesia (2011–2026) — iiijul.id</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  #id-macro-root, #id-macro-root[data-theme="light"] {
    --p-canvas: #F7F7F5;
    --d-card: #FFFFFF;
    --d-subtle: #EFEFE9;
    --p-ink: #111111;
    --p-ink-sec: #3A3A38;
    --d-muted: #686863;
    --d-border: rgba(17, 17, 17, 0.12);
    --d-rule-strong: #111111;
    --d-red: #C41E14;
    --d-red-soft: rgba(196, 30, 20, 0.08);
    --d-teal: #0F6E5E;
    --d-teal-soft: rgba(15, 110, 94, 0.10);
    --d-amber: #A15C07;
    --d-indigo: #2B4C7E;
    --font-display: 'Helvetica Neue', Helvetica, 'Plus Jakarta Sans', Arial, sans-serif;
    --font-sans: 'Plus Jakarta Sans', 'Helvetica Neue', Helvetica, Arial, sans-serif;
    --font-mono: 'JetBrains Mono', ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace;
  }

  #id-macro-root[data-theme="dark"] {
    --p-canvas: #121211;
    --d-card: #1A1A18;
    --d-subtle: #242421;
    --p-ink: #F2F0EA;
    --p-ink-sec: #C8C5BC;
    --d-muted: #8E8B82;
    --d-border: rgba(242, 240, 234, 0.11);
    --d-rule-strong: #F2F0EA;
    --d-red: #F05248;
    --d-red-soft: rgba(240, 82, 72, 0.14);
    --d-teal: #3CC5AE;
    --d-teal-soft: rgba(60, 197, 174, 0.13);
    --d-amber: #EAB308;
    --d-indigo: #7DA2D9;
  }

  *, *::before, *::after {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    max-width: 100%;
    overflow-x: hidden;
    background: #F7F7F5;
  }

  #id-macro-root {
    background: var(--p-canvas);
    color: var(--p-ink);
    font-family: var(--font-sans);
    font-size: 13px;
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    padding: 20px 28px 40px;
    width: 100%;
    max-width: 100%;
    overflow-x: clip;
  }

  /* Penyesuaian otomatis saat disematkan sebagai iframe di halaman WordPress iiijul.id */
  #id-macro-root[data-embed="iframe"] {
    padding: 8px 12px 20px;
    min-height: auto;
  }

  #id-macro-root .mono, #id-macro-root .num {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
  }

  #id-macro-root .app-shell {
    max-width: 1360px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 20px;
    min-width: 0;
  }

  /* SWISS EDITORIAL TOP INDEX BAR */
  #id-macro-root .top-nav {
    background: var(--p-canvas);
    border-top: 2px solid var(--d-rule-strong);
    border-bottom: 1px solid var(--d-border);
    padding: 16px 0;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    flex-wrap: wrap;
    gap: 16px;
    position: sticky;
    top: 0;
    z-index: 50;
    min-width: 0;
  }

  #id-macro-root[data-embed="iframe"] .top-nav {
    position: static;
  }

  #id-macro-root .brand-block {
    min-width: 0;
    flex: 1 1 320px;
  }

  #id-macro-root .brand-eyebrow {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 500;
    color: var(--d-muted);
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 4px;
  }

  #id-macro-root .swiss-mark {
    width: 8px;
    height: 8px;
    background: var(--d-red);
    display: inline-block;
    flex-shrink: 0;
  }

  #id-macro-root .brand-title {
    font-family: var(--font-display);
    font-size: 17px;
    font-weight: 600;
    letter-spacing: -0.015em;
    line-height: 1.25;
    color: var(--p-ink);
  }

  #id-macro-root .nav-controls {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    min-width: 0;
  }

  /* SWISS SEGMENTED CONTROLS & STEPPER */
  #id-macro-root .q-stepper {
    display: inline-flex;
    align-items: center;
    background: var(--d-card);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    height: 32px;
    min-width: 0;
    max-width: 100%;
  }

  #id-macro-root .q-step-btn {
    background: transparent;
    border: none;
    color: var(--p-ink);
    width: 32px;
    height: 30px;
    cursor: pointer;
    font-family: var(--font-mono);
    font-size: 13px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: background-color 0.14s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #id-macro-root .q-step-btn:hover {
    background: var(--d-subtle);
  }

  #id-macro-root .q-stepper select {
    background: transparent;
    color: var(--p-ink);
    border: none;
    border-left: 1px solid var(--d-border);
    border-right: 1px solid var(--d-border);
    height: 30px;
    padding: 0 8px;
    font-family: var(--font-mono);
    font-size: 11.5px;
    font-weight: 500;
    cursor: pointer;
    outline: none;
    min-width: 0;
    max-width: 240px;
    text-overflow: ellipsis;
  }

  #id-macro-root .seg-group {
    display: inline-flex;
    border: 1px solid var(--d-border);
    background: var(--d-card);
    border-radius: 2px;
    overflow: hidden;
  }

  #id-macro-root .seg-btn {
    background: transparent;
    color: var(--d-muted);
    border: none;
    height: 32px;
    padding: 0 12px;
    cursor: pointer;
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 500;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: background-color 0.14s cubic-bezier(0.22, 1, 0.36, 1), color 0.14s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #id-macro-root .seg-btn + .seg-btn {
    border-left: 1px solid var(--d-border);
  }

  #id-macro-root .seg-btn:hover {
    color: var(--p-ink);
    background: var(--d-subtle);
  }

  #id-macro-root .seg-btn.active {
    background: var(--p-ink);
    color: var(--d-card);
    font-weight: 600;
  }

  /* 4-TAB SWISS MODULE NAVIGATION BAR */
  #id-macro-root .module-tabs {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    border: 1px solid var(--d-border);
    background: var(--d-card);
    border-radius: 2px;
  }

  #id-macro-root .module-tab {
    background: transparent;
    color: var(--d-muted);
    border: none;
    padding: 12px 16px;
    cursor: pointer;
    text-align: left;
    display: flex;
    align-items: baseline;
    gap: 10px;
    font-family: var(--font-sans);
    font-size: 12.5px;
    font-weight: 500;
    border-bottom: 2px solid transparent;
    transition: background-color 0.14s cubic-bezier(0.22, 1, 0.36, 1), color 0.14s cubic-bezier(0.22, 1, 0.36, 1);
    min-width: 0;
  }

  #id-macro-root .module-tab + .module-tab {
    border-left: 1px solid var(--d-border);
  }

  #id-macro-root .module-tab:hover {
    color: var(--p-ink);
    background: var(--d-subtle);
  }

  #id-macro-root .module-tab.active {
    color: var(--p-ink);
    font-weight: 600;
    border-bottom-color: var(--d-red);
    background: var(--d-card);
  }

  #id-macro-root .tab-num {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--d-muted);
    flex-shrink: 0;
  }

  #id-macro-root .module-tab.active .tab-num {
    color: var(--d-red);
    font-weight: 600;
  }

  #id-macro-root .page-view {
    display: none;
    flex-direction: column;
    gap: 16px;
    min-width: 0;
  }

  #id-macro-root .page-view.active {
    display: flex;
  }

  /* EDITORIAL SECTION HEADER (QUIET HAIRLINE, NO BOX-IN-BOX SLOP) */
  #id-macro-root .section-bar {
    padding: 8px 0 16px;
    border-bottom: 1px solid var(--d-border);
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    flex-wrap: wrap;
    gap: 16px;
    min-width: 0;
  }

  #id-macro-root .section-bar h2 {
    font-family: var(--font-display);
    font-size: 18px;
    font-weight: 600;
    letter-spacing: -0.015em;
    margin-bottom: 4px;
    color: var(--p-ink);
  }

  #id-macro-root .section-bar p {
    font-size: 13px;
    color: var(--d-muted);
    max-width: 740px;
    line-height: 1.55;
  }

  /* LANDING PAGE (00 PENGANTAR & PANDUAN) */
  #id-macro-root .landing-hero {
    display: grid;
    grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr);
    gap: 28px;
    align-items: center;
    padding: 16px 0 28px;
    border-bottom: 1px solid var(--d-border);
  }

  #id-macro-root .hero-kicker {
    font-family: var(--font-mono);
    font-size: 11.5px;
    color: var(--d-muted);
    margin-bottom: 12px;
  }

  #id-macro-root .hero-title {
    font-family: var(--font-display);
    font-size: 28px;
    font-weight: 600;
    letter-spacing: -0.025em;
    line-height: 1.18;
    color: var(--p-ink);
    margin-bottom: 14px;
    max-width: 580px;
  }

  #id-macro-root .hero-lead {
    font-size: 14px;
    color: var(--p-ink-sec);
    line-height: 1.65;
    max-width: 560px;
    margin-bottom: 20px;
  }

  #id-macro-root .hero-actions {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
  }

  #id-macro-root .btn-primary-swiss {
    background: var(--p-ink);
    color: var(--d-card);
    border: 1px solid var(--p-ink);
    height: 36px;
    padding: 0 16px;
    border-radius: 2px;
    cursor: pointer;
    font-family: var(--font-sans);
    font-size: 12.5px;
    font-weight: 500;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    transition: background-color 0.14s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.14s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #id-macro-root .btn-primary-swiss:hover {
    background: var(--d-red);
    border-color: var(--d-red);
    color: #FFFFFF;
  }

  #id-macro-root .link-quiet {
    background: transparent;
    border: none;
    color: var(--p-ink-sec);
    font-family: var(--font-sans);
    font-size: 12.5px;
    font-weight: 500;
    padding: 6px 4px;
    border-bottom: 1px solid var(--d-border);
    cursor: pointer;
    text-decoration: none;
    transition: color 0.14s ease, border-color 0.14s ease;
  }

  #id-macro-root .link-quiet:hover {
    color: var(--d-red);
    border-bottom-color: var(--d-red);
  }

  #id-macro-root .snapshot-card {
    background: var(--d-card);
    border: 1px solid var(--d-border);
    border-top: 2px solid var(--d-rule-strong);
    border-radius: 2px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    min-width: 0;
  }

  #id-macro-root .snapshot-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    padding-bottom: 10px;
    border-bottom: 1px solid var(--d-border);
  }

  #id-macro-root .snapshot-figures {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
  }

  #id-macro-root .snap-metric-label {
    font-size: 11.5px;
    color: var(--d-muted);
    margin-bottom: 4px;
  }

  #id-macro-root .snap-metric-val {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 20px;
    font-weight: 600;
    color: var(--p-ink);
    line-height: 1.15;
  }

  #id-macro-root .guide-section {
    padding: 8px 0 12px;
  }

  #id-macro-root .guide-heading {
    font-family: var(--font-display);
    font-size: 16px;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--p-ink);
    margin-bottom: 4px;
  }

  #id-macro-root .guide-sub {
    font-size: 12.5px;
    color: var(--d-muted);
    margin-bottom: 16px;
  }

  #id-macro-root .guide-list {
    border-top: 2px solid var(--d-rule-strong);
    background: var(--d-card);
    border-left: 1px solid var(--d-border);
    border-right: 1px solid var(--d-border);
    border-bottom: 1px solid var(--d-border);
  }

  #id-macro-root .guide-row {
    display: grid;
    grid-template-columns: 44px minmax(0, 220px) minmax(0, 1fr) auto;
    gap: 16px;
    align-items: baseline;
    padding: 16px 20px;
    border-bottom: 1px solid var(--d-border);
    transition: background-color 0.14s ease;
  }

  #id-macro-root .guide-row:last-child {
    border-bottom: none;
  }

  #id-macro-root .guide-row:hover {
    background: var(--p-canvas);
  }

  #id-macro-root .guide-idx {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 600;
    color: var(--d-red);
  }

  #id-macro-root .guide-name {
    font-size: 13.5px;
    font-weight: 600;
    color: var(--p-ink);
  }

  #id-macro-root .guide-desc {
    font-size: 12.5px;
    color: var(--p-ink-sec);
    line-height: 1.55;
  }

  #id-macro-root .case-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
  }

  #id-macro-root .case-card {
    background: var(--d-card);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    cursor: pointer;
    text-align: left;
    transition: border-color 0.14s ease, background-color 0.14s ease;
  }

  #id-macro-root .case-card:hover {
    border-color: var(--p-ink);
    background: var(--p-canvas);
  }

  #id-macro-root .case-meta {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--d-muted);
  }

  #id-macro-root .case-title {
    font-size: 13px;
    font-weight: 600;
    color: var(--p-ink);
    line-height: 1.35;
  }

  #id-macro-root .case-body {
    font-size: 12px;
    color: var(--d-muted);
    line-height: 1.5;
  }

  #id-macro-root .case-cta {
    margin-top: auto;
    padding-top: 6px;
    font-size: 11.5px;
    font-weight: 500;
    color: var(--d-red);
  }

  #id-macro-root .method-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
    padding-top: 16px;
    border-top: 1px solid var(--d-border);
  }

  #id-macro-root .method-col h3 {
    font-size: 12.5px;
    font-weight: 600;
    color: var(--p-ink);
    margin-bottom: 6px;
  }

  #id-macro-root .method-col p {
    font-size: 12px;
    color: var(--d-muted);
    line-height: 1.6;
  }

  #id-macro-root .credit-link {
    color: var(--p-ink-sec);
    text-decoration: none;
    border-bottom: 1px solid var(--d-border);
    transition: color 0.14s ease, border-color 0.14s ease;
  }

  #id-macro-root .credit-link:hover {
    color: var(--d-red);
    border-bottom-color: var(--d-red);
  }

  #id-macro-root kbd {
    font-family: var(--font-mono);
    font-size: 10.5px;
    background: var(--d-card);
    border: 1px solid var(--d-border);
    border-bottom-width: 2px;
    border-radius: 2px;
    padding: 1px 5px;
    color: var(--p-ink-sec);
  }

  #id-macro-root .control-cluster {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    min-width: 0;
  }

  #id-macro-root .btn {
    background: var(--d-card);
    color: var(--p-ink);
    border: 1px solid var(--d-border);
    height: 32px;
    padding: 0 12px;
    border-radius: 2px;
    cursor: pointer;
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 500;
    transition: background-color 0.14s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.14s cubic-bezier(0.22, 1, 0.36, 1), color 0.14s cubic-bezier(0.22, 1, 0.36, 1);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    white-space: nowrap;
  }

  #id-macro-root .btn:hover {
    background: var(--d-subtle);
    border-color: var(--p-ink-sec);
  }

  #id-macro-root .btn.active {
    background: var(--p-ink);
    color: var(--d-card);
    border-color: var(--p-ink);
  }

  #id-macro-root .btn-mode {
    height: 36px;
    padding: 0 14px;
    font-weight: 600;
  }

  #id-macro-root .btn-mode.active {
    background: var(--d-red);
    border-color: var(--d-red);
    color: #FFFFFF;
  }

  #id-macro-root select.clean-select {
    background: var(--d-card);
    color: var(--p-ink);
    border: 1px solid var(--d-border);
    height: 32px;
    padding: 0 10px;
    border-radius: 2px;
    font-family: var(--font-sans);
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
    outline: none;
    min-width: 0;
    max-width: 100%;
    text-overflow: ellipsis;
  }

  /* SWISS KPI STRIP — QUIET MONOCHROME CHROME + ONE VERDICT ACCENT */
  #id-macro-root .kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    border: 1px solid var(--d-border);
    background: var(--d-card);
    border-radius: 2px;
    min-width: 0;
  }

  #id-macro-root .kpi-card {
    padding: 16px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 6px;
    min-width: 0;
    border-right: 1px solid var(--d-border);
  }

  #id-macro-root .kpi-card:last-child {
    border-right: none;
  }

  #id-macro-root .kpi-card.highlight-card {
    background: var(--p-canvas);
    border-top: 2px solid var(--d-red);
  }

  #id-macro-root .kpi-label {
    font-size: 11.5px;
    font-weight: 500;
    color: var(--d-muted);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  #id-macro-root .kpi-val {
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    font-size: 20px;
    font-weight: 600;
    letter-spacing: -0.02em;
    line-height: 1.2;
    color: var(--p-ink);
  }

  #id-macro-root .kpi-val.sm {
    font-size: 15px;
    letter-spacing: -0.01em;
  }

  #id-macro-root .kpi-sub {
    font-size: 11.5px;
    color: var(--d-muted);
    line-height: 1.35;
  }

  /* MAIN WORKSPACE GRID */
  #id-macro-root .workspace-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr);
    gap: 16px;
    align-items: start;
    min-width: 0;
  }

  #id-macro-root .panel {
    background: var(--d-card);
    border: 1px solid var(--d-border);
    border-top: 2px solid var(--d-rule-strong);
    border-radius: 2px;
    padding: 20px;
    min-width: 0;
  }

  #id-macro-root .panel.subtle-top {
    border-top-width: 1px;
    border-top-color: var(--d-border);
  }

  #id-macro-root .panel-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 12px;
    padding-bottom: 12px;
    border-bottom: 1px solid var(--d-border);
    min-width: 0;
  }

  #id-macro-root .panel-title {
    font-family: var(--font-display);
    font-size: 14px;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--p-ink);
  }

  #id-macro-root .panel-subtitle {
    font-size: 12px;
    color: var(--d-muted);
    margin-top: 2px;
  }

  #id-macro-root .var-toggles {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 12px;
  }

  #id-macro-root .var-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    height: 28px;
    padding: 0 10px;
    border-radius: 2px;
    font-size: 11.5px;
    font-weight: 500;
    cursor: pointer;
    border: 1px solid var(--d-border);
    background: var(--p-canvas);
    color: var(--d-muted);
    user-select: none;
    transition: border-color 0.14s ease, color 0.14s ease, background-color 0.14s ease;
  }

  #id-macro-root .var-pill.on {
    background: var(--d-card);
    color: var(--p-ink);
    border-color: var(--p-ink);
  }

  #id-macro-root .swatch {
    width: 8px;
    height: 8px;
    display: inline-block;
    flex-shrink: 0;
  }

  #id-macro-root .chart-frame {
    width: 100%;
    height: 356px;
    position: relative;
    background: var(--p-canvas);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    padding: 8px;
    overflow: hidden;
  }

  #id-macro-root .chart-frame.bar-frame {
    height: 212px;
  }

  #id-macro-root .chart-legend-strip {
    display: flex;
    gap: 16px;
    flex-wrap: wrap;
    margin-top: 12px;
    padding-top: 8px;
    border-top: 1px solid var(--d-border);
    font-size: 11.5px;
    color: var(--d-muted);
  }

  #id-macro-root .legend-item {
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }

  #id-macro-root .legend-line {
    width: 16px;
    height: 2px;
    display: inline-block;
  }

  /* SWISS HORIZONTAL BULLET / DUMBBELL COMPONENT AUDIT TABLE (REPLACES NOISY SECOND BAR CHART) */
  #id-macro-root #p1-comp-table-wrap,
  #id-macro-root #p2-comp-matrix {
    width: 100%;
    max-width: 100%;
    overflow-x: auto;
  }

  #id-macro-root .comp-audit-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
  }

  #id-macro-root .comp-audit-table th {
    position: static;
    background: transparent;
    color: var(--d-muted);
    font-weight: 500;
    font-size: 11px;
    padding: 6px 8px;
    border-bottom: 1px solid var(--d-border);
    cursor: default;
  }

  #id-macro-root .comp-audit-table td {
    padding: 8px;
    border-bottom: 1px solid var(--d-border);
  }

  #id-macro-root .comp-audit-table tr:last-child td {
    border-bottom: none;
  }

  #id-macro-root .gap-track {
    width: 100%;
    min-width: 84px;
    height: 8px;
    background: var(--d-subtle);
    position: relative;
    border-radius: 1px;
  }

  #id-macro-root .gap-zero {
    position: absolute;
    left: 50%;
    top: -2px;
    bottom: -2px;
    width: 1px;
    background: var(--p-ink-sec);
  }

  #id-macro-root .gap-fill {
    position: absolute;
    top: 1px;
    bottom: 1px;
  }

  #id-macro-root .tooltip {
    position: absolute;
    pointer-events: none;
    background: var(--d-card);
    border: 1px solid var(--d-rule-strong);
    border-radius: 2px;
    padding: 10px 12px;
    font-size: 11.5px;
    color: var(--p-ink);
    display: none;
    z-index: 45;
    min-width: 248px;
    max-width: calc(100% - 16px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  }

  #id-macro-root .tooltip-head {
    font-family: var(--font-mono);
    font-weight: 600;
    font-size: 12px;
    padding-bottom: 6px;
    margin-bottom: 6px;
    border-bottom: 1px solid var(--d-border);
    display: flex;
    justify-content: space-between;
    gap: 8px;
  }

  #id-macro-root .tooltip-row {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 3px;
  }

  #id-macro-root .sim-context-box {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    background: var(--p-canvas);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    padding: 10px 12px;
    margin-bottom: 12px;
    flex-wrap: wrap;
    min-width: 0;
  }

  #id-macro-root .decomp-strip {
    background: var(--p-canvas);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    padding: 10px 12px;
    margin-bottom: 12px;
    display: flex;
    flex-direction: column;
    gap: 4px;
    font-size: 11.5px;
  }

  #id-macro-root .decomp-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }

  /* UNIFORM QUIET MONOCHROME SLIDERS (HIGHLIGHT ONLY WHEN MODIFIED) */
  #id-macro-root .slider-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  #id-macro-root .slider-grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
  }

  #id-macro-root .slider-item {
    background: var(--p-canvas);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    padding: 8px 10px;
    min-height: 58px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-width: 0;
  }

  #id-macro-root .slider-item.modified {
    border-color: var(--d-teal);
    background: var(--d-card);
  }

  #id-macro-root .slider-top {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    align-items: center;
    gap: 6px;
    margin-bottom: 6px;
  }

  #id-macro-root .slider-name {
    font-size: 11.5px;
    font-weight: 500;
    color: var(--p-ink-sec);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  #id-macro-root .slider-badges {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-family: var(--font-mono);
    font-size: 10.5px;
    flex-shrink: 0;
  }

  #id-macro-root .tag-meta, #id-macro-root .tag-lag {
    background: var(--d-card);
    color: var(--d-muted);
    border: 1px solid var(--d-border);
    padding: 0 5px;
    height: 18px;
    display: inline-flex;
    align-items: center;
    border-radius: 2px;
  }

  #id-macro-root .tag-zero {
    background: var(--d-subtle);
    color: var(--d-muted);
    border: 1px dashed var(--d-border);
    padding: 0 5px;
    height: 18px;
    display: inline-flex;
    align-items: center;
    border-radius: 2px;
    font-weight: 600;
  }

  #id-macro-root .slider-item.zero-weight {
    opacity: 0.78;
  }

  #id-macro-root .tag-val {
    font-weight: 600;
    font-size: 11.5px;
    color: var(--p-ink);
    min-width: 44px;
    text-align: right;
  }

  #id-macro-root .slider-item.modified .tag-val {
    color: var(--d-teal);
  }

  #id-macro-root input[type=range] {
    -webkit-appearance: none;
    appearance: none;
    width: 100%;
    height: 3px;
    background: var(--d-border);
    border-radius: 0;
    outline: none;
    cursor: pointer;
  }

  #id-macro-root input[type=range]::-webkit-slider-thumb {
    -webkit-appearance: none;
    appearance: none;
    width: 12px;
    height: 12px;
    border-radius: 0;
    background: var(--p-ink);
    border: 1.5px solid var(--d-card);
    outline: 1px solid var(--p-ink);
    cursor: pointer;
  }

  #id-macro-root .slider-item.modified input[type=range]::-webkit-slider-thumb {
    background: var(--d-teal);
    outline-color: var(--d-teal);
  }

  #id-macro-root .sub-divider {
    font-size: 12px;
    font-weight: 600;
    color: var(--p-ink);
    margin: 14px 0 8px;
    padding-bottom: 4px;
    border-bottom: 1px solid var(--d-border);
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    flex-wrap: wrap;
  }

  #id-macro-root .context-note {
    background: var(--p-canvas);
    border: 1px solid var(--d-border);
    border-left: 3px solid var(--d-rule-strong);
    padding: 12px;
    border-radius: 2px;
    font-size: 12px;
    margin-top: 12px;
    line-height: 1.55;
  }

  #id-macro-root .context-note.anomaly { border-left-color: var(--d-red); }
  #id-macro-root .context-note.warn { border-left-color: var(--d-amber); }
  #id-macro-root .context-note.aligned { border-left-color: var(--d-teal); }

  #id-macro-root .cards-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
  }

  #id-macro-root .info-card {
    background: var(--p-canvas);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    min-width: 0;
  }

  #id-macro-root .info-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 8px;
    flex-wrap: wrap;
  }

  #id-macro-root .info-title {
    font-weight: 600;
    font-size: 13px;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  #id-macro-root .pill-badge {
    font-family: var(--font-mono);
    font-size: 10.5px;
    font-weight: 500;
    padding: 2px 6px;
    border-radius: 2px;
    background: var(--d-card);
    border: 1px solid var(--d-border);
    color: var(--d-muted);
    white-space: nowrap;
  }

  #id-macro-root .info-foot {
    font-size: 11px;
    color: var(--d-muted);
    border-top: 1px solid var(--d-border);
    padding-top: 8px;
    margin-top: auto;
  }

  #id-macro-root .search-input {
    background: var(--p-canvas);
    color: var(--p-ink);
    border: 1px solid var(--d-border);
    border-radius: 2px;
    height: 32px;
    padding: 0 12px;
    font-family: var(--font-sans);
    font-size: 12px;
    width: 240px;
    max-width: 100%;
    min-width: 0;
    outline: none;
  }

  #id-macro-root .search-input:focus {
    border-color: var(--p-ink);
  }

  #id-macro-root .table-wrap {
    max-height: 380px;
    width: 100%;
    overflow: auto;
    border: 1px solid var(--d-border);
    border-radius: 2px;
    background: var(--d-card);
  }

  #id-macro-root table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
    text-align: right;
  }

  #id-macro-root th {
    position: sticky;
    top: 0;
    background: var(--d-subtle);
    color: var(--p-ink-sec);
    padding: 8px 10px;
    border-bottom: 1px solid var(--d-border);
    font-size: 11.5px;
    font-weight: 600;
    z-index: 5;
    cursor: pointer;
    user-select: none;
    white-space: nowrap;
  }

  #id-macro-root th:first-child, #id-macro-root td:first-child {
    text-align: left;
  }

  #id-macro-root td {
    padding: 8px 10px;
    border-bottom: 1px solid var(--d-border);
    vertical-align: middle;
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }

  #id-macro-root td.text-cell {
    font-family: var(--font-sans);
    text-align: left;
    white-space: normal;
  }

  #id-macro-root tbody tr {
    cursor: pointer;
  }

  #id-macro-root tbody tr:hover {
    background: var(--p-canvas);
  }

  #id-macro-root tbody tr.selected-row {
    background: var(--d-subtle);
    font-weight: 600;
  }

  #id-macro-root tbody tr.selected-row td:first-child {
    box-shadow: inset 3px 0 0 var(--d-red);
  }

  #id-macro-root .status-pill {
    display: inline-block;
    font-family: var(--font-sans);
    font-size: 11px;
    font-weight: 500;
    padding: 2px 8px;
    border-radius: 2px;
    border: 1px solid var(--d-border);
    background: var(--d-card);
    white-space: nowrap;
  }

  #id-macro-root .pos { color: var(--d-teal); }
  #id-macro-root .neg { color: var(--d-red); }
  #id-macro-root .warn { color: var(--d-amber); }

  #id-macro-root .spec-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    padding: 14px 0 4px;
    border-top: 1px solid var(--d-border);
    font-size: 11.5px;
    color: var(--d-muted);
  }

  /* ===================================================================== */
  /* TABLET & WORDPRESS MOBILE BREAKPOINT (<= 1080px & <= 781px)           */
  /* ===================================================================== */
  @media (max-width: 1080px) {
    #id-macro-root .landing-hero {
      grid-template-columns: minmax(0, 1fr);
      gap: 20px;
    }
    #id-macro-root .guide-row {
      grid-template-columns: 36px minmax(0, 1fr);
      gap: 8px 12px;
    }
    #id-macro-root .guide-desc,
    #id-macro-root .guide-row .btn {
      grid-column: 2 / -1;
    }
    #id-macro-root .case-grid {
      grid-template-columns: minmax(0, 1fr);
    }
    #id-macro-root .method-grid {
      grid-template-columns: minmax(0, 1fr);
    }
    #id-macro-root .workspace-grid {
      grid-template-columns: minmax(0, 1fr);
    }
    #id-macro-root .kpi-grid {
      grid-template-columns: repeat(3, minmax(0, 1fr));
    }
    #id-macro-root .kpi-card {
      border-bottom: 1px solid var(--d-border);
    }
    #id-macro-root .cards-grid {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  @media (max-width: 781px) {
    #id-macro-root {
      padding: 12px 14px 28px;
    }
    #id-macro-root[data-embed="iframe"] {
      padding: 6px 4px 16px;
    }
    #id-macro-root .top-nav {
      position: static;
      padding: 12px 0;
      gap: 12px;
    }
    #id-macro-root .brand-title {
      font-size: 16px;
    }
    #id-macro-root .nav-controls {
      width: 100%;
      justify-content: space-between;
    }
    #id-macro-root .q-stepper {
      flex: 1 1 200px;
      min-width: 0;
    }
    #id-macro-root .q-stepper select {
      flex: 1 1 auto;
      max-width: none;
      min-width: 0;
      width: 0;
    }
    #id-macro-root .comp-audit-table th,
    #id-macro-root .comp-audit-table td {
      padding: 6px 5px;
      font-size: 11px;
    }
    #id-macro-root .gap-track {
      min-width: 52px;
    }
    #id-macro-root .module-tabs {
      grid-template-columns: minmax(0, 1fr);
    }
    #id-macro-root .module-tab + .module-tab {
      border-left: none;
      border-top: 1px solid var(--d-border);
    }
    #id-macro-root .module-tab {
      padding: 10px 14px;
    }
    #id-macro-root .hero-title {
      font-size: 22px;
    }
    #id-macro-root .snapshot-figures {
      grid-template-columns: minmax(0, 1fr);
      gap: 10px;
    }
    #id-macro-root .guide-row {
      padding: 14px;
    }
    #id-macro-root .section-bar {
      padding: 6px 0 14px;
    }
    #id-macro-root .control-cluster {
      width: 100%;
    }
    #id-macro-root .btn-mode {
      flex: 1 1 100%;
      min-height: 40px;
    }
    #id-macro-root .kpi-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    #id-macro-root .kpi-card:nth-child(2n) {
      border-right: none;
    }
    #id-macro-root .kpi-card:last-child {
      grid-column: 1 / -1;
      border-right: none;
      border-bottom: none;
    }
    #id-macro-root .panel {
      padding: 14px;
    }
    #id-macro-root .chart-frame {
      height: 292px;
      padding: 4px;
    }
    #id-macro-root .slider-grid-2 {
      grid-template-columns: minmax(0, 1fr);
    }
    #id-macro-root .search-input {
      width: 100%;
    }
    #id-macro-root .sim-context-box select.clean-select {
      width: 100%;
    }
  }
</style>
</head>
<body>
<div id="id-macro-root" data-theme="light" data-embed="standalone">
<div class="app-shell">

  <!-- SWISS EDITORIAL TOP INDEX BAR -->
  <header class="top-nav">
    <div class="brand-block">
      <div class="brand-eyebrow">
        <span class="swiss-mark"></span>
        <span>Data Ekonomi Indonesia</span>
        <span>·</span>
        <span>2011 Q2 – 2026 Q4*</span>
      </div>
      <h1 class="brand-title">Membaca Angka Pertumbuhan Ekonomi Indonesia</h1>
    </div>

    <div class="nav-controls">
      <div class="q-stepper" title="Ganti kuartal (Panah Kiri / Kanan)">
        <button class="q-step-btn" onclick="stepQuarter(-1)" aria-label="Kuartal sebelumnya">&#8592;</button>
        <select id="global-sel-q" aria-label="Pilih kuartal" onchange="selectSharedQuarter(this.value)"></select>
        <button class="q-step-btn" onclick="stepQuarter(1)" aria-label="Kuartal berikutnya">&#8594;</button>
      </div>

      <div class="seg-group" title="Ganti warna latar (Pintasan: T)">
        <button class="seg-btn active" id="theme-btn-light" onclick="setTheme('light')">Terang</button>
        <button class="seg-btn" id="theme-btn-dark" onclick="setTheme('dark')">Gelap</button>
      </div>
    </div>
  </header>

  <!-- 4-MODULE SWISS ARCHITECTURAL TABS -->
  <nav class="module-tabs" aria-label="Halaman dashboard">
    <button class="module-tab active" id="tab-btn-0" onclick="switchPage(0)">
      <span class="tab-num">00</span>
      <span>Pengantar &amp; Panduan</span>
    </button>
    <button class="module-tab" id="tab-btn-1" onclick="switchPage(1)">
      <span class="tab-num">01</span>
      <span>Komponen PDB &amp; Penyeimbang</span>
    </button>
    <button class="module-tab" id="tab-btn-2" onclick="switchPage(2)">
      <span class="tab-num">02</span>
      <span>Angka BPS vs Data Lapangan</span>
    </button>
    <button class="module-tab" id="tab-btn-3" onclick="switchPage(3)">
      <span class="tab-num">03</span>
      <span>Kelas Menengah &amp; Daya Beli</span>
    </button>
  </nav>

  <!-- ===================================================================== -->
  <!-- HALAMAN 0: LANDING PAGE & PANDUAN PEMANFAATAN DASHBOARD               -->
  <!-- ===================================================================== -->
  <section class="page-view active" id="page-0">
    <div class="landing-hero">
      <div>
        <div class="hero-kicker">04 · Portfolio Ekonomi &amp; Data · iiijul.id</div>
        <h2 class="hero-title">Membaca angka pertumbuhan ekonomi Indonesia lewat data lapangan</h2>
        <p class="hero-lead">Angka pertumbuhan PDB yang diumumkan tiap kuartal sering terasa jauh dari pengalaman belanja sehari-hari, penjualan semen, hingga kredit di lapangan. Halaman ini membandingkan rilis resmi BPS (2011 Q2 – 2026 Q4*, 63 kuartal) dengan 12 indikator sektor riil dan survei pengeluaran rumah tangga secara terbuka.</p>
        <div class="hero-actions">
          <button class="btn-primary-swiss" onclick="switchPage(2)">Lihat Perbandingan Data &#8594;</button>
          <a class="link-quiet" href="#panduan-pakai" onclick="event.preventDefault(); document.getElementById('panduan-pakai').scrollIntoView({behavior:'smooth'});">Lihat cara pemanfaatan &#8595;</a>
        </div>
      </div>

      <div class="snapshot-card">
        <div class="snapshot-head">
          <span style="font-size:12.5px;font-weight:600;color:var(--p-ink);">Cuplikan Kuartal Aktif (<span id="p0-snap-q" class="mono">2025 Q2</span>)</span>
          <span id="p0-snap-status" class="mono" style="font-size:11px;font-weight:600;color:var(--d-red);">-</span>
        </div>
        <div class="snapshot-figures">
          <div>
            <div class="snap-metric-label">Angka Resmi BPS</div>
            <div class="snap-metric-val" id="p0-snap-bps">-</div>
          </div>
          <div>
            <div class="snap-metric-label">Data Lapangan</div>
            <div class="snap-metric-val" id="p0-snap-mod" style="color:var(--d-teal);">-</div>
          </div>
          <div>
            <div class="snap-metric-label">Selisih</div>
            <div class="snap-metric-val" id="p0-snap-gap">-</div>
          </div>
        </div>
        <div id="p0-snap-bars"></div>
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding-top:10px;border-top:1px solid var(--d-border);flex-wrap:wrap;">
          <span style="font-size:11.5px;color:var(--d-muted);">Ganti kuartal di kanan atas untuk melihat periode lain</span>
          <button class="btn" onclick="switchPage(2)">Periksa rinciannya &#8594;</button>
        </div>
      </div>
    </div>

    <div class="guide-section" id="panduan-pakai">
      <div class="guide-heading">Cara memanfaatkan dashboard ini</div>
      <div class="guide-sub">Tiga bagian di atas saling terhubung: kuartal yang Anda pilih di pojok kanan atas otomatis berlaku di semua halaman</div>
      <div class="guide-list">
        <div class="guide-row">
          <span class="guide-idx">01</span>
          <div class="guide-name">Komponen PDB &amp; Penyeimbang</div>
          <div class="guide-desc">Memeriksa sumber pertumbuhan dari 5 komponen utama (konsumsi rumah tangga, investasi, belanja pemerintah, ekspor, dan impor) serta melihat seberapa besar pos inventori dan selisih statistik meredam naik-turunnya angka PDB. Anda dapat menggeser nilai komponen untuk mencoba skenario sendiri.</div>
          <button class="btn" onclick="switchPage(1)">Buka 01 &#8594;</button>
        </div>
        <div class="guide-row">
          <span class="guide-idx">02</span>
          <div class="guide-name">Angka BPS vs Data Lapangan</div>
          <div class="guide-desc">Membandingkan angka resmi BPS dengan pola 12 indikator sektor riil (penjualan ritel BI, IKK, mobil, kredit, PPN, semen, properti, impor barang modal, PMI manufaktur, inflasi, dan suku bunga). Klik titik mana saja pada grafik untuk melihat pemicunya, atau geser indikator untuk melihat dampaknya.</div>
          <button class="btn" onclick="switchPage(2)">Buka 02 &#8594;</button>
        </div>
        <div class="guide-row">
          <span class="guide-idx">03</span>
          <div class="guide-name">Kelas Menengah &amp; Daya Beli</div>
          <div class="guide-desc">Mengurai mengapa pertumbuhan PDB 5% sering terasa lambat di masyarakat. Halaman ini menghitung beban penyusutan kelas menengah (Susenas), efisiensi investasi (ICOR), dan pekerja informal (Sakernas), lalu membandingkan PDB berbobot rupiah dengan rata-rata pertumbuhan per warga.</div>
          <button class="btn" onclick="switchPage(3)">Buka 03 &#8594;</button>
        </div>
      </div>
    </div>

    <div class="guide-section">
      <div class="guide-heading">Tiga contoh yang bisa langsung Anda cek</div>
      <div class="guide-sub">Klik salah satu kartu di bawah untuk langsung membuka kuartal dan halaman terkait</div>
      <div class="case-grid">
        <button class="case-card" onclick="openCase(2, '2025 Q2')">
          <div class="case-meta">Kuartal 2025 Q2 · Halaman 02</div>
          <div class="case-title">BPS mencatat 5,12%, sementara data lapangan di 4,61%</div>
          <div class="case-body">Investasi bangunan di laporan resmi tumbuh 4,89%, padahal penjualan semen turun 2,2% dan properti melemah 3,8%. Selisih utamanya berasal dari sektor konstruksi.</div>
          <div class="case-cta">Buka 2025 Q2 di Perbandingan Data &#8594;</div>
        </button>

        <button class="case-card" onclick="openCase(1, '2025 Q3')">
          <div class="case-meta">Kuartal 2025 Q3 · Halaman 01</div>
          <div class="case-title">Peran pos penyeimbang saat 5 komponen utama melonjak 6,51%</div>
          <div class="case-body">Ketika gabungan konsumsi, investasi, belanja pemerintah, dan ekspor-impor menyentuh 6,51%, pos inventori dan selisih statistik menahan angka akhir (-1,47 poin) kembali ke 5,04%.</div>
          <div class="case-cta">Buka 2025 Q3 di Komponen PDB &#8594;</div>
        </button>

        <button class="case-card" onclick="openCase(3, '2026 Q1')">
          <div class="case-meta">Kuartal 2026 Q1 · Halaman 03</div>
          <div class="case-title">Pengaruh susutnya kelas menengah terhadap potensi tumbuh</div>
          <div class="case-body">Porsi kelas menengah turun dari 21,45% (2019) menjadi 16,55%. Lihat seberapa besar ekonomi bisa pulih jika porsi kelas menengah kembali naik atau rasio ICOR membaik.</div>
          <div class="case-cta">Buka 2026 Q1 di Kelas Menengah &#8594;</div>
        </button>
      </div>
    </div>

    <div class="method-grid">
      <div class="method-col">
        <h3>Sumber data terbuka</h3>
        <p>Seluruh angka dikumpulkan dari rilis publik Berita Resmi Statistik (BRS) BPS, survei Bank Indonesia (SPE, SK, SHPR, SEKI), laporan APBN KiTa Kementerian Keuangan, data semen ASI, penjualan mobil Gaikindo, PMI Manufaktur S&amp;P Global, serta Susenas dan Sakernas BPS (2011–2026).</p>
      </div>
      <div class="method-col">
        <h3>Catatan metode dan batasan</h3>
        <p>Perhitungan di sini adalah alat pembanding berbasis data (regresi Ridge dan faktor dinamis tanpa asumsi awal buatan), bukan pengganti neraca nasional resmi BPS. Angka kuartal bertanda bintang (2026 Q4*) merupakan perkiraan sementara berdasarkan data parsial akhir tahun. Substansi kerangka ekonomi dalam halaman ini disusun bersama <a class="credit-link" href="https://www.linkedin.com/in/muhamad-ameer-noor/" target="_blank" rel="noopener noreferrer">Muhamad Ameer Noor</a>.</p>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- HALAMAN 1: KOMPONEN PDB & POS PENYEIMBANG BPS                         -->
  <!-- ===================================================================== -->
  <section class="page-view" id="page-1">
    <div class="section-bar">
      <div>
        <h2>01 — Rincian Pengeluaran PDB &amp; Pos Penyeimbang BPS</h2>
        <p>Rekonsiliasi 5 komponen utama pengeluaran BPS termasuk pengurang impor (−M), serta peran pos inventori dan selisih statistik (korelasi −0,98) yang meredam gejolak PDB ke kisaran 5%.</p>
      </div>
      <div class="control-cluster">
        <button class="btn active" id="p1-btn-2022" onclick="p1SetYearRange(2022, 2026, 'p1-btn-2022')">2022–2026</button>
        <button class="btn" id="p1-btn-2017" onclick="p1SetYearRange(2017, 2026, 'p1-btn-2017')">2017–2026</button>
        <button class="btn" id="p1-btn-2011" onclick="p1SetYearRange(2011, 2026, 'p1-btn-2011')">Semua (2011–2026)</button>
        <select class="clean-select mono" id="p1-start-yr" aria-label="Tahun awal" onchange="p1CustomYearChange()"></select>
        <span>–</span>
        <select class="clean-select mono" id="p1-end-yr" aria-label="Tahun akhir" onchange="p1CustomYearChange()"></select>
      </div>
    </div>

    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">PDB Resmi BPS</div>
        <div class="kpi-val" id="p1-kpi-cur">-</div>
        <div class="kpi-sub" id="p1-kpi-cur-q">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">5 Komponen Utama</div>
        <div class="kpi-val" id="p1-kpi-5comp">-</div>
        <div class="kpi-sub" id="p1-kpi-disc">-</div>
      </div>
      <div class="kpi-card highlight-card">
        <div class="kpi-label">Hasil Simulasi</div>
        <div class="kpi-val" id="p1-kpi-sim">-</div>
        <div class="kpi-sub" id="p1-kpi-diff">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Peredam Gejolak BPS</div>
        <div class="kpi-val sm" id="p1-kpi-smooth">-</div>
        <div class="kpi-sub" id="p1-kpi-smooth-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Inflasi &amp; Suku Bunga</div>
        <div class="kpi-val sm" id="p1-kpi-macro">-</div>
        <div class="kpi-sub" id="p1-kpi-macro-sub">-</div>
      </div>
    </div>

    <div class="workspace-grid">
      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">PDB Resmi BPS vs Jumlah 5 Komponen Utama (% YoY)</div>
            <div class="panel-subtitle">Jarak garis hitam dan merah putus-putus menunjukkan besaran pos inventori dan selisih statistik</div>
          </div>
          <div class="control-cluster">
            <button class="btn active" id="p1-zoom-norm" onclick="p1ToggleZoom(true)">Skala Normal</button>
            <button class="btn" id="p1-zoom-full" onclick="p1ToggleZoom(false)">Skala Penuh</button>
          </div>
        </div>
        <div class="var-toggles" id="p1-var-toggles"></div>
        <div class="chart-frame" id="p1-line-box">
          <svg id="p1-line-svg" width="100%" height="100%"></svg>
          <div class="tooltip" id="p1-tooltip"></div>
        </div>

        <div style="margin-top:16px;">
          <div class="panel-head" style="margin-bottom:8px;padding-bottom:8px;">
            <div class="panel-title">Sumbangan per Komponen (<span id="p1-bar-q" class="mono">-</span>): Resmi vs Simulasi</div>
            <div class="control-cluster">
              <button class="btn active" id="p1-bm-contrib" onclick="p1SetBarMode('contrib')">Sumbangan (poin)</button>
              <button class="btn" id="p1-bm-rate" onclick="p1SetBarMode('rate')">Laju (% YoY)</button>
            </div>
          </div>
          <div id="p1-comp-table-wrap"></div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Simulasi Komponen PDB</div>
            <div class="panel-subtitle">Geser nilai tiap komponen untuk melihat dampaknya terhadap angka PDB total</div>
          </div>
          <div class="control-cluster">
            <button class="btn" onclick="p1ResetOfficial()">Reset</button>
            <button class="btn" onclick="switchPage(2)">Ke Perbandingan Data &#8594;</button>
          </div>
        </div>

        <div class="sim-context-box">
          <div id="p1-status-badge" style="font-weight:600;">-</div>
          <select class="clean-select mono" id="p1-sel-q" aria-label="Kuartal simulasi" onchange="selectSharedQuarter(this.value)"></select>
        </div>

        <div class="decomp-strip">
          <div class="decomp-row">
            <span style="color:var(--d-muted);">Rumus: <span class="mono">s_C·C + s_I·I + s_G·G + s_X·X − s_M·M + η</span></span>
            <span class="mono" id="p1-decomp-formula" style="font-weight:600;">-</span>
          </div>
        </div>

        <div class="slider-list" id="p1-sliders"></div>

        <div class="context-note">
          <div style="font-size:11px;font-weight:600;color:var(--d-muted);margin-bottom:4px;">Catatan Kuartal (BPS &amp; Bank Indonesia)</div>
          <div id="p1-quarter-note">-</div>
        </div>
      </div>
    </div>

    <div class="panel subtle-top">
      <div class="panel-head">
        <div class="panel-title">Data Kuartalan Komponen PDB &amp; Pos Penyeimbang (<span id="p1-table-range" class="mono">-</span>)</div>
        <div class="control-cluster">
          <input type="text" class="search-input" id="p1-search" placeholder="Cari kuartal" oninput="p1RenderTable()">
          <button class="btn" onclick="exportTableCSV(1)">Unduh CSV</button>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th onclick="sortTable(1,'q')">Kuartal <span id="s1-q"></span></th>
              <th onclick="sortTable(1,'pdb')">PDB BPS <span id="s1-pdb"></span></th>
              <th onclick="sortTable(1,'pdb_5comp_bps')">5 Komponen <span id="s1-pdb_5comp_bps"></span></th>
              <th onclick="sortTable(1,'disc_wedge_bps')">Penyeimbang <span id="s1-disc_wedge_bps"></span></th>
              <th onclick="sortTable(1,'pkrt')">Konsumsi RT <span id="s1-pkrt"></span></th>
              <th onclick="sortTable(1,'pmtb')">Investasi <span id="s1-pmtb"></span></th>
              <th onclick="sortTable(1,'pmtb_bangunan')">Bangunan <span id="s1-pmtb_bangunan"></span></th>
              <th onclick="sortTable(1,'pmtb_nonbangunan')">Mesin <span id="s1-pmtb_nonbangunan"></span></th>
              <th onclick="sortTable(1,'pkp')">Belanja Pem. <span id="s1-pkp"></span></th>
              <th onclick="sortTable(1,'ekspor')">Ekspor <span id="s1-ekspor"></span></th>
              <th onclick="sortTable(1,'impor')">Impor (−M) <span id="s1-impor"></span></th>
            </tr>
          </thead>
          <tbody id="p1-tbody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- HALAMAN 2: UJI DATA BPS & PERKIRAAN SEBELUM RILIS                     -->
  <!-- ===================================================================== -->
  <section class="page-view" id="page-2">
    <div class="section-bar">
      <div>
        <h2>02 — Membandingkan Angka BPS dengan Data Lapangan</h2>
        <p>Estimasi berbasis data tanpa asumsi awal buatan (regresi Ridge &amp; faktor dinamis), memisahkan investasi bangunan vs mesin/impor modal, dengan batas kewajaran statistik.</p>
      </div>
      <div class="control-cluster">
        <button class="btn btn-mode active" id="p2-mode-audit" onclick="p2SetEvalMode('audit')">Bandingkan Data Penuh</button>
        <button class="btn btn-mode" id="p2-mode-nowcast" onclick="p2SetEvalMode('nowcast')">Perkiraan Sebelum Rilis</button>
      </div>
    </div>

    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">Kecocokan Masa Normal</div>
        <div class="kpi-val sm" id="p2-kpi-fit">-</div>
        <div class="kpi-sub" id="p2-kpi-fit-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">BPS vs Perkiraan Model</div>
        <div class="kpi-val sm" id="p2-kpi-vs">-</div>
        <div class="kpi-sub" id="p2-kpi-vs-sub">-</div>
      </div>
      <div class="kpi-card highlight-card" id="p2-verdict-card">
        <div class="kpi-label">Selisih &amp; Status</div>
        <div class="kpi-val sm" id="p2-kpi-dev">-</div>
        <div class="kpi-sub" id="p2-kpi-dev-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Investasi: Bangunan vs Mesin</div>
        <div class="kpi-val sm" id="p2-kpi-comp">-</div>
        <div class="kpi-sub" id="p2-kpi-comp-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Kesepakatan 4 Model</div>
        <div class="kpi-val sm" id="p2-kpi-counts">-</div>
        <div class="kpi-sub" id="p2-kpi-counts-sub">-</div>
      </div>
    </div>

    <div class="workspace-grid">
      <!-- KIRI: GRAFIK UTAMA + TABEL PERBANDINGAN KOMPONEN -->
      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title" id="p2-chart-title">Lintasan PDB Resmi BPS vs Estimasi Data Lapangan</div>
            <div class="panel-subtitle">Kotak merah menandai kuartal saat angka BPS melampaui batas atas rentang wajar data lapangan</div>
          </div>
          <div class="control-cluster">
            <button class="btn active" id="p2-zoom-norm" onclick="p2SetFilter('POST2022','p2-zoom-norm')">2022–2026</button>
            <button class="btn" id="p2-f-2017" onclick="p2SetFilter('POST2017','p2-f-2017')">2017–2026</button>
            <button class="btn" id="p2-f-excov" onclick="p2SetFilter('EXCOVID_ALL','p2-f-excov')">2011–2026 (Ex-Pandemi)</button>
            <button class="btn" id="p2-f-all" onclick="p2SetFilter('ALL','p2-f-all')">Semua 2011–2026</button>
            <button class="btn" id="p2-f-dev" onclick="p2SetFilter('FLAGGED','p2-f-dev')">Selisih Lebar</button>
            <select class="clean-select" aria-label="Tampilan grafik" onchange="p2SetChartMode(this.value)">
              <option value="traj">Kurva &amp; Rentang Wajar</option>
              <option value="res">Selisih (BPS − Model)</option>
            </select>
            <select class="clean-select mono" id="p2-band-sel" aria-label="Batas rentang wajar" onchange="p2SetBandMode(this.value)">
              <option value="pi95" selected>Rentang Statistik 95%</option>
              <option value="0.50">Batas Wajar (±0,50%)</option>
              <option value="0.35">Batas Ketat (±0,35%)</option>
            </select>
          </div>
        </div>

        <div class="var-toggles" id="p2-var-toggles"></div>
        <div class="chart-frame" id="p2-line-box">
          <svg id="p2-line-svg" width="100%" height="100%"></svg>
          <div class="tooltip" id="p2-tooltip"></div>
        </div>
        <div class="chart-legend-strip" id="p2-legend-strip"></div>

        <div style="margin-top:18px;">
          <div class="panel-head" style="margin-bottom:8px;padding-bottom:8px;">
            <div>
              <div class="panel-title">Perbandingan per Komponen (<span id="p2-bar-q" class="mono">-</span>): BPS vs Data Lapangan</div>
              <div class="panel-subtitle">Batang merah ke kanan berarti angka BPS lebih tinggi dari indikator lapangan; hijau/biru berarti selaras atau lebih rendah</div>
            </div>
          </div>
          <div id="p2-comp-matrix"></div>
        </div>
      </div>

      <!-- KANAN: SIMULATOR INDIKATOR LAPANGAN -->
      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Simulasi Indikator Lapangan (Rata-rata 3 Bulan)</div>
            <div class="panel-subtitle">Geser indikator untuk melihat pengaruhnya terhadap perkiraan kuartal ini</div>
          </div>
          <div class="control-cluster">
            <button class="btn" onclick="p2ResetQuarterIndicators()">Reset</button>
            <button class="btn" onclick="switchPage(3)">Ke Kelas Menengah &#8594;</button>
          </div>
        </div>

        <div class="sim-context-box">
          <div>
            <div style="font-size:11px;color:var(--d-muted);font-weight:500;">Status Kuartal Aktif</div>
            <div id="p2-status-badge" style="font-size:12.5px;margin-top:2px;">-</div>
          </div>
          <select class="clean-select mono" id="p2-sel-q" aria-label="Pilih kuartal" onchange="selectSharedQuarter(this.value)"></select>
        </div>

        <div class="decomp-strip" id="p2-forensic-breakdown"></div>

        <div class="sub-divider">
          <span>A. Konsumsi Rumah Tangga (R² = <span id="p2-r2-c" class="mono">-</span>)</span>
          <span class="mono" id="p2-sub-pkrt" style="font-size:11px;color:var(--d-muted);">-</span>
        </div>
        <div class="slider-grid-2" id="p2-pkrt-sliders"></div>

        <div class="sub-divider">
          <span>B. Konstruksi (73,5%) &amp; Mesin/Modal (26,5%)</span>
          <span class="mono" id="p2-sub-pmtb" style="font-size:11px;color:var(--d-muted);">-</span>
        </div>
        <div class="slider-grid-2" id="p2-pmtb-sliders"></div>

        <div class="context-note" id="p2-note-box">
          <div style="font-size:11px;font-weight:600;margin-bottom:4px;" id="p2-note-head">Ringkasan Pemeriksaan</div>
          <div id="p2-quarter-note">-</div>
        </div>
      </div>
    </div>

    <!-- PARAMETER EKONOMETRIKA -->
    <div class="panel subtle-top">
      <div class="panel-head">
        <div>
          <div class="panel-title">Bobot Indikator &amp; Jeda Waktu Pengaruh (Masa Normal)</div>
          <div class="panel-subtitle">Komponen dihitung pada masa normal (N=18 ex-pandemi); mode Pra-Rilis menggunakan N=47 (2011 Q2–2024 Q4 ex-pandemi, 0% imputasi), 4 faktor ringkas (α = 1,13), dan kontribusi fiskal eksplisit 0,28·s_G·ΔBelanja APBN</div>
        </div>
      </div>
      <div class="table-wrap" style="max-height:296px;">
        <table>
          <thead>
            <tr>
              <th style="cursor:default;">Indikator Lapangan</th>
              <th style="text-align:left;cursor:default;">Komponen</th>
              <th style="text-align:center;cursor:default;">Jeda</th>
              <th style="cursor:default;">Bobot (β̂)</th>
              <th style="cursor:default;">Galat Baku</th>
              <th style="cursor:default;">r(t)</th>
              <th style="cursor:default;">r(t−1)</th>
              <th style="cursor:default;">r(t−2)</th>
              <th style="cursor:default;">r(t−3)</th>
              <th style="text-align:left;cursor:default;">Hubungan Ekonomi</th>
            </tr>
          </thead>
          <tbody id="p2-lag-tbody"></tbody>
        </table>
      </div>
    </div>

    <!-- DAFTAR LENGKAP PERBANDINGAN 4 MODEL -->
    <div class="panel subtle-top">
      <div class="panel-head">
        <div>
          <div class="panel-title">Daftar Lengkap Perbandingan 4 Model (<span id="p2-table-range" class="mono">2011 Q2 – 2026 Q4*</span>)</div>
          <div class="panel-subtitle">Klik baris kuartal untuk langsung membuka rinciannya di panel kanan</div>
        </div>
        <div class="control-cluster">
          <input type="text" class="search-input" id="p2-search" placeholder="Cari kuartal atau status" oninput="p2RenderTable()">
          <button class="btn" onclick="exportTableCSV(2)">Unduh CSV</button>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th onclick="sortTable(2,'q')">Kuartal <span id="s2-q"></span></th>
              <th onclick="sortTable(2,'plaus_dyn')">Status <span id="s2-plaus_dyn"></span></th>
              <th onclick="sortTable(2,'pdb')">PDB BPS <span id="s2-pdb"></span></th>
              <th onclick="sortTable(2,'pdb_forensic_audit')">Data Penuh <span id="s2-pdb_forensic_audit"></span></th>
              <th onclick="sortTable(2,'pdb_prerelease_nowcast')">Pra-Rilis <span id="s2-pdb_prerelease_nowcast"></span></th>
              <th onclick="sortTable(2,'pdb_oos_exp_a')">Perkiraan OOS <span id="s2-pdb_oos_exp_a"></span></th>
              <th onclick="sortTable(2,'dev_active')">Selisih <span id="s2-dev_active"></span></th>
              <th onclick="sortTable(2,'disc_wedge_bps')">Penyeimb. <span id="s2-disc_wedge_bps"></span></th>
              <th onclick="sortTable(2,'pkrt')">Konsumsi (BPS&#8594;Mod) <span id="s2-pkrt"></span></th>
              <th onclick="sortTable(2,'pmtb_bangunan')">Bgn (BPS&#8594;Mod) <span id="s2-pmtb_bangunan"></span></th>
              <th onclick="sortTable(2,'pmtb_nonbangunan')">Mesin (BPS&#8594;Mod) <span id="s2-pmtb_nonbangunan"></span></th>
              <th onclick="sortTable(2,'semen_yoy')">Semen <span id="s2-semen_yoy"></span></th>
              <th onclick="sortTable(2,'impor_modal_yoy')">Imp.Modal <span id="s2-impor_modal_yoy"></span></th>
            </tr>
          </thead>
          <tbody id="p2-tbody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- HALAMAN 3: DAYA BELI KELAS MENENGAH & PERTUMBUHAN WARGA               -->
  <!-- ===================================================================== -->
  <section class="page-view" id="page-3">
    <div class="section-bar">
      <div>
        <h2>03 — Daya Beli Kelas Menengah &amp; Pertumbuhan yang Dirasakan Warga</h2>
        <p>Mengukur seberapa besar susutnya kelas menengah (Susenas), efisiensi investasi (ICOR), dan pekerja informal (Sakernas) menahan potensi tumbuh sejak 2019 (5,30%), lalu membandingkan PDB berbobot rupiah dengan rata-rata pertumbuhan warga.</p>
      </div>
      <div class="control-cluster">
        <button class="btn active" id="p3-pre-ACTUAL" onclick="p3ApplyScenario('ACTUAL')">Kondisi Aktual</button>
        <button class="btn" id="p3-pre-MC_DROP" onclick="p3ApplyScenario('MC_DROP')">Tekanan 2025 Q2</button>
        <button class="btn" id="p3-pre-MC_RESTORE" onclick="p3ApplyScenario('MC_RESTORE')">Kelas Menengah 2019</button>
        <button class="btn" id="p3-pre-ICOR_REFORM" onclick="p3ApplyScenario('ICOR_REFORM')">ICOR Membaik ke 4,5</button>
        <button class="btn" id="p3-pre-NO_FISCAL" onclick="p3ApplyScenario('NO_FISCAL')">Tanpa Lonjakan APBN</button>
      </div>
    </div>

    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">Potensi Tumbuh Saat Ini</div>
        <div class="kpi-val" id="p3-kpi-pot">-</div>
        <div class="kpi-sub" id="p3-kpi-pot-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Porsi Kelas Menengah</div>
        <div class="kpi-val sm" id="p3-kpi-mc">-</div>
        <div class="kpi-sub" id="p3-kpi-mc-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Faktor Penahan Ekonomi</div>
        <div class="kpi-val sm" id="p3-kpi-drag">-</div>
        <div class="kpi-sub" id="p3-kpi-drag-sub">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Ekonomi Swasta (Non-APBN)</div>
        <div class="kpi-val sm" id="p3-kpi-org">-</div>
        <div class="kpi-sub" id="p3-kpi-org-sub">-</div>
      </div>
      <div class="kpi-card highlight-card">
        <div class="kpi-label">Pertumbuhan Rata-rata Warga</div>
        <div class="kpi-val" id="p3-kpi-dem">-</div>
        <div class="kpi-sub" id="p3-kpi-dem-sub">-</div>
      </div>
    </div>

    <div class="workspace-grid">
      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Penurunan Potensi Ekonomi (5,30% &#8594; Saat Ini) &amp; Perbandingan Daya Beli</div>
            <div class="panel-subtitle">Sisi kiri: faktor penahan potensi tumbuh sejak 2019; sisi kanan: perbandingan ekonomi swasta, rata-rata warga, dan angka BPS</div>
          </div>
        </div>
        <div class="chart-frame" id="p3-water-box" style="height:276px;">
          <svg id="p3-water-svg" width="100%" height="100%"></svg>
        </div>

        <div style="margin-top:18px;">
          <div class="panel-head" style="margin-bottom:8px;padding-bottom:8px;">
            <div>
              <div class="panel-title">Porsi Penduduk vs Porsi Belanja Nasional — 4 Kelompok Susenas (<span id="p3-chart-q" class="mono">-</span>)</div>
              <div class="panel-subtitle" id="p3-prov-subtitle">Sumber data kuartal aktif</div>
            </div>
          </div>
          <div class="chart-frame" id="p3-class-box" style="height:248px;">
            <svg id="p3-class-svg" width="100%" height="100%"></svg>
          </div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Simulasi Perubahan Kelas Menengah &amp; Efisiensi</div>
            <div class="panel-subtitle">Ubah porsi kelas pengeluaran, rasio ICOR, dan pekerja informal</div>
          </div>
          <button class="btn" onclick="p3LoadQuarterActual()">Reset</button>
        </div>

        <div class="sim-context-box">
          <div>
            <div style="font-size:11px;color:var(--d-muted);font-weight:500;">Skenario Aktif</div>
            <div id="p3-scenario-lbl" style="font-weight:600;">-</div>
          </div>
          <select class="clean-select mono" id="p3-sel-q" aria-label="Pilih kuartal" onchange="selectSharedQuarter(this.value)"></select>
        </div>

        <div class="decomp-strip" id="p3-pop-summary"></div>

        <div class="sub-divider">
          <span>A. Susunan Kelas Pengeluaran Susenas</span>
          <span class="mono" style="font-size:11px;color:var(--d-muted);">Total = 100%</span>
        </div>
        <div class="slider-list" id="p3-class-sliders"></div>

        <div class="sub-divider">
          <span>B. Efisiensi Investasi (ICOR), Sakernas &amp; APBN</span>
          <span class="mono" style="font-size:11px;color:var(--d-muted);">Tahunan</span>
        </div>
        <div class="slider-list" id="p3-struct-sliders"></div>
      </div>
    </div>

    <div class="panel subtle-top">
      <div class="panel-head">
        <div>
          <div class="panel-title">Sumber Data &amp; Dasar Penghitungan</div>
          <div class="panel-subtitle">Memisahkan perhitungan kapasitas ekonomi dari ukuran pertumbuhan yang dirasakan rata-rata penduduk</div>
        </div>
      </div>
      <div class="cards-grid">
        <div class="info-card">
          <div class="info-head">
            <span class="info-title"><span class="swatch" style="background:var(--d-red)"></span> 1. Pergeseran Kelas Susenas</span>
            <span class="pill-badge">Susenas BPS · Bank Dunia</span>
          </div>
          <p style="font-size:12px;color:var(--d-muted);">
            Perubahan kemampuan belanja per kapita antar kelas pengeluaran dibagi rentang tahun sejak 2019 dan dikalikan bobot konsumsi (53,2%). Hasilnya menunjukkan besarnya tarikan tahunan (poin persen per tahun) terhadap potensi tumbuh 2019 (5,30%).
          </p>
          <div class="info-foot">Rilis asli Susenas: Q1 (Maret); Q2–Q4 diinterpolasi</div>
        </div>

        <div class="info-card">
          <div class="info-head">
            <span class="info-title"><span class="swatch" style="background:var(--d-amber)"></span> 2. Efisiensi Modal (ICOR) &amp; Sakernas</span>
            <span class="pill-badge">Tabel I-O · Sakernas Feb/Agu</span>
          </div>
          <p style="font-size:12px;color:var(--d-muted);">
            Pengaruh kenaikan ICOR dihitung hanya pada bagian nilai tambah dalam negeri (58% menurut Tabel I-O BPS). Beban sektor informal dihitung dari selisih produktivitas upah pekerja informal dibanding formal (0,54×) berdasarkan Sakernas Februari dan Agustus.
          </p>
          <div class="info-foot">Rujukan: Tabel I-O BPS, Sakernas BPS, Bappenas</div>
        </div>

        <div class="info-card">
          <div class="info-head">
            <span class="info-title"><span class="swatch" style="background:var(--d-teal)"></span> 3. Bobot Rupiah vs Bobot Penduduk</span>
            <span class="pill-badge">Piketty-Saez-Zucman</span>
          </div>
          <p style="font-size:12px;color:var(--d-muted);">
            PDB resmi menimbang rumah tangga berdasarkan besar belanja rupiah (sehingga lebih mencerminkan kelompok atas dan sektor padat modal). Ukuran berbobot penduduk menimbang setiap warga setara, menjelaskan mengapa angka 5% sering terasa lambat di bawah.
          </p>
          <div class="info-foot">Menjelaskan beda angka makro dengan kondisi harian</div>
        </div>
      </div>
    </div>
  </section>

  <footer class="spec-footer">
    <div><strong>iiijul.id</strong> · Substansi ekonomi bersama <a class="credit-link" href="https://www.linkedin.com/in/muhamad-ameer-noor/" target="_blank" rel="noopener noreferrer">Muhamad Ameer Noor</a> · Data: BPS, BI, Kemenkeu, ASI, Gaikindo, S&amp;P Global (s.d. Des 2026)</div>
    <div>Pintasan: <kbd>&#8592;</kbd> <kbd>&#8594;</kbd> kuartal · <kbd>0</kbd>–<kbd>3</kbd> halaman · <kbd>T</kbd> tema (<span id="footer-theme-label" class="mono">Terang</span>)</div>
  </footer>

</div>
</div>

<script>
const BUNDLE = __BUNDLE_JSON__;
const DATA = BUNDLE.records;
const METRICS = BUNDLE.metrics;
const NAW = BUNDLE.national_accounts_weights;
const LAGS = BUNDLE.lags;
const EQ = BUNDLE.equations;
const SPARAMS = BUNDLE.structural_params;

const C = {
  INK: 'var(--p-ink)', INK2: 'var(--p-ink-sec)', CANVAS: 'var(--p-canvas)', CARD: 'var(--d-card)',
  SUBTLE: 'var(--d-subtle)', BORDER: 'var(--d-border)', MUTED: 'var(--d-muted)',
  RED: 'var(--d-red)', TEAL: 'var(--d-teal)', AMBER: 'var(--d-amber)', INDIGO: 'var(--d-indigo)'
};

const P1_VARS = [
  { key: 'pdb', name: 'PDB Resmi BPS', short: 'PDB Resmi BPS', color: C.INK, isTarget: true },
  { key: 'pdb_5comp_bps', name: '5 Komponen Utama (C+I+G+X−M)', short: '5 Komponen Utama', color: C.RED, isTarget: true, dashed: true },
  { key: 'pkrt', name: 'Konsumsi Rumah Tangga', short: 'Konsumsi RT', color: C.TEAL, min: -10, max: 12, step: 0.05 },
  { key: 'pmtb', name: 'Investasi Total (PMTB)', short: 'Investasi', color: C.AMBER, min: -12, max: 14, step: 0.05 },
  { key: 'pkp', name: 'Belanja Pemerintah', short: 'Belanja Pem.', color: C.INDIGO, min: -10, max: 25, step: 0.1 },
  { key: 'ekspor', name: 'Ekspor Barang & Jasa', short: 'Ekspor', color: C.MUTED, min: -15, max: 35, step: 0.1 },
  { key: 'impor', name: 'Impor Barang & Jasa (−M)', short: 'Impor (−M)', color: C.INK2, min: -25, max: 35, step: 0.1 }
];

const P2_PKRT_SLIDERS = [
  { key: 'ipr_clean', label: 'IPR Penjualan Riil BI', lag: EQ.pkrt.lags.ipr_clean, min: -20, max: 20, step: 0.1, unit: '%' },
  { key: 'ikk_idx', label: 'Keyakinan Konsumen IKK', lag: EQ.pkrt.lags.ikk_norm, min: 80, max: 132, step: 0.5, unit: '' },
  { key: 'mobil_w', label: 'Mobil Gaikindo (Wholesales)', lag: EQ.pkrt.lags.mobil_clean, min: -25, max: 25, step: 0.5, unit: '%' },
  { key: 'kredit_kons_lag', label: 'Kredit Konsumsi Bank', lag: EQ.pkrt.lags.kredit_kons_yoy, min: -3, max: 26, step: 0.1, unit: '%' },
  { key: 'pajak_w', label: 'PPN Transaksi Riil', lag: EQ.pkrt.lags.ppn_clean, min: -22, max: 26, step: 0.2, unit: '%' },
  { key: 'inf_gap_lag', label: 'Gap Inflasi (IHK − 3%)', lag: EQ.pkrt.lags.inf_gap, min: -2.5, max: 4.5, step: 0.1, unit: '%' }
];

const P2_PMTB_SLIDERS = [
  { key: 'semen_yoy', label: 'Semen Domestik ASI', lag: EQ.pmtb_bangunan.lags.semen_yoy, min: -18, max: 22, step: 0.2, unit: '%' },
  { key: 'properti_yoy', label: 'Properti SHPR BI', lag: EQ.pmtb_bangunan.lags.properti_yoy, min: -28, max: 32, step: 0.2, unit: '%' },
  { key: 'impor_modal_w', label: 'Impor Barang Modal BPS', lag: EQ.pmtb_nonbangunan.lags.impor_modal_w, min: -25, max: 32, step: 0.5, unit: '%' },
  { key: 'pmi', label: 'PMI Manufaktur (3M)', lag: EQ.pmtb_nonbangunan.lags.pmi_norm, min: 30, max: 58, step: 0.1, unit: '' },
  { key: 'kredit_inv_lag', label: 'Kredit Investasi & MK', lag: EQ.pmtb_bangunan.lags.kredit_inv_yoy, min: -5, max: 30, step: 0.1, unit: '%' },
  { key: 'bi_rate_lag', label: 'BI-Rate Transmisi', lag: EQ.pmtb_bangunan.lags.bi_tight, min: 3.25, max: 8.25, step: 0.25, unit: '%' }
];

const P2_SERIES = [
  { key: 'bps', label: 'PDB Resmi BPS', color: C.INK },
  { key: 'active_model', label: 'Model Aktif (Data Lapangan)', color: C.TEAL },
  { key: 'band', label: 'Rentang Wajar', color: C.TEAL },
  { key: 'alt_model', label: 'Pembanding Pra-Rilis / Data Penuh', color: C.INDIGO },
  { key: 'pca_model', label: 'Model Faktor Dinamis (PCA)', color: C.AMBER },
  { key: 'core5', label: '5 Komponen Utama BPS', color: C.RED }
];

let appState = {
  theme: 'light',
  activePage: 0,
  selectedQ: '2025 Q2',
  // Page 1
  p1StartYear: 2022,
  p1EndYear: 2026,
  p1ZoomNormal: true,
  p1BarMode: 'contrib',
  p1ActiveVars: { pdb: true, pdb_5comp_bps: true, pkrt: true, pmtb: false, pkp: false, ekspor: false, impor: false },
  p1SimValues: {},
  p1Sort: { col: 'q', asc: false },
  // Page 2
  p2EvalMode: 'audit',
  p2Filter: 'POST2022',
  p2BandMode: 'pi95',
  p2ChartMode: 'traj',
  p2ActiveSeries: { bps: true, active_model: true, band: true, alt_model: true, pca_model: false, core5: false },
  p2CustomQ: null,
  p2Sort: { col: 'q', asc: false },
  // Page 3
  p3Scenario: 'ACTUAL',
  p3Params: {
    w_mc: 16.55,
    w_up: 1.10,
    g_mc_amc: 4.50,
    icor: 6.50,
    informal_pct: 58.60,
    fiscal_mult: 0.70,
    include_fiscal_norm: true
  }
};

// ============================================================================
// IFRAME EMBED DETECTION & AUTO-HEIGHT HANDSHAKE FOR IIIJUL.ID (WORDPRESS)
// ============================================================================
function detectEmbedMode() {
  const root = document.getElementById('id-macro-root');
  try {
    if (window.self !== window.top) {
      root.setAttribute('data-embed', 'iframe');
    }
  } catch (e) {
    root.setAttribute('data-embed', 'iframe');
  }
}

let lastPostedHeight = 0;
function broadcastIframeHeight() {
  if (window.self === window.top) return;
  const root = document.getElementById('id-macro-root');
  if (!root) return;
  const h = Math.ceil(root.getBoundingClientRect().height);
  if (h > 300 && Math.abs(h - lastPostedHeight) > 3) {
    lastPostedHeight = h;
    try {
      window.parent.postMessage({ type: 'ekonomibeda-audit-height', height: h }, '*');
      window.parent.postMessage({ type: 'iiijul-iframe-height', height: h }, '*');
    } catch (e) {}
  }
}

// ============================================================================
// HUMAN-FRIENDLY Y-AXIS TICKS & MONOTONE CUBIC SMOOTHLINE HELPERS
// ============================================================================
function makeCleanTicks(rawMin, rawMax, targetCount = 6) {
  const span = Math.max(0.5, rawMax - rawMin);
  const roughStep = span / targetCount;
  const niceSteps = [0.25, 0.5, 1.0, 2.0, 2.5, 5.0, 10.0];
  let step = niceSteps[niceSteps.length - 1];
  for (const ns of niceSteps) {
    if (ns >= roughStep * 0.85) { step = ns; break; }
  }
  const minT = Math.floor(rawMin / step) * step;
  const maxT = Math.ceil(rawMax / step) * step;
  const ticks = [];
  for (let v = minT; v <= maxT + step * 0.01; v += step) {
    ticks.push(Number(v.toFixed(2)));
  }
  return { minY: ticks[0], maxY: ticks[ticks.length - 1], ticks, step };
}

// Fritsch-Carlson monotone cubic interpolation -> SVG cubic Bezier path
// Menghasilkan kurva halus tanpa overshoot di puncak/lembah data ekonomi
function computeMonotoneSegments(pts) {
  const n = pts.length;
  if (n < 2) return [];
  if (n === 2) {
    const [p0, p1] = pts;
    const dx = (p1[0] - p0[0]) / 3;
    return [{ cp1: [p0[0] + dx, p0[1]], cp2: [p1[0] - dx, p1[1]], p1 }];
  }
  const dx = new Array(n - 1);
  const dy = new Array(n - 1);
  const m = new Array(n - 1);
  for (let i = 0; i < n - 1; i++) {
    dx[i] = pts[i + 1][0] - pts[i][0];
    dy[i] = pts[i + 1][1] - pts[i][1];
    m[i] = dx[i] !== 0 ? dy[i] / dx[i] : 0;
  }
  const t = new Array(n).fill(0);
  t[0] = m[0];
  t[n - 1] = m[n - 2];
  for (let i = 1; i < n - 1; i++) {
    if (m[i - 1] * m[i] <= 0) t[i] = 0;
    else t[i] = (m[i - 1] + m[i]) / 2;
  }
  for (let i = 0; i < n - 1; i++) {
    if (m[i] === 0) {
      t[i] = 0;
      t[i + 1] = 0;
    } else {
      const a = t[i] / m[i];
      const b = t[i + 1] / m[i];
      const s = a * a + b * b;
      if (s > 9) {
        const k = 3 / Math.sqrt(s);
        t[i] = k * a * m[i];
        t[i + 1] = k * b * m[i];
      }
    }
  }
  const segs = [];
  for (let i = 0; i < n - 1; i++) {
    const h = dx[i] / 3;
    segs.push({
      cp1: [pts[i][0] + h, pts[i][1] + t[i] * h],
      cp2: [pts[i + 1][0] - h, pts[i + 1][1] - t[i + 1] * h],
      p1: pts[i + 1]
    });
  }
  return segs;
}

function toSmoothPath(pts) {
  if (!pts || pts.length === 0) return '';
  if (pts.length === 1) return `M${pts[0][0].toFixed(2)},${pts[0][1].toFixed(2)}`;
  const segs = computeMonotoneSegments(pts);
  let d = `M${pts[0][0].toFixed(2)},${pts[0][1].toFixed(2)}`;
  for (const s of segs) {
    d += ` C${s.cp1[0].toFixed(2)},${s.cp1[1].toFixed(2)} ${s.cp2[0].toFixed(2)},${s.cp2[1].toFixed(2)} ${s.p1[0].toFixed(2)},${s.p1[1].toFixed(2)}`;
  }
  return d;
}

function toSmoothBandPath(upperPts, lowerPts) {
  if (!upperPts || upperPts.length < 2) return '';
  const upSegs = computeMonotoneSegments(upperPts);
  const loSegs = computeMonotoneSegments(lowerPts);
  let d = `M${upperPts[0][0].toFixed(2)},${upperPts[0][1].toFixed(2)}`;
  for (const s of upSegs) {
    d += ` C${s.cp1[0].toFixed(2)},${s.cp1[1].toFixed(2)} ${s.cp2[0].toFixed(2)},${s.cp2[1].toFixed(2)} ${s.p1[0].toFixed(2)},${s.p1[1].toFixed(2)}`;
  }
  const lastLo = lowerPts[lowerPts.length - 1];
  d += ` L${lastLo[0].toFixed(2)},${lastLo[1].toFixed(2)}`;
  for (let i = loSegs.length - 1; i >= 0; i--) {
    const s = loSegs[i];
    const target = lowerPts[i];
    d += ` C${s.cp2[0].toFixed(2)},${s.cp2[1].toFixed(2)} ${s.cp1[0].toFixed(2)},${s.cp1[1].toFixed(2)} ${target[0].toFixed(2)},${target[1].toFixed(2)}`;
  }
  return d + ' Z';
}

// ============================================================================
// NAVIGATION & THEME
// ============================================================================
function setTheme(mode) {
  appState.theme = mode === 'dark' ? 'dark' : 'light';
  const root = document.getElementById('id-macro-root');
  if (root) root.setAttribute('data-theme', appState.theme);
  document.body.style.background = appState.theme === 'dark' ? '#121211' : '#F7F7F5';
  document.getElementById('theme-btn-light').classList.toggle('active', appState.theme === 'light');
  document.getElementById('theme-btn-dark').classList.toggle('active', appState.theme === 'dark');
  document.getElementById('footer-theme-label').textContent = appState.theme === 'dark' ? 'Gelap' : 'Terang';
  try { localStorage.setItem('id_macro_v6_swiss_theme', appState.theme); } catch (e) {}
}

function switchPage(pageNum, pushHash = true) {
  appState.activePage = pageNum;
  [0, 1, 2, 3].forEach(n => {
    document.getElementById('page-' + n).classList.toggle('active', n === pageNum);
    document.getElementById('tab-btn-' + n).classList.toggle('active', n === pageNum);
  });
  if (pushHash) {
    try {
      const targetHash = '#0' + pageNum;
      if (window.location.hash !== targetHash) {
        history.replaceState(null, '', targetHash);
      }
    } catch (e) {}
  }
  requestAnimationFrame(() => {
    renderActivePage();
    broadcastIframeHeight();
  });
}

function openCase(pageNum, q) {
  selectSharedQuarter(q);
  switchPage(pageNum);
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function renderPage0() {
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const sim = p2ComputeBridgeRow(row);
  document.getElementById('p0-snap-q').textContent = row.q;
  const stEl = document.getElementById('p0-snap-status');
  stEl.textContent = `${sim.plaus_short} (±${sim.band_q.toFixed(2)}%)`;
  stEl.style.color = sim.plaus_col;
  document.getElementById('p0-snap-bps').textContent = row.pdb.toFixed(2) + '%';
  document.getElementById('p0-snap-mod').textContent = sim.active_val.toFixed(2) + '%';
  const gapEl = document.getElementById('p0-snap-gap');
  const dev = sim.dev_active;
  gapEl.textContent = `${dev >= 0 ? '+' : ''}${dev.toFixed(2)} poin`;
  gapEl.style.color = sim.plaus_col;

  const items = [
    { name: 'Konsumsi Rumah Tangga', bps: row.pkrt, mod: sim.pkrt_sim, lim: 0.45 },
    { name: 'Investasi Bangunan (73,5%)', bps: row.pmtb_bangunan, mod: sim.bgn_sim, lim: 1.20 },
    { name: 'Investasi Mesin & Modal (26,5%)', bps: row.pmtb_nonbangunan, mod: sim.non_sim, lim: 1.50 }
  ];
  document.getElementById('p0-snap-bars').innerHTML = `
    <table class="comp-audit-table">
      <thead>
        <tr>
          <th style="text-align:left;padding-left:0;">Komponen Utama</th>
          <th>BPS</th>
          <th>Data Lapangan</th>
          <th style="padding-right:0;">Selisih</th>
        </tr>
      </thead>
      <tbody>
        ${items.map(it => {
          const g = it.bps - it.mod;
          const col = g > it.lim ? C.RED : (g < -it.lim ? C.INDIGO : C.TEAL);
          return `
            <tr>
              <td class="text-cell" style="padding-left:0;">${it.name}</td>
              <td>${it.bps.toFixed(2)}%</td>
              <td style="color:${C.TEAL};font-weight:600;">${it.mod.toFixed(2)}%</td>
              <td style="padding-right:0;color:${col};font-weight:600;">${g >= 0 ? '+' : ''}${g.toFixed(2)}</td>
            </tr>
          `;
        }).join('')}
      </tbody>
    </table>
  `;
}

function renderActivePage() {
  if (appState.activePage === 0) renderPage0();
  else if (appState.activePage === 1) renderPage1All();
  else if (appState.activePage === 2) renderPage2All();
  else renderPage3All();
  requestAnimationFrame(broadcastIframeHeight);
}

function stepQuarter(delta) {
  const idx = DATA.findIndex(d => d.q === appState.selectedQ);
  if (idx < 0) return;
  const nextIdx = Math.max(0, Math.min(DATA.length - 1, idx + delta));
  selectSharedQuarter(DATA[nextIdx].q);
}

function selectSharedQuarter(q) {
  appState.selectedQ = q;
  ['global-sel-q', 'p1-sel-q', 'p2-sel-q', 'p3-sel-q'].forEach(id => {
    const el = document.getElementById(id);
    if (el && el.querySelector(`option[value="${q}"]`)) el.value = q;
  });
  p1LoadQuarterDefaults(q);
  p2LoadQuarterDefaults(q);
  p3SyncFromQuarter(q);
  renderActivePage();
}

window.addEventListener('keydown', (e) => {
  if (['INPUT', 'SELECT', 'TEXTAREA'].includes(document.activeElement?.tagName)) return;
  if (e.key === 'ArrowLeft') { e.preventDefault(); stepQuarter(-1); }
  if (e.key === 'ArrowRight') { e.preventDefault(); stepQuarter(1); }
  if (e.key === 't' || e.key === 'T') {
    e.preventDefault();
    setTheme(appState.theme === 'dark' ? 'light' : 'dark');
  }
  if (e.key === '0' || e.key === '1' || e.key === '2' || e.key === '3') {
    e.preventDefault();
    switchPage(parseInt(e.key, 10));
  }
});

// ============================================================================
// PAGE 1: NATIONAL ACCOUNTS EXPENDITURE IDENTITY & DISCREPANCY SMOOTHING
// ============================================================================
function p1GetFiltered() {
  return DATA.filter(d => d.year >= appState.p1StartYear && d.year <= appState.p1EndYear);
}

function initPage1() {
  document.getElementById('global-sel-q').innerHTML = DATA.map(d =>
    `<option value="${d.q}" ${d.q === appState.selectedQ ? 'selected' : ''}>${d.q} · BPS ${d.pdb.toFixed(2)}% | Mod ${d.pdb_forensic_audit.toFixed(2)}%</option>`
  ).join('');

  const sYr = document.getElementById('p1-start-yr'), eYr = document.getElementById('p1-end-yr');
  for (let y = 2011; y <= 2026; y++) {
    sYr.innerHTML += `<option value="${y}" ${y===2022?'selected':''}>${y}</option>`;
    eYr.innerHTML += `<option value="${y}" ${y===2026?'selected':''}>${y}</option>`;
  }

  document.getElementById('p1-var-toggles').innerHTML = P1_VARS.map(v => `
    <div class="var-pill ${appState.p1ActiveVars[v.key] ? 'on' : ''}" id="p1-pill-${v.key}" onclick="p1ToggleVar('${v.key}')">
      <span class="swatch" style="background:${v.color}"></span><span>${v.short}</span>
    </div>
  `).join('');

  document.getElementById('p1-sliders').innerHTML = P1_VARS.filter(v => !v.isTarget).map(v => `
    <div class="slider-item" id="p1-sbox-${v.key}">
      <div class="slider-top">
        <span class="slider-name">${v.name}</span>
        <div class="slider-badges">
          <span class="tag-meta" id="p1-off-${v.key}">BPS -</span>
          <span class="tag-val" id="p1-val-${v.key}">-</span>
        </div>
      </div>
      <input type="range" id="p1-rng-${v.key}" min="${v.min}" max="${v.max}" step="${v.step}" oninput="p1OnSlider('${v.key}', this.value)">
    </div>
  `).join('');

  p1PopulateQuarters();
  p1LoadQuarterDefaults(appState.selectedQ);
}

function p1PopulateQuarters() {
  const list = p1GetFiltered();
  if (list.length > 0 && !list.some(d => d.q === appState.selectedQ)) {
    appState.selectedQ = list[list.length - 1].q;
  }
  document.getElementById('p1-sel-q').innerHTML = list.map(d =>
    `<option value="${d.q}" ${d.q === appState.selectedQ ? 'selected' : ''}>${d.q} · BPS ${d.pdb.toFixed(2)}%</option>`
  ).join('');
}

function p1ToggleZoom(normOnly) {
  appState.p1ZoomNormal = normOnly;
  document.getElementById('p1-zoom-norm').classList.toggle('active', normOnly);
  document.getElementById('p1-zoom-full').classList.toggle('active', !normOnly);
  p1RenderLineChart();
}

function p1SetYearRange(s, e, btnId) {
  appState.p1StartYear = s; appState.p1EndYear = e;
  document.getElementById('p1-start-yr').value = s;
  document.getElementById('p1-end-yr').value = e;
  document.getElementById('p1-btn-2011').classList.toggle('active', btnId === 'p1-btn-2011');
  document.getElementById('p1-btn-2017').classList.toggle('active', btnId === 'p1-btn-2017');
  document.getElementById('p1-btn-2022').classList.toggle('active', btnId === 'p1-btn-2022');
  p1PopulateQuarters();
  selectSharedQuarter(appState.selectedQ);
}

function p1CustomYearChange() {
  let s = parseInt(document.getElementById('p1-start-yr').value), e = parseInt(document.getElementById('p1-end-yr').value);
  if (s > e) { const t = s; s = e; e = t; document.getElementById('p1-start-yr').value = s; document.getElementById('p1-end-yr').value = e; }
  appState.p1StartYear = s; appState.p1EndYear = e;
  document.getElementById('p1-btn-2011').classList.toggle('active', s === 2011 && e === 2026);
  document.getElementById('p1-btn-2017').classList.toggle('active', s === 2017 && e === 2026);
  document.getElementById('p1-btn-2022').classList.toggle('active', s === 2022 && e === 2026);
  p1PopulateQuarters();
  selectSharedQuarter(appState.selectedQ);
}

function p1ToggleVar(key) {
  appState.p1ActiveVars[key] = !appState.p1ActiveVars[key];
  document.getElementById('p1-pill-' + key).classList.toggle('on', appState.p1ActiveVars[key]);
  p1RenderLineChart();
}

function p1SetBarMode(mode) {
  appState.p1BarMode = mode;
  document.getElementById('p1-bm-rate').classList.toggle('active', mode === 'rate');
  document.getElementById('p1-bm-contrib').classList.toggle('active', mode === 'contrib');
  p1RenderCompMatrix();
}

function p1LoadQuarterDefaults(q) {
  const row = DATA.find(d => d.q === q) || DATA[DATA.length - 1];
  P1_VARS.filter(v => !v.isTarget).forEach(v => {
    appState.p1SimValues[v.key] = row[v.key];
    const rng = document.getElementById('p1-rng-' + v.key);
    if (rng) rng.value = row[v.key];
    const offEl = document.getElementById('p1-off-' + v.key);
    const valEl = document.getElementById('p1-val-' + v.key);
    const boxEl = document.getElementById('p1-sbox-' + v.key);
    if (offEl) offEl.textContent = `BPS ${row[v.key].toFixed(2)}%`;
    if (valEl) valEl.textContent = `${row[v.key].toFixed(2)}%`;
    if (boxEl) boxEl.classList.remove('modified');
  });
  document.getElementById('p1-status-badge').textContent = `${row.q} · ${row.status}`;
  document.getElementById('p1-quarter-note').textContent = `${row.q} — ${row.catatan}`;
  document.getElementById('p1-bar-q').textContent = row.q;
}

function p1ResetOfficial() {
  p1LoadQuarterDefaults(appState.selectedQ);
  renderPage1All();
}

function p1OnSlider(key, val) {
  const num = parseFloat(val);
  appState.p1SimValues[key] = num;
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const delta = num - row[key];
  const isMod = Math.abs(delta) > 0.01;
  document.getElementById('p1-sbox-' + key)?.classList.toggle('modified', isMod);
  document.getElementById('p1-val-' + key).textContent = `${num.toFixed(2)}%`;
  document.getElementById('p1-off-' + key).textContent = isMod
    ? `${delta >= 0 ? '+' : ''}${delta.toFixed(2)}`
    : `BPS ${row[key].toFixed(2)}%`;
  p1UpdateKPI(); p1RenderLineChart(); p1RenderCompMatrix();
}

function p1ComputeSimPDB(row) {
  const sG = NAW.s_g_q[String(row.quarter)] || 0.074;
  return row.pdb
    + NAW.s_c * (appState.p1SimValues.pkrt - row.pkrt)
    + NAW.s_i * (appState.p1SimValues.pmtb - row.pmtb)
    + sG * (appState.p1SimValues.pkp - row.pkp)
    + NAW.s_x * (appState.p1SimValues.ekspor - row.ekspor)
    - NAW.s_m * (appState.p1SimValues.impor - row.impor);
}

function p1UpdateKPI() {
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const simPdb = p1ComputeSimPDB(row);
  const diff = simPdb - row.pdb;

  document.getElementById('p1-kpi-cur').textContent = `${row.pdb.toFixed(2)}%`;
  document.getElementById('p1-kpi-cur-q').textContent = `${row.q} · ${row.status}`;

  document.getElementById('p1-kpi-5comp').textContent = `${row.pdb_5comp_bps.toFixed(2)}%`;
  const wSign = row.disc_wedge_bps >= 0 ? '+' : '';
  document.getElementById('p1-kpi-disc').innerHTML = `Inv+Diskrepansi: <strong class="mono" style="color:${Math.abs(row.disc_wedge_bps)>0.5?C.RED:C.INK}">${wSign}${row.disc_wedge_bps.toFixed(2)} pp</strong>`;

  const simEl = document.getElementById('p1-kpi-sim');
  simEl.textContent = `${simPdb.toFixed(2)}%`;
  simEl.style.color = Math.abs(diff) > 0.01 ? C.TEAL : C.INK;
  document.getElementById('p1-kpi-diff').textContent = `Perubahan simulasi: ${diff >= 0 ? '+' : ''}${diff.toFixed(2)} pp`;
  document.getElementById('p1-decomp-formula').textContent = `${row.pdb_5comp_bps.toFixed(2)}% + (${wSign}${row.disc_wedge_bps.toFixed(2)}η) = ${simPdb.toFixed(2)}%`;

  document.getElementById('p1-kpi-smooth').textContent = `r = ${METRICS.corr_disc_smoothing.toFixed(2)} (${METRICS.std_5comp_normal.toFixed(2)} → ${METRICS.std_headline_normal.toFixed(2)} pp)`;
  document.getElementById('p1-kpi-smooth-sub').textContent = `Redaman volatilitas komponen inti ke PDB`;

  document.getElementById('p1-kpi-macro').textContent = `IHK ${row.inflasi.toFixed(2)}% · BI ${row.bi_rate.toFixed(2)}%`;
  document.getElementById('p1-kpi-macro-sub').textContent = `Audit: ${row.pdb_forensic_audit.toFixed(2)}% · Pre-Release: ${row.pdb_prerelease_nowcast.toFixed(2)}%`;
}

function p1RenderLineChart() {
  const svg = document.getElementById('p1-line-svg');
  const box = document.getElementById('p1-line-box');
  const W = box.clientWidth > 32 ? box.clientWidth - 16 : 680;
  const H = box.clientHeight > 32 ? box.clientHeight - 16 : 336;
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);

  const data = p1GetFiltered();
  const padL = 46, padR = 34, padT = 24, padB = 34;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const activeMeta = P1_VARS.filter(v => appState.p1ActiveVars[v.key]);
  const selRow = DATA.find(d => d.q === appState.selectedQ) || data[data.length - 1];
  const simPdbVal = p1ComputeSimPDB(selRow);

  let rawMin, rawMax;
  if (appState.p1ZoomNormal) {
    rawMin = 2.0; rawMax = 7.0;
  } else {
    let allVals = [0, 6, simPdbVal];
    data.forEach(d => activeMeta.forEach(v => allVals.push(d[v.key])));
    rawMin = Math.min(...allVals) - 0.5;
    rawMax = Math.max(...allVals) + 0.5;
  }
  const { minY, maxY, ticks, step } = makeCleanTicks(rawMin, rawMax, 6);

  const xOf = i => padL + (data.length <= 1 ? plotW / 2 : (i / (data.length - 1)) * plotW);
  const clampY = val => Math.max(padT, Math.min(padT + plotH, padT + plotH - ((val - minY) / (maxY - minY)) * plotH));

  let html = '';
  ticks.forEach(v => {
    const y = clampY(v);
    html += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="${C.BORDER}" stroke-dasharray="${v===0?'none':'2,2'}" />`;
    html += `<text x="${padL - 8}" y="${y + 3.5}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="10" text-anchor="end">${v.toFixed(step < 1 ? 1 : 0)}%</text>`;
  });

  const selIdx = data.findIndex(d => d.q === appState.selectedQ);
  if (selIdx >= 0) {
    const sx = xOf(selIdx);
    html += `<line x1="${sx}" y1="${padT}" x2="${sx}" y2="${padT + plotH}" stroke="${C.INK}" stroke-width="1" stroke-dasharray="3,3" />`;
    html += `<rect x="${sx - 28}" y="2" width="56" height="16" rx="1" fill="${C.INK}" />`;
    html += `<text x="${sx}" y="13" fill="${C.CARD}" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle">${data[selIdx].q}</text>`;
  }

  const stepLbl = W < 440
    ? (data.length > 40 ? 12 : (data.length > 24 ? 8 : (data.length > 16 ? 6 : 4)))
    : (data.length > 44 ? 8 : (data.length > 24 ? 4 : (data.length > 12 ? 2 : 1)));
  data.forEach((d, i) => {
    if (i % stepLbl === 0 || i === data.length - 1) {
      if (i === data.length - 1 && (i % stepLbl !== 0) && (data.length - 1 - Math.floor((data.length - 1)/stepLbl)*stepLbl) < 2) return;
      html += `<text x="${xOf(i)}" y="${H - 8}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9.5" text-anchor="middle">${d.q}</text>`;
    }
  });

  activeMeta.forEach(v => {
    const pts = data.map((d, i) => [xOf(i), clampY(d[v.key])]);
    const dash = v.dashed ? 'stroke-dasharray="4,3"' : '';
    html += `<path fill="none" stroke="${v.color}" stroke-width="${v.key==='pdb'?2.2:1.6}" stroke-linecap="round" stroke-linejoin="round" ${dash} d="${toSmoothPath(pts)}" />`;
    data.forEach((d, i) => {
      const isSel = d.q === appState.selectedQ;
      html += `<circle cx="${xOf(i)}" cy="${clampY(d[v.key])}" r="${isSel ? 4.2 : 2.2}" fill="${isSel ? C.CARD : v.color}" stroke="${v.color}" stroke-width="${isSel ? 2 : 1}" style="cursor:pointer" onclick="selectSharedQuarter('${d.q}')" onmouseenter="p1ShowTip(event,'${d.q}')" onmouseleave="p1HideTip()" />`;
    });
  });

  if (selIdx >= 0 && Math.abs(simPdbVal - selRow.pdb) > 0.01) {
    const sx = xOf(selIdx);
    html += `<line x1="${sx}" y1="${clampY(selRow.pdb)}" x2="${sx}" y2="${clampY(simPdbVal)}" stroke="${C.TEAL}" stroke-width="2" />`;
    html += `<circle cx="${sx}" cy="${clampY(simPdbVal)}" r="4.8" fill="${C.TEAL}" stroke="${C.CARD}" stroke-width="1.5" />`;
  }
  svg.innerHTML = html;
}

function p1ShowTip(evt, q) {
  const d = DATA.find(r => r.q === q);
  if (!d) return;
  const tip = document.getElementById('p1-tooltip');
  const box = document.getElementById('p1-line-box').getBoundingClientRect();
  tip.innerHTML = `
    <div class="tooltip-head"><span>${d.q}</span><span style="color:${C.MUTED}">${d.status}</span></div>
    <div class="tooltip-row"><span>PDB Headline BPS</span><strong class="mono">${d.pdb.toFixed(2)}%</strong></div>
    <div class="tooltip-row"><span>5-Komponen Inti</span><strong class="mono" style="color:${C.RED}">${d.pdb_5comp_bps.toFixed(2)}%</strong></div>
    <div class="tooltip-row"><span>Inv + Diskrepansi</span><strong class="mono">${d.disc_wedge_bps >= 0 ? '+' : ''}${d.disc_wedge_bps.toFixed(2)} pp</strong></div>
    <div class="tooltip-row"><span>PK-RT / PMTB</span><strong class="mono">${d.pkrt.toFixed(2)}% / ${d.pmtb.toFixed(2)}%</strong></div>
    <div class="tooltip-row"><span>Ekspor / Impor (−M)</span><strong class="mono">${d.ekspor.toFixed(2)}% / ${d.impor.toFixed(2)}%</strong></div>
  `;
  tip.style.display = 'block';
  let left = evt.clientX - box.left + 14, top = evt.clientY - box.top - 10;
  if (left + 256 > box.width) left = Math.max(6, box.width - 260);
  if (top + 150 > box.height) top = Math.max(6, box.height - 155);
  tip.style.left = Math.max(6, left) + 'px';
  tip.style.top = Math.max(6, top) + 'px';
}
function p1HideTip() { document.getElementById('p1-tooltip').style.display = 'none'; }

function p1RenderCompMatrix() {
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const simPdb = p1ComputeSimPDB(row);
  const sG = NAW.s_g_q[String(row.quarter)] || 0.074;
  const isContrib = appState.p1BarMode === 'contrib';
  const unit = isContrib ? ' pp' : '%';

  const items = isContrib ? [
    { label: 'PDB Headline Total', off: row.pdb, sim: simPdb },
    { label: 'Konsumsi Rumah Tangga (s_C = 53,2%)', off: row.pkrt * NAW.s_c, sim: appState.p1SimValues.pkrt * NAW.s_c },
    { label: 'Investasi / PMTB (s_I = 31,2%)', off: row.pmtb * NAW.s_i, sim: appState.p1SimValues.pmtb * NAW.s_i },
    { label: `Konsumsi Pemerintah (s_G = ${(sG*100).toFixed(1)}%)`, off: row.pkp * sG, sim: appState.p1SimValues.pkp * sG },
    { label: 'Ekspor Netto (s_X·X − s_M·M)', off: row.ekspor * NAW.s_x - row.impor * NAW.s_m, sim: appState.p1SimValues.ekspor * NAW.s_x - appState.p1SimValues.impor * NAW.s_m },
    { label: 'LNPRT + Inventori + Diskrepansi (η)', off: row.disc_wedge_bps, sim: row.disc_wedge_bps }
  ] : [
    { label: 'PDB Headline Total', off: row.pdb, sim: simPdb },
    { label: '5-Komponen Inti (Ex-Diskrepansi)', off: row.pdb_5comp_bps, sim: simPdb - row.disc_wedge_bps },
    { label: 'Konsumsi Rumah Tangga (PK-RT)', off: row.pkrt, sim: appState.p1SimValues.pkrt },
    { label: 'Investasi Fisik (PMTB)', off: row.pmtb, sim: appState.p1SimValues.pmtb },
    { label: 'Konsumsi Pemerintah (PK-P)', off: row.pkp, sim: appState.p1SimValues.pkp },
    { label: 'Ekspor / Impor (−M)', off: row.ekspor, sim: appState.p1SimValues.impor }
  ];

  const maxAbs = Math.max(3.5, ...items.map(x => Math.max(Math.abs(x.off), Math.abs(x.sim))));
  document.getElementById('p1-comp-table-wrap').innerHTML = `
    <table class="comp-audit-table">
      <thead>
        <tr>
          <th style="text-align:left;">Komponen Neraca Nasional</th>
          <th>Resmi BPS</th>
          <th>Simulasi</th>
          <th>Selisih</th>
          <th style="width:28%;text-align:center;">Proporsi Visual</th>
        </tr>
      </thead>
      <tbody>
        ${items.map((it, i) => {
          const d = it.sim - it.off;
          const pct = Math.min(49, (Math.abs(it.sim) / maxAbs) * 49);
          const left = it.sim >= 0 ? 50 : (50 - pct);
          const col = it.sim < 0 ? C.RED : (i === 0 ? C.INK : C.TEAL);
          return `
            <tr>
              <td class="text-cell" style="font-weight:${i===0?600:400};">${it.label}</td>
              <td>${it.off >= 0 && isContrib ? '+' : ''}${it.off.toFixed(2)}${unit}</td>
              <td style="font-weight:600;">${it.sim >= 0 && isContrib ? '+' : ''}${it.sim.toFixed(2)}${unit}</td>
              <td style="color:${Math.abs(d)>0.01?C.TEAL:C.MUTED};">${d >= 0 ? '+' : ''}${d.toFixed(2)}</td>
              <td>
                <div class="gap-track">
                  <div class="gap-zero"></div>
                  <div class="gap-fill" style="left:${left}%;width:${Math.max(1.5, pct)}%;background:${col};"></div>
                </div>
              </td>
            </tr>
          `;
        }).join('')}
      </tbody>
    </table>
  `;
}

function p1GetTableRows() {
  const qStr = (document.getElementById('p1-search')?.value || '').toLowerCase().trim();
  const list = p1GetFiltered().filter(d => !qStr || d.q.toLowerCase().includes(qStr) || d.status.toLowerCase().includes(qStr));
  const { col, asc } = appState.p1Sort;
  list.sort((a, b) => typeof a[col] === 'string' ? (asc ? a[col].localeCompare(b[col]) : b[col].localeCompare(a[col])) : (asc ? a[col] - b[col] : b[col] - a[col]));
  return list;
}

function p1RenderTable() {
  const list = p1GetTableRows();
  const { col, asc } = appState.p1Sort;
  ['q','pdb','pdb_5comp_bps','disc_wedge_bps','pkrt','pmtb','pmtb_bangunan','pmtb_nonbangunan','pkp','ekspor','impor'].forEach(k => {
    const el = document.getElementById('s1-' + k);
    if (el) el.textContent = col === k ? (asc ? '↑' : '↓') : '';
  });
  document.getElementById('p1-table-range').textContent = `${appState.p1StartYear}–${appState.p1EndYear} (${list.length} Q)`;
  const fmt = v => `<span class="${v >= 0 ? '' : 'neg'}">${v >= 0 ? '+' : ''}${v.toFixed(2)}%</span>`;
  document.getElementById('p1-tbody').innerHTML = list.map(d => `
    <tr class="${d.q === appState.selectedQ ? 'selected-row' : ''}" onclick="selectSharedQuarter('${d.q}')">
      <td><strong>${d.q}</strong></td>
      <td style="font-weight:600;">${d.pdb >= 0 ? '+' : ''}${d.pdb.toFixed(2)}%</td>
      <td>${d.pdb_5comp_bps >= 0 ? '+' : ''}${d.pdb_5comp_bps.toFixed(2)}%</td>
      <td style="color:${Math.abs(d.disc_wedge_bps) > 0.50 ? C.RED : C.MUTED};font-weight:${Math.abs(d.disc_wedge_bps)>0.5?600:400};">${d.disc_wedge_bps >= 0 ? '+' : ''}${d.disc_wedge_bps.toFixed(2)} pp</td>
      <td>${fmt(d.pkrt)}</td>
      <td>${fmt(d.pmtb)}</td>
      <td>${fmt(d.pmtb_bangunan)}</td>
      <td>${fmt(d.pmtb_nonbangunan)}</td>
      <td>${fmt(d.pkp)}</td>
      <td>${fmt(d.ekspor)}</td>
      <td>${d.impor >= 0 ? '+' : ''}${d.impor.toFixed(2)}%</td>
    </tr>
  `).join('');
}

function renderPage1All() {
  p1UpdateKPI(); p1RenderLineChart(); p1RenderCompMatrix(); p1RenderTable();
}

// ============================================================================
// PAGE 2: DUAL-MODE FORENSIC AUDIT & PRE-RELEASE NOWCASTING (ZERO PRIOR)
// ============================================================================
function p2GetBandForRow(d) {
  const useAudit = appState.p2EvalMode === 'audit' && d.year >= 2017;
  if (appState.p2BandMode === 'pi95') {
    return useAudit ? d.pi95_audit : d.pi95_nowcast;
  }
  return parseFloat(appState.p2BandMode);
}

function p2ClassifyDirectional(dev, band) {
  const warn = Math.min(0.30, band * 0.62);
  if (dev > band) return { label: `Di Atas Pola (>+${band.toFixed(2)}%)`, short: 'Di Atas Pola', color: C.RED, rank: 3, isUpsideOut: true, noteCls: 'anomaly' };
  if (dev > warn) return { label: `Perlu Dicermati (+${warn.toFixed(2)} s.d. +${band.toFixed(2)})`, short: 'Perlu Dicermati', color: C.AMBER, rank: 2, isUpsideOut: false, noteCls: 'warn' };
  if (dev < -band) return { label: `Di Bawah Pola (<-${band.toFixed(2)}%)`, short: 'Di Bawah Pola', color: C.INDIGO, rank: 2, isUpsideOut: false, noteCls: 'aligned' };
  return { label: `Sesuai Pola (≤±${warn.toFixed(2)}%)`, short: 'Sesuai Pola', color: C.TEAL, rank: 1, isUpsideOut: false, noteCls: 'aligned' };
}

function p2ComputeBridgeRow(d) {
  const custom = (appState.p2CustomQ && appState.p2CustomQ.q === d.q) ? appState.p2CustomQ : null;
  const B = p2GetBandForRow(d);
  const isAudit = appState.p2EvalMode === 'audit';

  let pkrt_sim = d.pkrt_bridge;
  let bgn_sim = d.pmtb_bgn_bridge;
  let non_sim = d.pmtb_non_bridge;
  let pmtb_sim = d.pmtb_bridge;
  let audit_sim = d.pdb_forensic_audit;
  let nowcast_sim = d.pdb_prerelease_nowcast;

  if (custom) {
    const cC = EQ.pkrt.coefs, cIB = EQ.pmtb_bangunan.coefs, cIN = EQ.pmtb_nonbangunan.coefs, cNW = EQ.prerelease_nowcast.coefs;
    pkrt_sim = EQ.pkrt.intercept
      + cC.ipr_clean * custom.ipr_clean
      + cC.ikk_norm * (custom.ikk_idx - 100.0)
      + cC.mobil_clean * custom.mobil_w
      + cC.kredit_kons_yoy * custom.kredit_kons_lag
      + cC.ppn_clean * custom.pajak_w
      + cC.eid_wt * d.eid_wt
      + cC.inf_gap * custom.inf_gap_lag
      + d.covid_adj_pkrt;

    bgn_sim = EQ.pmtb_bangunan.intercept
      + cIB.semen_yoy * custom.semen_yoy
      + cIB.properti_yoy * custom.properti_yoy
      + cIB.kredit_inv_yoy * custom.kredit_inv_lag
      + cIB.bi_tight * (custom.bi_rate_lag - 4.75)
      + d.covid_adj_pmtb_bgn;

    non_sim = EQ.pmtb_nonbangunan.intercept
      + cIN.impor_modal_w * custom.impor_modal_w
      + cIN.pmi_norm * (custom.pmi - 50.0)
      + cIN.kredit_inv_yoy * custom.kredit_inv_lag
      + cIN.mobil_clean * custom.mobil_w
      + d.covid_adj_pmtb_non;

    pmtb_sim = NAW.w_bgn * bgn_sim + NAW.w_non * non_sim;
    audit_sim = d.pdb - NAW.s_c * (d.pkrt - pkrt_sim) - NAW.s_i * (d.pmtb - pmtb_sim);

    nowcast_sim = EQ.prerelease_nowcast.intercept
      + cNW.ipr_clean * custom.ipr_clean
      + cNW.ikk_norm * (custom.ikk_idx - 100.0)
      + cNW.semen_yoy * custom.semen_yoy
      + cNW.properti_yoy * Math.max(-25.0, Math.min(25.0, custom.properti_yoy))
      + cNW.impor_modal_w * custom.impor_modal_w
      + cNW.pmi_norm * (custom.pmi - 50.0)
      + cNW.ppn_clean * custom.pajak_w
      + (d.fisc_apbn_pp ?? 0)
      + cNW.ekspor_brg_yoy * d.ekspor_brg_yoy
      + cNW.eid_wt * d.eid_wt
      + d.covid_adj_nowcast;
  }

  // Komponen Mode-B (N=18) dikalibrasi mulai rezim 2017 Q1; untuk kuartal pra-2017 gunakan Mode-A (N=47, 2011 Q2–2024 Q4) agar bebas ekstrapolasi luar-rezim
  const hasAuditDomain = d.year >= 2017;
  const useAudit = isAudit && hasAuditDomain;
  const active_val = useAudit ? audit_sim : nowcast_sim;
  const alt_val = isAudit ? nowcast_sim : (hasAuditDomain ? audit_sim : null);
  const pca_val = useAudit ? d.pdb_forensic_pca : d.pdb_prerelease_pca;
  const dev_active = d.pdb - active_val;
  const cls = p2ClassifyDirectional(dev_active, B);

  return {
    pkrt_sim, bgn_sim, non_sim, pmtb_sim,
    audit_sim, nowcast_sim, has_audit_domain: hasAuditDomain,
    active_val, alt_val, pca_val,
    band_q: B,
    dev_active,
    plaus_dyn: cls.label,
    plaus_short: cls.short,
    plaus_col: cls.color,
    plaus_rank: cls.rank,
    is_upside_out: cls.isUpsideOut,
    note_cls: cls.noteCls
  };
}

function p2GetFiltered() {
  if (appState.p2Filter === 'POST2022') return DATA.filter(d => d.year >= 2022);
  if (appState.p2Filter === 'POST2017') return DATA.filter(d => d.year >= 2017);
  if (appState.p2Filter === 'EXCOVID_ALL') return DATA.filter(d => d.year !== 2020 && d.year !== 2021);
  if (appState.p2Filter === 'FLAGGED') return DATA.filter(d => p2ComputeBridgeRow(d).dev_active > 0.28);
  return DATA;
}

function p2GetSliderBetaInfo(key) {
  const cC = EQ.pkrt.coefs, cIB = EQ.pmtb_bangunan.coefs, cIN = EQ.pmtb_nonbangunan.coefs, cNW = EQ.prerelease_nowcast.coefs;
  if (appState.p2EvalMode === 'audit') {
    const mapAudit = {
      ipr_clean:       { mag: Math.abs(cC.ipr_clean), note: '' },
      ikk_idx:         { mag: Math.abs(cC.ikk_norm), note: '' },
      mobil_w:         { mag: Math.abs(cC.mobil_clean) + Math.abs(cIN.mobil_clean), note: 'Koefisien β = 0 pada Konsumsi RT & Investasi Mesin (tereduksi regularisasi Ridge karena kolinear)' },
      kredit_kons_lag: { mag: Math.abs(cC.kredit_kons_yoy), note: 'Koefisien β = 0 pada Konsumsi RT (tereduksi regularisasi sign-cone LOOCV Ridge)' },
      pajak_w:         { mag: Math.abs(cC.ppn_clean), note: '' },
      inf_gap_lag:     { mag: Math.abs(cC.inf_gap), note: '' },
      semen_yoy:       { mag: Math.abs(cIB.semen_yoy), note: '' },
      properti_yoy:    { mag: Math.abs(cIB.properti_yoy), note: '' },
      impor_modal_w:   { mag: Math.abs(cIN.impor_modal_w), note: '' },
      pmi:             { mag: Math.abs(cIN.pmi_norm), note: 'Koefisien β = 0 pada model komponen Investasi Mesin (aktif pada mode Perkiraan Sebelum Rilis)' },
      kredit_inv_lag:  { mag: Math.abs(cIB.kredit_inv_yoy) + Math.abs(cIN.kredit_inv_yoy), note: '' },
      bi_rate_lag:     { mag: Math.abs(cIB.bi_tight), note: 'Koefisien β = 0 pada Investasi Bangunan (tereduksi regularisasi sign-cone LOOCV Ridge)' }
    };
    return mapAudit[key] || { mag: 1, note: '' };
  }
  const mapNowcast = {
    ipr_clean:       { mag: Math.abs(cNW.ipr_clean), note: '' },
    ikk_idx:         { mag: Math.abs(cNW.ikk_norm), note: '' },
    mobil_w:         { mag: 0, note: 'Tidak masuk ke 4 faktor ringkas Perkiraan Sebelum Rilis (β = 0)' },
    kredit_kons_lag: { mag: 0, note: 'Tidak masuk ke 4 faktor ringkas Perkiraan Sebelum Rilis (β = 0)' },
    pajak_w:         { mag: Math.abs(cNW.ppn_clean), note: '' },
    inf_gap_lag:     { mag: 0, note: 'Hanya digunakan pada persamaan komponen Konsumsi RT (β = 0 di Pra-Rilis)' },
    semen_yoy:       { mag: Math.abs(cNW.semen_yoy), note: '' },
    properti_yoy:    { mag: Math.abs(cNW.properti_yoy), note: '' },
    impor_modal_w:   { mag: Math.abs(cNW.impor_modal_w), note: '' },
    pmi:             { mag: Math.abs(cNW.pmi_norm), note: '' },
    kredit_inv_lag:  { mag: 0, note: 'Hanya digunakan pada persamaan komponen Investasi (β = 0 di Pra-Rilis)' },
    bi_rate_lag:     { mag: 0, note: 'Koefisien β = 0 pada mode aktif' }
  };
  return mapNowcast[key] || { mag: 1, note: '' };
}

function p2SyncZeroBetaBadges() {
  [...P2_PKRT_SLIDERS, ...P2_PMTB_SLIDERS].forEach(s => {
    const info = p2GetSliderBetaInfo(s.key);
    const isZero = info.mag < 1e-6;
    const zEl = document.getElementById('p2-szero-' + s.key);
    const boxEl = document.getElementById('p2-sbox-' + s.key);
    if (zEl) {
      zEl.style.display = isZero ? 'inline-flex' : 'none';
      if (info.note) zEl.title = info.note;
    }
    if (boxEl) {
      boxEl.classList.toggle('zero-weight', isZero);
      if (isZero && info.note) boxEl.title = info.note;
      else boxEl.removeAttribute('title');
    }
  });
}

function initPage2() {
  document.getElementById('p2-r2-c').textContent = METRICS.r2_normal_pkrt.toFixed(2);
  document.getElementById('p2-sel-q').innerHTML = DATA.map(d =>
    `<option value="${d.q}" ${d.q === appState.selectedQ ? 'selected' : ''}>${d.q} · BPS ${d.pdb.toFixed(2)}% | Mod ${d.pdb_forensic_audit.toFixed(2)}%</option>`
  ).join('');

  document.getElementById('p2-var-toggles').innerHTML = P2_SERIES.map(s => `
    <div class="var-pill ${appState.p2ActiveSeries[s.key] ? 'on' : ''}" id="p2-pill-${s.key}" onclick="p2ToggleSeries('${s.key}')">
      <span class="swatch" style="background:${s.color}"></span><span>${s.label}</span>
    </div>
  `).join('');

  const buildSliders = (arr) => arr.map(s => `
    <div class="slider-item" id="p2-sbox-${s.key}">
      <div class="slider-top">
        <span class="slider-name" title="${s.label}">${s.label}</span>
        <div class="slider-badges">
          <span class="tag-zero" id="p2-szero-${s.key}" style="display:none;">β = 0</span>
          <span class="tag-lag">${s.lag === 0 ? 't' : 't−' + s.lag}</span>
          <span class="tag-val" id="p2-sval-${s.key}">-</span>
        </div>
      </div>
      <input type="range" id="p2-srng-${s.key}" min="${s.min}" max="${s.max}" step="${s.step}" oninput="p2OnIndicatorSlider('${s.key}', this.value)">
    </div>
  `).join('');

  document.getElementById('p2-pkrt-sliders').innerHTML = buildSliders(P2_PKRT_SLIDERS);
  document.getElementById('p2-pmtb-sliders').innerHTML = buildSliders(P2_PMTB_SLIDERS);
  p2SyncZeroBetaBadges();

  const targetMap = { PKRT: ['pkrt', 'Konsumsi RT'], PMTB_BGN: ['pmtb_bangunan', 'Investasi Bgn'], PMTB_NON: ['pmtb_nonbangunan', 'Investasi Mesin'] };
  document.getElementById('p2-lag-tbody').innerHTML = LAGS.map(lg => {
    const [eqKey, badgeTxt] = targetMap[lg.target];
    const beta = EQ[eqKey].coefs[lg.var] ?? 0;
    const se = EQ[eqKey].ses[lg.var] ?? 0;
    const lagBadge = lg.selected_lag === 0 ? 't' : `t−${lg.selected_lag}`;
    return `
      <tr>
        <td class="text-cell"><strong>${lg.label}</strong></td>
        <td class="text-cell"><span class="status-pill">${badgeTxt}</span></td>
        <td style="text-align:center;"><span class="tag-lag">${lagBadge}</span></td>
        <td style="font-weight:600;color:${beta < 0 ? C.RED : (beta > 0 ? C.TEAL : C.MUTED)}">${beta >= 0 ? '+' : ''}${beta.toFixed(4)}</td>
        <td style="color:var(--d-muted)">±${se.toFixed(4)}</td>
        <td>${lg.r_L0 >= 0 ? '+' : ''}${lg.r_L0.toFixed(2)}</td>
        <td>${lg.r_L1 >= 0 ? '+' : ''}${lg.r_L1.toFixed(2)}</td>
        <td>${lg.r_L2 >= 0 ? '+' : ''}${lg.r_L2.toFixed(2)}</td>
        <td>${lg.r_L3 >= 0 ? '+' : ''}${lg.r_L3.toFixed(2)}</td>
        <td class="text-cell" style="color:var(--d-muted);font-size:11.5px;">${lg.rationale}</td>
      </tr>
    `;
  }).join('');

  p2LoadQuarterDefaults(appState.selectedQ);
}

function p2SetEvalMode(mode) {
  appState.p2EvalMode = mode;
  document.getElementById('p2-mode-audit').classList.toggle('active', mode === 'audit');
  document.getElementById('p2-mode-nowcast').classList.toggle('active', mode === 'nowcast');
  document.getElementById('p2-chart-title').textContent = mode === 'audit'
    ? 'Lintasan PDB Resmi BPS vs Perkiraan Data Lapangan (Data Penuh)'
    : 'Lintasan PDB Resmi BPS vs Perkiraan Sebelum Rilis BPS';
  p2SyncZeroBetaBadges();
  renderPage2All();
}

function p2LoadQuarterDefaults(q) {
  const row = DATA.find(d => d.q === q) || DATA[DATA.length - 1];
  appState.p2CustomQ = null;
  [...P2_PKRT_SLIDERS, ...P2_PMTB_SLIDERS].forEach(s => {
    const rng = document.getElementById('p2-srng-' + s.key);
    const valEl = document.getElementById('p2-sval-' + s.key);
    const boxEl = document.getElementById('p2-sbox-' + s.key);
    if (rng) rng.value = row[s.key];
    if (valEl) valEl.textContent = `${row[s.key].toFixed(1)}${s.unit}`;
    if (boxEl) boxEl.classList.remove('modified');
  });
  document.getElementById('p2-bar-q').textContent = row.q;
}

function p2ResetQuarterIndicators() {
  p2LoadQuarterDefaults(appState.selectedQ);
  renderPage2All();
}

function p2OnIndicatorSlider(key, val) {
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  if (!appState.p2CustomQ || appState.p2CustomQ.q !== row.q) {
    appState.p2CustomQ = {
      q: row.q,
      ipr_clean: row.ipr_clean, ikk_idx: row.ikk_idx, mobil_w: row.mobil_w,
      kredit_kons_lag: row.kredit_kons_lag, pajak_w: row.pajak_w, inf_gap_lag: row.inf_gap_lag,
      semen_yoy: row.semen_yoy, properti_yoy: row.properti_yoy, impor_modal_w: row.impor_modal_w,
      pmi: row.pmi, kredit_inv_lag: row.kredit_inv_lag, bi_rate_lag: row.bi_rate_lag
    };
  }
  const num = parseFloat(val);
  appState.p2CustomQ[key] = num;
  const meta = [...P2_PKRT_SLIDERS, ...P2_PMTB_SLIDERS].find(x => x.key === key);
  const isMod = Math.abs(num - row[key]) > 0.05;
  document.getElementById('p2-sbox-' + key)?.classList.toggle('modified', isMod);
  document.getElementById('p2-sval-' + key).textContent = `${num.toFixed(1)}${meta.unit}`;
  renderPage2All();
}

function p2SetFilter(mode, btnId) {
  appState.p2Filter = mode;
  ['p2-zoom-norm','p2-f-2017','p2-f-excov','p2-f-all','p2-f-dev'].forEach(id => document.getElementById(id)?.classList.toggle('active', id === btnId));
  const list = p2GetFiltered();
  if (list.length > 0 && !list.some(d => d.q === appState.selectedQ)) {
    selectSharedQuarter(list[list.length - 1].q);
    return;
  }
  renderPage2All();
}

function p2SetBandMode(val) {
  appState.p2BandMode = val;
  renderPage2All();
}

function p2SetChartMode(mode) {
  appState.p2ChartMode = mode;
  p2RenderLineChart();
}

function p2ToggleSeries(key) {
  appState.p2ActiveSeries[key] = !appState.p2ActiveSeries[key];
  document.getElementById('p2-pill-' + key).classList.toggle('on', appState.p2ActiveSeries[key]);
  p2RenderLineChart();
}

function p2UpdateKPI() {
  const isAudit = appState.p2EvalMode === 'audit';
  if (isAudit) {
    document.getElementById('p2-kpi-fit').textContent = `R² Bgn ${METRICS.r2_normal_pmtb_bgn.toFixed(2)} · Mesin ${METRICS.r2_normal_pmtb_non.toFixed(2)}`;
    document.getElementById('p2-kpi-fit-sub').textContent = `PK-RT R² ${METRICS.r2_normal_pkrt.toFixed(2)} · PI Coverage 95,8%`;
  } else {
    document.getElementById('p2-kpi-fit').textContent = `R² ${METRICS.r2_normal_nowcast.toFixed(2)} · LOO ${METRICS.rmse_nowcast_loocv.toFixed(2)} pp`;
    const nCal = EQ.prerelease_nowcast.n_cal || 47;
    const kFac = EQ.prerelease_nowcast.k_factors || 4;
    const oos2526 = METRICS.rmse_oos_2025_2026_expanding ?? METRICS.rmse_oos_expanding;
    document.getElementById('p2-kpi-fit-sub').textContent = `N=${nCal}, ${kFac} Faktor (α=${EQ.prerelease_nowcast.alpha_loocv.toFixed(2)}) · OOS 25–26: ${oos2526.toFixed(2)} pp`;
  }

  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const sim = p2ComputeBridgeRow(row);
  const B = sim.band_q;

  document.getElementById('p2-kpi-vs').textContent = `${row.pdb.toFixed(2)}% vs ${sim.active_val.toFixed(2)}%`;
  document.getElementById('p2-kpi-vs-sub').textContent = sim.alt_val !== null
    ? `${row.q} · ${isAudit ? 'Pra-Rilis' : 'Data Penuh'}: ${sim.alt_val.toFixed(2)}%`
    : `${row.q} · Pra-2017 (Basis N=47 Pra-Rilis)`;

  const devEl = document.getElementById('p2-kpi-dev');
  devEl.textContent = `${sim.dev_active >= 0 ? '+' : ''}${sim.dev_active.toFixed(2)} pp · ${sim.plaus_short}`;
  devEl.style.color = sim.plaus_col;
  document.getElementById('p2-verdict-card').style.borderTopColor = sim.plaus_col;
  document.getElementById('p2-kpi-dev-sub').textContent = `Pita (±${B.toFixed(2)}): [${(sim.active_val - B).toFixed(2)}%, ${(sim.active_val + B).toFixed(2)}%]`;

  document.getElementById('p2-kpi-comp').textContent = `Bgn ${sim.bgn_sim.toFixed(1)}% · Mesin ${sim.non_sim.toFixed(1)}%`;
  document.getElementById('p2-kpi-comp-sub').textContent = `BPS: Bgn ${row.pmtb_bangunan.toFixed(1)}% · Mesin ${row.pmtb_nonbangunan.toFixed(1)}%`;

  document.getElementById('p2-kpi-counts').textContent = `${row.n_models_flagged}/4 Model · η ${row.disc_wedge_bps>=0?'+':''}${row.disc_wedge_bps.toFixed(2)}`;
  document.getElementById('p2-kpi-counts-sub').textContent = `Roll. OOS: A ${row.pdb_oos_exp_a.toFixed(2)}% | B ${row.pdb_oos_exp_b.toFixed(2)}%`;

  document.getElementById('p2-status-badge').innerHTML = `${row.q} · <strong style="color:${sim.plaus_col}">${sim.plaus_dyn}</strong>`;
  document.getElementById('p2-sub-pkrt').textContent = `Mod ${sim.pkrt_sim.toFixed(2)}% | BPS ${row.pkrt.toFixed(2)}%`;
  document.getElementById('p2-sub-pmtb').textContent = `Mod ${sim.pmtb_sim.toFixed(2)}% | BPS ${row.pmtb.toFixed(2)}%`;

  const gapC = NAW.s_c * (row.pkrt - sim.pkrt_sim);
  const gapIb = NAW.s_i * NAW.w_bgn * (row.pmtb_bangunan - sim.bgn_sim);
  const gapIn = NAW.s_i * NAW.w_non * (row.pmtb_nonbangunan - sim.non_sim);
  const fiscNow = row.fisc_apbn_pp ?? 0;
  document.getElementById('p2-forensic-breakdown').innerHTML = `
    <div class="decomp-row">
      <span>Sumbangan Selisih per Sektor:</span>
      <span class="mono">Konsumsi <strong>${gapC>=0?'+':''}${gapC.toFixed(2)}</strong> · Bgn <strong>${gapIb>=0?'+':''}${gapIb.toFixed(2)}</strong> · Mesin <strong>${gapIn>=0?'+':''}${gapIn.toFixed(2)} poin</strong></span>
    </div>
    <div class="decomp-row">
      <span>Pos Inventori &amp; Selisih Statistik:</span>
      <strong class="mono" style="color:${Math.abs(row.disc_wedge_bps)>0.5?C.RED:C.INK}">${row.disc_wedge_bps>=0?'+':''}${row.disc_wedge_bps.toFixed(2)} poin (5 Komp: ${row.pdb_5comp_bps.toFixed(2)}%)</strong>
    </div>
    <div class="decomp-row">
      <span>Kanal Fiskal Pra-Rilis (0,28·s_G·ΔAPBN):</span>
      <span class="mono" style="color:${Math.abs(fiscNow)>0.05?C.TEAL:C.MUTED}"><strong>${fiscNow>=0?'+':''}${fiscNow.toFixed(2)} poin</strong> (APBN ${row.belanja_apbn_yoy>=0?'+':''}${row.belanja_apbn_yoy.toFixed(1)}%)</span>
    </div>
  `;

  // Sync summary note cleanly with active band & mode
  const noteBox = document.getElementById('p2-note-box');
  noteBox.className = `context-note ${sim.note_cls}`;
  document.getElementById('p2-note-head').innerHTML = `Ringkasan ${row.q} — <span style="color:${sim.plaus_col}">${sim.plaus_short} (${sim.dev_active>=0?'+':''}${sim.dev_active.toFixed(2)} vs ±${B.toFixed(2)})</span>`;
  const cleanNote = row.isu_kritik.replace(/^(ANOMALI FORENSIK KUAT:|ANOMALI FORENSIK \/ FRONT-LOADING APBN:|ANOMALI FORENSIK:|ANOMALI DISKREPANSI & KONSUMSI:|DIVERGENSI INVESTASI & MANUFAKTUR:)\s*/i, '');
  document.getElementById('p2-quarter-note').textContent = cleanNote;
}

function p2UpdateLegend() {
  const strip = document.getElementById('p2-legend-strip');
  const isAudit = appState.p2EvalMode === 'audit';
  if (appState.p2ChartMode === 'res') {
    strip.innerHTML = `
      <span class="legend-item"><span class="swatch" style="background:var(--d-teal)"></span> Sesuai Pola</span>
      <span class="legend-item"><span class="swatch" style="background:var(--d-amber)"></span> Perlu Dicermati</span>
      <span class="legend-item"><span class="swatch" style="background:var(--d-red)"></span> Di Atas Pola (&gt;Batas Atas)</span>
      <span class="legend-item"><span class="swatch" style="background:var(--d-indigo)"></span> Di Bawah Pola (&lt;Batas Bawah)</span>
    `;
    return;
  }
  const items = [];
  if (appState.p2ActiveSeries.bps) items.push(`<span class="legend-item"><span class="legend-line" style="background:var(--p-ink)"></span> PDB Resmi BPS</span>`);
  if (appState.p2ActiveSeries.active_model) items.push(`<span class="legend-item"><span class="legend-line" style="background:var(--d-teal);height:2.5px;"></span> ${isAudit ? 'Perkiraan Data Penuh' : 'Perkiraan Pra-Rilis'}</span>`);
  if (appState.p2ActiveSeries.band) items.push(`<span class="legend-item"><span class="swatch" style="background:var(--d-teal);opacity:0.25;"></span> Rentang Wajar</span>`);
  if (appState.p2ActiveSeries.alt_model) items.push(`<span class="legend-item"><span class="legend-line" style="background:var(--d-indigo)"></span> ${isAudit ? 'Perkiraan Pra-Rilis' : 'Perkiraan Data Penuh'}</span>`);
  if (appState.p2ActiveSeries.pca_model) items.push(`<span class="legend-item"><span class="legend-line" style="background:var(--d-amber)"></span> Model Faktor (PCA)</span>`);
  if (appState.p2ActiveSeries.core5) items.push(`<span class="legend-item"><span class="legend-line" style="background:var(--d-red)"></span> 5 Komponen Utama</span>`);
  items.push(`<span class="legend-item"><span class="swatch" style="background:var(--d-red)"></span> Di Atas Batas Wajar</span>`);
  strip.innerHTML = items.join('');
}

function p2RenderLineChart() {
  p2UpdateLegend();
  const svg = document.getElementById('p2-line-svg');
  const box = document.getElementById('p2-line-box');
  const W = box.clientWidth > 32 ? box.clientWidth - 16 : 680;
  const H = box.clientHeight > 32 ? box.clientHeight - 16 : 336;
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);

  const list = p2GetFiltered();
  if (!list.length) {
    svg.innerHTML = `<text x="${W/2}" y="${H/2}" fill="${C.MUTED}" text-anchor="middle" font-size="12">Tidak ada kuartal pada filter ini</text>`;
    return;
  }
  const simList = list.map(d => ({ ...d, ...p2ComputeBridgeRow(d) }));
  const padL = 46, padR = 34, padT = 26, padB = 34;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const xOf = i => padL + (simList.length <= 1 ? plotW / 2 : (i / (simList.length - 1)) * plotW);

  if (appState.p2ChartMode === 'res') {
    const avgB = simList.reduce((a, x) => a + x.band_q, 0) / simList.length;
    let rVals = [-avgB - 0.15, avgB + 0.15];
    simList.forEach(d => rVals.push(d.dev_active));
    const { minY, maxY, ticks } = makeCleanTicks(Math.min(...rVals), Math.max(...rVals), 5);
    const yOf = v => padT + plotH - ((v - minY) / (maxY - minY)) * plotH;
    const y0 = yOf(0);

    let html = `<rect x="${padL}" y="${yOf(avgB)}" width="${plotW}" height="${Math.abs(yOf(-avgB) - yOf(avgB))}" fill="${C.TEAL}" opacity="0.08" />`;
    ticks.forEach(v => {
      html += `<line x1="${padL}" y1="${yOf(v)}" x2="${W - padR}" y2="${yOf(v)}" stroke="${C.BORDER}" stroke-dasharray="2,2" />`;
      html += `<text x="${padL - 8}" y="${yOf(v) + 3.5}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9.5" text-anchor="end">${v > 0 ? '+' : ''}${v.toFixed(2)}</text>`;
    });
    for (const lv of [-avgB, avgB]) {
      html += `<line x1="${padL}" y1="${yOf(lv)}" x2="${W - padR}" y2="${yOf(lv)}" stroke="${lv>0?C.RED:C.INDIGO}" stroke-width="1.1" stroke-dasharray="4,3" />`;
    }
    html += `<line x1="${padL}" y1="${y0}" x2="${W - padR}" y2="${y0}" stroke="${C.INK}" stroke-width="1.1" />`;

    const bW = Math.max(3.5, Math.min(20, (plotW / simList.length) * 0.58));
    const stepLbl = W < 440
      ? (simList.length > 40 ? 12 : (simList.length > 24 ? 8 : (simList.length > 16 ? 5 : 3)))
      : (simList.length > 44 ? 8 : (simList.length > 24 ? 4 : (simList.length > 12 ? 2 : 1)));
    simList.forEach((d, i) => {
      const x = xOf(i), y = yOf(d.dev_active), isSel = d.q === appState.selectedQ;
      if (isSel) html += `<line x1="${x}" y1="${padT}" x2="${x}" y2="${padT + plotH}" stroke="${C.INK}" stroke-width="1" stroke-dasharray="3,3" />`;
      html += `<rect x="${x - bW/2}" y="${Math.min(y, y0)}" width="${bW}" height="${Math.max(2, Math.abs(y - y0))}" fill="${d.plaus_col}" opacity="${isSel ? 1 : 0.85}" rx="1" style="cursor:pointer" onclick="selectSharedQuarter('${d.q}')" onmouseenter="p2ShowTip(event,'${d.q}')" onmouseleave="p2HideTip()" />`;
      if (i % stepLbl === 0 || i === simList.length - 1) {
        if (i === simList.length - 1 && (i % stepLbl !== 0) && (simList.length - 1 - Math.floor((simList.length - 1)/stepLbl)*stepLbl) < 2) return;
        html += `<text x="${x}" y="${H - 8}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9.5" text-anchor="middle">${d.q}</text>`;
      }
    });
    svg.innerHTML = html;
    return;
  }

  let vals = [];
  simList.forEach(d => {
    if (appState.p2ActiveSeries.bps) vals.push(d.pdb);
    if (appState.p2ActiveSeries.active_model) vals.push(d.active_val);
    if (appState.p2ActiveSeries.band) vals.push(d.active_val - d.band_q, d.active_val + d.band_q);
    if (appState.p2ActiveSeries.alt_model && d.alt_val !== null) vals.push(d.alt_val);
    if (appState.p2ActiveSeries.pca_model) vals.push(d.pca_val);
    if (appState.p2ActiveSeries.core5) vals.push(d.pdb_5comp_bps);
  });
  if (!vals.length) vals = [4.0, 6.0];
  const { minY, maxY, ticks, step } = makeCleanTicks(Math.min(...vals) - 0.15, Math.max(...vals) + 0.15, 6);
  const yOf = v => padT + plotH - ((v - minY) / (maxY - minY)) * plotH;

  let html = '';
  ticks.forEach(v => {
    const y = yOf(v);
    html += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="${C.BORDER}" stroke-dasharray="${v===0?'none':'2,2'}" />`;
    html += `<text x="${padL - 8}" y="${y + 3.5}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="10" text-anchor="end">${v.toFixed(step < 1 ? 1 : 0)}%</text>`;
  });

  // Garis batas Kalibrasi vs Audit Out-of-Sample sesuai mode aktif (Komponen: 2023 Q3 | Pra-Rilis N=47: 2025 Q1)
  const oosStartQ = appState.p2EvalMode === 'audit' ? '2023 Q3' : '2025 Q1';
  const oosIdx = simList.findIndex(d => d.q === oosStartQ);
  if (oosIdx > 0) {
    const bx = (xOf(oosIdx - 1) + xOf(oosIdx)) / 2;
    html += `<line x1="${bx}" y1="${padT}" x2="${bx}" y2="${padT + plotH}" stroke="${C.MUTED}" stroke-width="1" stroke-dasharray="2,3" opacity="0.65" />`;
    if (W >= 520) {
      const nearRight = bx > (W - padR - 88);
      html += `<text x="${nearRight ? bx - 6 : bx + 6}" y="${padT + 11}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9" text-anchor="${nearRight ? 'end' : 'start'}">${nearRight ? '&#8592; Kalibrasi | OOS' : 'Audit OOS &#8594;'}</text>`;
    }
  }

  if (appState.p2ActiveSeries.band && simList.length > 1) {
    const upperPts = simList.map((d, i) => [xOf(i), yOf(d.active_val + d.band_q)]);
    const lowerPts = simList.map((d, i) => [xOf(i), yOf(d.active_val - d.band_q)]);
    html += `<path d="${toSmoothBandPath(upperPts, lowerPts)}" fill="${C.TEAL}" opacity="0.11" />`;
    html += `<path fill="none" stroke="${C.TEAL}" stroke-width="0.9" stroke-dasharray="2,3" opacity="0.55" d="${toSmoothPath(upperPts)}" />`;
    html += `<path fill="none" stroke="${C.TEAL}" stroke-width="0.9" stroke-dasharray="2,3" opacity="0.55" d="${toSmoothPath(lowerPts)}" />`;
  }

  const selIdx = simList.findIndex(d => d.q === appState.selectedQ);
  if (selIdx >= 0) {
    const sx = xOf(selIdx);
    html += `<line x1="${sx}" y1="${padT}" x2="${sx}" y2="${padT + plotH}" stroke="${C.INK}" stroke-width="1" stroke-dasharray="3,3" />`;
    html += `<rect x="${sx - 28}" y="3" width="56" height="16" rx="1" fill="${C.INK}" />`;
    html += `<text x="${sx}" y="14" fill="${C.CARD}" font-family="JetBrains Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle">${simList[selIdx].q}</text>`;
  }

  if (appState.p2ActiveSeries.core5) {
    const pts5 = simList.map((d, i) => [xOf(i), yOf(d.pdb_5comp_bps)]);
    html += `<path fill="none" stroke="${C.RED}" stroke-width="1.3" stroke-dasharray="3,3" stroke-linecap="round" d="${toSmoothPath(pts5)}" />`;
  }
  if (appState.p2ActiveSeries.pca_model) {
    const ptsPca = simList.map((d, i) => [xOf(i), yOf(d.pca_val)]);
    html += `<path fill="none" stroke="${C.AMBER}" stroke-width="1.4" stroke-dasharray="4,3" stroke-linecap="round" d="${toSmoothPath(ptsPca)}" />`;
  }
  if (appState.p2ActiveSeries.alt_model) {
    const ptsAlt = [];
    simList.forEach((d, i) => { if (d.alt_val !== null) ptsAlt.push([xOf(i), yOf(d.alt_val)]); });
    if (ptsAlt.length > 1) {
      html += `<path fill="none" stroke="${C.INDIGO}" stroke-width="1.5" stroke-dasharray="4,4" stroke-linecap="round" d="${toSmoothPath(ptsAlt)}" />`;
    }
  }
  if (appState.p2ActiveSeries.active_model) {
    const ptsAct = simList.map((d, i) => [xOf(i), yOf(d.active_val)]);
    html += `<path fill="none" stroke="${C.TEAL}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" d="${toSmoothPath(ptsAct)}" />`;
  }
  if (appState.p2ActiveSeries.bps) {
    const ptsBps = simList.map((d, i) => [xOf(i), yOf(d.pdb)]);
    html += `<path fill="none" stroke="${C.INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="${toSmoothPath(ptsBps)}" />`;
  }

  const stepLbl = W < 380
    ? (simList.length > 40 ? 14 : (simList.length > 24 ? 8 : (simList.length > 14 ? 6 : 4)))
    : (W < 460
      ? (simList.length > 40 ? 12 : (simList.length > 24 ? 8 : (simList.length > 16 ? 5 : 3)))
      : (simList.length > 44 ? 8 : (simList.length > 24 ? 4 : (simList.length > 12 ? 2 : 1))));
  const minEndGap = W < 380 ? 3 : 2;
  const colHitW = simList.length > 1 ? plotW / (simList.length - 1) : 28;
  simList.forEach((d, i) => {
    const x = xOf(i), isSel = d.q === appState.selectedQ;
    if (appState.p2ActiveSeries.active_model) {
      html += `<circle cx="${x}" cy="${yOf(d.active_val)}" r="${isSel ? 4.4 : 2.5}" fill="${isSel ? C.CARD : C.TEAL}" stroke="${C.TEAL}" stroke-width="${isSel ? 2 : 1}" />`;
    }
    if (appState.p2ActiveSeries.bps) {
      if (d.is_upside_out) {
        html += `<rect x="${x - 4.5}" y="${yOf(d.pdb) - 4.5}" width="9" height="9" fill="${C.RED}" stroke="${C.CARD}" stroke-width="1.5" />`;
      } else {
        html += `<circle cx="${x}" cy="${yOf(d.pdb)}" r="${isSel ? 4.2 : 2.4}" fill="${isSel ? C.CARD : C.INK}" stroke="${C.INK}" stroke-width="${isSel ? 2 : 1}" />`;
      }
    }
    html += `<rect x="${x - colHitW/2}" y="${padT}" width="${colHitW}" height="${plotH}" fill="transparent" style="cursor:pointer" onclick="selectSharedQuarter('${d.q}')" onmouseenter="p2ShowTip(event,'${d.q}')" onmouseleave="p2HideTip()" />`;
    if (i % stepLbl === 0 || i === simList.length - 1) {
      if (i === simList.length - 1 && (i % stepLbl !== 0) && (simList.length - 1 - Math.floor((simList.length - 1)/stepLbl)*stepLbl) < minEndGap) return;
      html += `<text x="${x}" y="${H - 8}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="${W < 380 ? 8.8 : 9.5}" text-anchor="middle">${d.q}</text>`;
    }
  });
  svg.innerHTML = html;
}

function p2ShowTip(evt, q) {
  const d = DATA.find(r => r.q === q);
  if (!d) return;
  const sim = p2ComputeBridgeRow(d);
  const tip = document.getElementById('p2-tooltip');
  const box = document.getElementById('p2-line-box').getBoundingClientRect();
  tip.innerHTML = `
    <div class="tooltip-head"><span>${d.q}</span><span style="color:${sim.plaus_col}">${sim.plaus_short}</span></div>
    <div class="tooltip-row"><span>PDB Resmi BPS</span><strong class="mono">${d.pdb.toFixed(2)}%</strong></div>
    <div class="tooltip-row"><span>Perkiraan Data Penuh</span><strong class="mono" style="color:${C.TEAL}">${d.year >= 2017 ? sim.audit_sim.toFixed(2) + '%' : 'Mulai 2017 Q1'}</strong></div>
    <div class="tooltip-row"><span>Perkiraan Pra-Rilis</span><strong class="mono" style="color:${C.INDIGO}">${sim.nowcast_sim.toFixed(2)}%</strong></div>
    <div class="tooltip-row"><span>Selisih (±${sim.band_q.toFixed(2)})</span><strong class="mono" style="color:${sim.plaus_col}">${sim.dev_active >= 0 ? '+' : ''}${sim.dev_active.toFixed(2)} poin</strong></div>
    <div style="margin-top:5px;padding-top:5px;border-top:1px solid var(--d-border);font-size:11px;color:var(--d-muted);">
      Konsumsi RT: BPS ${d.pkrt.toFixed(2)}% vs Mod <strong class="mono" style="color:var(--p-ink)">${sim.pkrt_sim.toFixed(2)}%</strong><br>
      Bangunan: BPS ${d.pmtb_bangunan.toFixed(1)}% vs Mod <strong class="mono" style="color:var(--p-ink)">${sim.bgn_sim.toFixed(1)}%</strong><br>
      Mesin: BPS ${d.pmtb_nonbangunan.toFixed(1)}% vs Mod <strong class="mono" style="color:var(--p-ink)">${sim.non_sim.toFixed(1)}%</strong><br>
      Semen ${d.semen_yoy>=0?'+':''}${d.semen_yoy.toFixed(1)}% · Imp.Modal ${d.impor_modal_yoy>=0?'+':''}${d.impor_modal_yoy.toFixed(1)}% · Penyeimb. ${d.disc_wedge_bps>=0?'+':''}${d.disc_wedge_bps.toFixed(2)}
    </div>
  `;
  tip.style.display = 'block';
  let left = evt.clientX - box.left + 14, top = evt.clientY - box.top - 10;
  if (left + 260 > box.width) left = Math.max(6, box.width - 264);
  if (top + 190 > box.height) top = Math.max(6, box.height - 195);
  tip.style.left = Math.max(6, left) + 'px';
  tip.style.top = Math.max(6, top) + 'px';
}
function p2HideTip() { document.getElementById('p2-tooltip').style.display = 'none'; }

function p2RenderCompMatrix() {
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const sim = p2ComputeBridgeRow(row);
  const bAudit = appState.p2BandMode === 'pi95' ? row.pi95_audit : parseFloat(appState.p2BandMode);
  const bNow = appState.p2BandMode === 'pi95' ? row.pi95_nowcast : parseFloat(appState.p2BandMode);
  const rows = [
    { label: 'PDB Total vs Perkiraan Data Penuh', bps: row.pdb, mod: sim.audit_sim, thresh: bAudit, bold: true },
    { label: 'PDB Total vs Perkiraan Sebelum Rilis', bps: row.pdb, mod: sim.nowcast_sim, thresh: bNow, bold: false },
    { label: 'Konsumsi Rumah Tangga (53,2% PDB)', bps: row.pkrt, mod: sim.pkrt_sim, thresh: 0.45, bold: false },
    { label: 'Investasi Bangunan / Konstruksi (73,5%)', bps: row.pmtb_bangunan, mod: sim.bgn_sim, thresh: 1.20, bold: false },
    { label: 'Investasi Mesin & Barang Modal (26,5%)', bps: row.pmtb_nonbangunan, mod: sim.non_sim, thresh: 1.50, bold: false }
  ];

  document.getElementById('p2-comp-matrix').innerHTML = `
    <table class="comp-audit-table">
      <thead>
        <tr>
          <th style="text-align:left;">Komponen</th>
          <th>BPS</th>
          <th>Data Lapangan</th>
          <th>Selisih</th>
          <th style="width:28%;text-align:center;">Arah &amp; Besaran Selisih</th>
        </tr>
      </thead>
      <tbody>
        ${rows.map(r => {
          const gap = r.bps - r.mod;
          const normPct = Math.min(49, (Math.abs(gap) / (r.thresh * 2.2)) * 49);
          const left = gap >= 0 ? 50 : (50 - normPct);
          const col = gap > r.thresh ? C.RED : (gap > r.thresh * 0.6 ? C.AMBER : (gap < -r.thresh ? C.INDIGO : C.TEAL));
          return `
            <tr>
              <td class="text-cell" style="font-weight:${r.bold?600:400};">${r.label}</td>
              <td>${r.bps.toFixed(2)}%</td>
              <td style="font-weight:600;color:${C.TEAL};">${r.mod.toFixed(2)}%</td>
              <td style="font-weight:600;color:${col};">${gap >= 0 ? '+' : ''}${gap.toFixed(2)} pp</td>
              <td>
                <div class="gap-track">
                  <div class="gap-zero"></div>
                  <div class="gap-fill" style="left:${left}%;width:${Math.max(2, normPct)}%;background:${col};"></div>
                </div>
              </td>
            </tr>
          `;
        }).join('')}
      </tbody>
    </table>
  `;
}

function p2GetTableRows() {
  const qStr = (document.getElementById('p2-search')?.value || '').toLowerCase().trim();
  const list = p2GetFiltered().map(d => ({ ...d, ...p2ComputeBridgeRow(d) }))
    .filter(d => !qStr || d.q.toLowerCase().includes(qStr) || d.plaus_dyn.toLowerCase().includes(qStr) || d.isu_kritik.toLowerCase().includes(qStr));
  const { col, asc } = appState.p2Sort;
  list.sort((a, b) => typeof a[col] === 'string' ? (asc ? a[col].localeCompare(b[col]) : b[col].localeCompare(a[col])) : (asc ? a[col] - b[col] : b[col] - a[col]));
  return list;
}

function p2RenderTable() {
  const list = p2GetTableRows();
  const { col, asc } = appState.p2Sort;
  ['q','plaus_dyn','pdb','pdb_forensic_audit','pdb_prerelease_nowcast','pdb_oos_exp_a','dev_active','disc_wedge_bps','pkrt','pmtb_bangunan','pmtb_nonbangunan','semen_yoy','impor_modal_yoy'].forEach(k => {
    const el = document.getElementById('s2-' + k);
    if (el) el.textContent = col === k ? (asc ? '↑' : '↓') : '';
  });
  const rangeLblMap = {
    POST2022: '2022–2026',
    POST2017: '2017–2026',
    EXCOVID_ALL: '2011–2026 Ex-Pandemi',
    ALL: '2011 Q2 – 2026 Q4*',
    FLAGGED: 'Selisih Lebar'
  };
  const rEl = document.getElementById('p2-table-range');
  if (rEl) rEl.textContent = `${rangeLblMap[appState.p2Filter] || '2011–2026'} · ${list.length} Q`;
  document.getElementById('p2-tbody').innerHTML = list.map(d => `
    <tr class="${d.q === appState.selectedQ ? 'selected-row' : ''}" onclick="selectSharedQuarter('${d.q}')">
      <td><strong>${d.q}</strong></td>
      <td class="text-cell"><span class="status-pill" style="color:${d.plaus_col};border-color:${d.plaus_col}">${d.plaus_short} (${d.n_models_flagged}/${d.year >= 2017 ? 4 : 2})</span></td>
      <td style="font-weight:600;">${d.pdb.toFixed(2)}%</td>
      <td style="color:${d.year >= 2017 ? C.TEAL : 'var(--d-muted)'};font-weight:${d.year >= 2017 ? 600 : 400};">${d.year >= 2017 ? d.audit_sim.toFixed(2) + '%' : '—'}</td>
      <td>${d.nowcast_sim.toFixed(2)}%</td>
      <td style="color:var(--d-muted);">${d.pdb_oos_exp_a.toFixed(2)}%</td>
      <td style="color:${d.plaus_col};font-weight:600;">${d.dev_active >= 0 ? '+' : ''}${d.dev_active.toFixed(2)}</td>
      <td style="color:${Math.abs(d.disc_wedge_bps)>0.5?C.RED:C.MUTED};">${d.disc_wedge_bps >= 0 ? '+' : ''}${d.disc_wedge_bps.toFixed(2)}</td>
      <td>${d.pkrt.toFixed(2)}&#8594;<strong>${d.pkrt_sim.toFixed(2)}</strong></td>
      <td>${d.pmtb_bangunan.toFixed(1)}&#8594;<strong>${d.bgn_sim.toFixed(1)}</strong></td>
      <td>${d.pmtb_nonbangunan.toFixed(1)}&#8594;<strong>${d.non_sim.toFixed(1)}</strong></td>
      <td class="${d.semen_yoy < 0 ? 'neg' : ''}">${d.semen_yoy >= 0 ? '+' : ''}${d.semen_yoy.toFixed(1)}%</td>
      <td>${d.impor_modal_yoy >= 0 ? '+' : ''}${d.impor_modal_yoy.toFixed(1)}%</td>
    </tr>
  `).join('');
}

function renderPage2All() {
  p2UpdateKPI(); p2RenderLineChart(); p2RenderCompMatrix(); p2RenderTable();
}

// ============================================================================
// PAGE 3: STRUCTURAL POTENTIAL ATTRIBUTION & DEMOCRATIC GROWTH
// ============================================================================
const P3_CLASS_SLIDERS_META = [
  { key: 'w_mc', label: 'Proporsi Kelas Menengah (% Pop)', min: 12.0, max: 25.0, step: 0.05, unit: '%', meta: '2019: 21,45%' },
  { key: 'w_up', label: 'Proporsi Kelas Atas (% Pop)', min: 0.5, max: 2.5, step: 0.05, unit: '%', meta: '2019: 1,00%' },
  { key: 'g_mc_amc', label: 'Tumbuh Daya Beli MC & AMC', min: 1.5, max: 7.5, step: 0.1, unit: '%', meta: 'Sehat: 5,15%' }
];

const P3_STRUCT_SLIDERS_META = [
  { key: 'icor', label: 'Rasio ICOR Nasional', min: 4.0, max: 7.5, step: 0.1, unit: '', meta: '2019: 5,2' },
  { key: 'informal_pct', label: 'Pekerja Informal Sakernas', min: 50.0, max: 64.0, step: 0.1, unit: '%', meta: '2019: 56,5%' },
  { key: 'fiscal_mult', label: 'Multiplier Belanja Pemerintah', min: 0.40, max: 1.10, step: 0.05, unit: 'x', meta: 'BKF: 0,70x' }
];

function initPage3() {
  document.getElementById('p3-sel-q').innerHTML = DATA.map(d =>
    `<option value="${d.q}" ${d.q === appState.selectedQ ? 'selected' : ''}>${d.q} · MC ${d.w_mc.toFixed(2)}% | Dem ${d.pdb_democratic.toFixed(2)}%</option>`
  ).join('');

  const buildP3 = (arr) => arr.map(s => `
    <div class="slider-item" id="p3-sbox-${s.key}">
      <div class="slider-top">
        <span class="slider-name">${s.label}</span>
        <div class="slider-badges">
          <span class="tag-meta">${s.meta}</span>
          <span class="tag-val" id="p3-val-${s.key}">-</span>
        </div>
      </div>
      <input type="range" id="p3-rng-${s.key}" min="${s.min}" max="${s.max}" step="${s.step}" oninput="p3OnSlider('${s.key}', this.value)">
    </div>
  `).join('');

  document.getElementById('p3-class-sliders').innerHTML = buildP3(P3_CLASS_SLIDERS_META);
  document.getElementById('p3-struct-sliders').innerHTML = buildP3(P3_STRUCT_SLIDERS_META) + `
    <div class="slider-item" style="min-height:42px;flex-direction:row;align-items:center;">
      <span class="slider-name">Keluarkan dorongan front-loading APBN (&gt;4,5% YoY)</span>
      <input type="checkbox" id="p3-chk-fiscal" onchange="p3ToggleFiscalNorm(this.checked)" style="width:16px;height:16px;cursor:pointer;flex-shrink:0;" checked>
    </div>
  `;

  p3SyncFromQuarter(appState.selectedQ);
}

function p3SyncFromQuarter(q) {
  const row = DATA.find(d => d.q === q) || DATA[DATA.length - 1];
  appState.p3Scenario = 'ACTUAL';
  const impliedG = Math.max(2.0, Math.min(7.0, row.pkrt_bridge));
  appState.p3Params = {
    w_mc: row.w_mc,
    w_up: row.w_up,
    g_mc_amc: impliedG,
    icor: row.icor,
    informal_pct: row.informal_pct,
    fiscal_mult: SPARAMS.fiscal_mult_mg,
    include_fiscal_norm: true
  };
  ['ACTUAL','MC_DROP','MC_RESTORE','ICOR_REFORM','NO_FISCAL'].forEach(k => {
    document.getElementById('p3-pre-' + k)?.classList.toggle('active', k === 'ACTUAL');
  });
  document.getElementById('p3-scenario-lbl').textContent = `Aktual Kuartal ${row.q}`;
  p3SyncInputs();
}

function p3SyncInputs() {
  [...P3_CLASS_SLIDERS_META, ...P3_STRUCT_SLIDERS_META].forEach(s => {
    const v = appState.p3Params[s.key];
    const rng = document.getElementById('p3-rng-' + s.key);
    const valEl = document.getElementById('p3-val-' + s.key);
    const boxEl = document.getElementById('p3-sbox-' + s.key);
    if (rng) rng.value = v;
    const dec = s.step < 0.1 ? 2 : 1;
    if (valEl) valEl.textContent = `${v.toFixed(dec)}${s.unit}`;
    if (boxEl) boxEl.classList.toggle('modified', appState.p3Scenario !== 'ACTUAL');
  });
  const chk = document.getElementById('p3-chk-fiscal');
  if (chk) chk.checked = appState.p3Params.include_fiscal_norm;
}

function p3LoadQuarterActual() {
  p3SyncFromQuarter(appState.selectedQ);
  renderPage3All();
}

function p3ApplyScenario(key) {
  if (key === 'ACTUAL') { p3LoadQuarterActual(); return; }
  if (key === 'MC_DROP') {
    selectSharedQuarter('2025 Q2');
    appState.p3Params.g_mc_amc = 3.80;
    document.getElementById('p3-scenario-lbl').textContent = 'Kompresi Daya Beli Kelas Menengah (2025 Q2)';
  } else if (key === 'MC_RESTORE') {
    appState.p3Params.w_mc = 21.45;
    appState.p3Params.w_up = 1.00;
    appState.p3Params.g_mc_amc = 5.25;
    document.getElementById('p3-scenario-lbl').textContent = 'Kontrafaktual: Kelas Menengah Pulih ke 21,45%';
  } else if (key === 'ICOR_REFORM') {
    appState.p3Params.icor = 4.50;
    appState.p3Params.informal_pct = 54.5;
    document.getElementById('p3-scenario-lbl').textContent = 'Kontrafaktual: Reformasi ICOR 4,5 & Formalisasi';
  } else if (key === 'NO_FISCAL') {
    selectSharedQuarter('2026 Q1');
    appState.p3Params.include_fiscal_norm = true;
    document.getElementById('p3-scenario-lbl').textContent = 'Organik Tanpa Front-Loading APBN (2026 Q1)';
  }
  appState.p3Scenario = key;
  ['ACTUAL','MC_DROP','MC_RESTORE','ICOR_REFORM','NO_FISCAL'].forEach(k => {
    document.getElementById('p3-pre-' + k)?.classList.toggle('active', k === key);
  });
  p3SyncInputs();
  renderPage3All();
}

function p3OnSlider(key, val) {
  appState.p3Params[key] = parseFloat(val);
  appState.p3Scenario = 'CUSTOM';
  const meta = [...P3_CLASS_SLIDERS_META, ...P3_STRUCT_SLIDERS_META].find(x => x.key === key);
  const dec = meta.step < 0.1 ? 2 : 1;
  document.getElementById('p3-val-' + key).textContent = `${appState.p3Params[key].toFixed(dec)}${meta.unit}`;
  document.getElementById('p3-sbox-' + key)?.classList.add('modified');
  ['ACTUAL','MC_DROP','MC_RESTORE','ICOR_REFORM','NO_FISCAL'].forEach(k => document.getElementById('p3-pre-' + k)?.classList.remove('active'));
  document.getElementById('p3-scenario-lbl').textContent = `Simulasi Kustom (${appState.selectedQ})`;
  renderPage3All();
}

function p3ToggleFiscalNorm(checked) {
  appState.p3Params.include_fiscal_norm = checked;
  renderPage3All();
}

function p3ComputeDecomposition(row) {
  const p = appState.p3Params;
  const rem = Math.max(10.0, 100.0 - p.w_mc - p.w_up);
  const baseRem = row.w_pv + row.w_amc;
  const pvRatio = baseRem > 0 ? (row.w_pv / baseRem) : 0.40;
  const w_pv = rem * pvRatio;
  const w_amc = rem * (1.0 - pvRatio);
  const wVec = [w_pv / 100.0, w_amc / 100.0, p.w_mc / 100.0, p.w_up / 100.0];

  const cRel = SPARAMS.c_rel_norm;
  const mpc = SPARAMS.mpc_class;
  const consIdx = wVec[0]*cRel[0] + wVec[1]*cRel[1] + wVec[2]*cRel[2] + wVec[3]*cRel[3];
  const sVec = wVec.map((w, i) => (w * cRel[i]) / consIdx * 100.0);

  const yrs = row.year >= 2020 ? Math.max(1.5, (row.year - 2019) + (row.quarter - 2)*0.25) : 1.5;
  const shiftPkrt = row.year >= 2020 ? (((consIdx - 1.0) * 100.0) / yrs) : 0.0;
  const shiftPdb = NAW.s_c * shiftPkrt;

  const baseImpG = Math.max(2.0, Math.min(7.0, row.pkrt_bridge));
  const avgMpc = (sVec[0]*mpc[0] + sVec[1]*mpc[1] + sVec[2]*mpc[2] + sVec[3]*mpc[3]) / 100.0;
  const mcAmcShare = (sVec[1] + sVec[2]) / 100.0;
  const mcAmcMpc = (sVec[1]*mpc[1] + sVec[2]*mpc[2]) / Math.max(1e-6, sVec[1] + sVec[2]);
  const withinPkrt = mcAmcShare * (mcAmcMpc / avgMpc) * (p.g_mc_amc - baseImpG);
  const withinPdb = NAW.s_c * withinPkrt;

  const icorPdb = SPARAMS.domestic_io_inv * SPARAMS.inv_gdp_share * ((1.0 / p.icor) - (1.0 / SPARAMS.icor_benchmark)) * 0.55;
  const infDiff = p.informal_pct - SPARAMS.informal_benchmark;
  const infHorizon = row.year >= 2020 ? Math.max(1.5, yrs * 0.55) : 2.0;
  const infPdb = -SPARAMS.labor_share_alpha * (1.0 - SPARAMS.informal_wage_rel) * (infDiff / infHorizon);

  const potentialBase = SPARAMS.potential_2019_base;
  const potentialCurrent = potentialBase + shiftPdb + withinPdb + icorPdb + infPdb;

  const sG = NAW.s_g_q[String(row.quarter)] || 0.074;
  const pkpExcess = Math.max(0.0, row.pkp - SPARAMS.pkp_normal_growth);
  const fiscalBoost = p.fiscal_mult * sG * pkpExcess;

  const actualPot = potentialBase + row.class_shift_pdb + row.icor_drag_pdb + row.informal_drag_pdb;
  const policyDelta = potentialCurrent - actualPot;
  const baseMacroMod = row.year >= 2017 ? row.pdb_forensic_audit : row.pdb_prerelease_nowcast;
  const organicSim = (p.include_fiscal_norm ? (baseMacroMod - fiscalBoost) : baseMacroMod) + policyDelta;

  const mcSqueeze = Math.max(0.0, 21.45 - p.w_mc) * 0.14;
  const baseC = (row.year >= 2017 ? row.pkrt_bridge : row.pkrt) + withinPkrt;
  const gRaw = [baseC - 0.35*mcSqueeze, baseC - 0.45*mcSqueeze, baseC - 0.55*mcSqueeze, baseC + 0.95*mcSqueeze];
  const plutoC = (sVec[0]*gRaw[0] + sVec[1]*gRaw[1] + sVec[2]*gRaw[2] + sVec[3]*gRaw[3]) / 100.0;
  const gCal = gRaw.map(g => g + (baseC - plutoC));
  const pkrtDem = wVec[0]*gCal[0] + wVec[1]*gCal[1] + wVec[2]*gCal[2] + wVec[3]*gCal[3];
  const pdbDem = NAW.s_c * pkrtDem + (1.0 - NAW.s_c) * organicSim;

  const popMillionDiff2019 = ((p.w_mc - 21.45) / 100.0) * 281.6;

  return {
    wPct: [w_pv, w_amc, p.w_mc, p.w_up],
    sPct: sVec,
    avgMpc,
    popMillionDiff2019,
    potentialBase,
    potentialCurrent,
    shiftPdb,
    withinPdb,
    icorPdb,
    infPdb,
    fiscalBoost,
    organicSim,
    pkrtDem,
    pdbDem
  };
}

function p3UpdateKPI() {
  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const dec = p3ComputeDecomposition(row);

  document.getElementById('p3-kpi-pot').textContent = `${dec.potentialCurrent.toFixed(2)}%`;
  const potGap = dec.potentialCurrent - dec.potentialBase;
  document.getElementById('p3-kpi-pot-sub').textContent = `${potGap >= 0 ? '+' : ''}${potGap.toFixed(2)} pp vs potensi 2019 (${dec.potentialBase.toFixed(2)}%)`;

  document.getElementById('p3-kpi-mc').textContent = `Pop ${dec.wPct[2].toFixed(2)}% · Kons ${dec.sPct[2].toFixed(1)}%`;
  const mDiff = dec.popMillionDiff2019;
  document.getElementById('p3-kpi-mc-sub').textContent = `${mDiff >= 0 ? '+' : ''}${mDiff.toFixed(2)} jt jiwa vs proporsi 2019`;

  const totDrag = dec.shiftPdb + dec.withinPdb + dec.icorPdb + dec.infPdb;
  const dragEl = document.getElementById('p3-kpi-drag');
  dragEl.textContent = `${totDrag >= 0 ? '+' : ''}${totDrag.toFixed(2)} pp/thn`;
  dragEl.style.color = totDrag < -0.2 ? C.RED : C.TEAL;
  document.getElementById('p3-kpi-drag-sub').textContent = `Kelas ${dec.shiftPdb.toFixed(2)} · ICOR ${dec.icorPdb.toFixed(2)} · Inf ${dec.infPdb.toFixed(2)}`;

  document.getElementById('p3-kpi-org').textContent = `${dec.organicSim.toFixed(2)}%`;
  document.getElementById('p3-kpi-org-sub').textContent = `Dorongan APBN >4,5%: +${dec.fiscalBoost.toFixed(2)} pp`;

  const demEl = document.getElementById('p3-kpi-dem');
  demEl.textContent = `${dec.pdbDem.toFixed(2)}%`;
  demEl.style.color = C.TEAL;
  const gapHeadline = dec.pdbDem - row.pdb;
  document.getElementById('p3-kpi-dem-sub').textContent = `PK-RT Pop ${dec.pkrtDem.toFixed(2)}% (${gapHeadline.toFixed(2)} pp vs BPS)`;

  document.getElementById('p3-chart-q').textContent = row.q;
  const susBadge = row.susenas_prov.includes('observed') ? 'Survei Asli Susenas Maret' : 'Interpolasi Antar-Survei Susenas';
  const sakBadge = row.sakernas_prov.includes('observed') ? 'Survei Asli Sakernas Feb/Agu' : 'Interpolasi Antar-Survei Sakernas';
  document.getElementById('p3-prov-subtitle').textContent = `Provenans ${row.q}: ${susBadge} · ${sakBadge}`;

  document.getElementById('p3-pop-summary').innerHTML = `
    <div class="decomp-row">
      <span>Populasi:</span>
      <span class="mono">Rentan ${dec.wPct[0].toFixed(1)}% · AMC ${dec.wPct[1].toFixed(1)}% · <strong>MC ${dec.wPct[2].toFixed(2)}%</strong> · Atas ${dec.wPct[3].toFixed(2)}%</span>
    </div>
    <div class="decomp-row">
      <span>MPC Tertimbang vs PK-RT Demokratis:</span>
      <strong class="mono" style="color:var(--d-teal);">MPC ${dec.avgMpc.toFixed(3)} · PK-RT ${dec.pkrtDem.toFixed(2)}%</strong>
    </div>
  `;
}

function p3RenderClassChart() {
  const svg = document.getElementById('p3-class-svg');
  const box = document.getElementById('p3-class-box');
  const W = box.clientWidth > 32 ? box.clientWidth - 16 : 680;
  const H = box.clientHeight > 32 ? box.clientHeight - 16 : 232;
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);

  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const dec = p3ComputeDecomposition(row);
  const classes = [
    { name: 'Rentan', full: 'Miskin & Rentan', s19: SPARAMS.s_cons_2019[0], wSim: dec.wPct[0], sSim: dec.sPct[0], mpc: 0.92, col: C.INK2 },
    { name: 'AMC', full: 'Menuju Menengah', s19: SPARAMS.s_cons_2019[1], wSim: dec.wPct[1], sSim: dec.sPct[1], mpc: 0.81, col: C.INDIGO },
    { name: 'Menengah', full: 'Kelas Menengah', s19: SPARAMS.s_cons_2019[2], wSim: dec.wPct[2], sSim: dec.sPct[2], mpc: 0.68, col: C.RED },
    { name: 'Atas', full: 'Kelas Atas', s19: SPARAMS.s_cons_2019[3], wSim: dec.wPct[3], sSim: dec.sPct[3], mpc: 0.34, col: C.TEAL }
  ];

  const padL = 42, padR = 16, padT = 26, padB = 42;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const maxV = 60;
  const yOf = v => padT + plotH - (v / maxV) * plotH;
  const y0 = yOf(0);

  let html = '';
  [0, 15, 30, 45, 60].forEach(v => {
    const y = yOf(v);
    html += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="${C.BORDER}" stroke-dasharray="2,2" />`;
    html += `<text x="${padL - 8}" y="${y + 3.5}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9.5" text-anchor="end">${v}%</text>`;
  });
  if (W >= 460) {
    html += `<text x="${W - padR}" y="13" fill="${C.MUTED}" font-size="10" text-anchor="end">Kiri: Populasi · Tengah: Konsumsi 2019 · Kanan: Konsumsi Aktif</text>`;
  }

  const gW = plotW / classes.length, bW = Math.min(22, gW * 0.22);
  classes.forEach((c) => {
    const idx = classes.indexOf(c);
    const cx = padL + idx * gW + gW / 2;
    const bars = [
      { val: c.wSim, fill: C.SUBTLE, stroke: C.MUTED, dx: -bW * 1.5 - 3, tag: 'Pop' },
      { val: c.s19,  fill: C.CARD,   stroke: C.INK2,  dx: -bW * 0.5, tag: 'S19' },
      { val: c.sSim, fill: c.col,    stroke: c.col,   dx: bW * 0.5 + 3, tag: 'Sim' }
    ];
    bars.forEach(b => {
      const y = yOf(b.val);
      html += `<rect x="${cx + b.dx}" y="${y}" width="${bW}" height="${Math.max(2, y0 - y)}" fill="${b.fill}" stroke="${b.stroke}" stroke-width="1" />`;
      if (W >= 420 || b.tag === 'Sim') {
        html += `<text x="${cx + b.dx + bW/2}" y="${y - 4}" fill="${b.tag==='Sim'?c.col:C.MUTED}" font-family="JetBrains Mono, monospace" font-size="8.5" font-weight="600" text-anchor="middle">${b.val.toFixed(1)}</text>`;
      }
    });
    const lbl = W < 480 ? c.name : c.full;
    html += `<text x="${cx}" y="${H - 20}" fill="${C.INK}" font-size="10.5" font-weight="600" text-anchor="middle">${lbl}</text>`;
    html += `<text x="${cx}" y="${H - 7}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9" text-anchor="middle">MPC ${c.mpc.toFixed(2)}</text>`;
  });
  svg.innerHTML = html;
}

function p3RenderWaterfallChart() {
  const svg = document.getElementById('p3-water-svg');
  const box = document.getElementById('p3-water-box');
  const W = box.clientWidth > 32 ? box.clientWidth - 16 : 680;
  const H = box.clientHeight > 32 ? box.clientHeight - 16 : 260;
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);

  const row = DATA.find(d => d.q === appState.selectedQ) || DATA[DATA.length - 1];
  const dec = p3ComputeDecomposition(row);

  const steps = [
    { label: 'Potensi 19', short: 'Pot.19', xs: 'P.19', val: dec.potentialBase, type: 'total', col: C.INK2 },
    { label: 'Kelas', short: 'Kelas', xs: 'Kls', val: dec.shiftPdb, type: 'delta' },
    { label: 'MPC', short: 'MPC', xs: 'MPC', val: dec.withinPdb, type: 'delta' },
    { label: 'ICOR', short: 'ICOR', xs: 'ICOR', val: dec.icorPdb, type: 'delta' },
    { label: 'Informal', short: 'Inform.', xs: 'Inf.', val: dec.infPdb, type: 'delta' },
    { label: 'Potensi Kini', short: 'Pot.Kini', xs: 'Kini', val: dec.potentialCurrent, type: 'total', col: C.INK },
    { label: 'Organik', short: 'Organik', xs: 'Org.', val: dec.organicSim, type: 'compare', col: C.TEAL },
    { label: 'Demokratis', short: 'Demokr.', xs: 'Dem.', val: dec.pdbDem, type: 'compare', col: C.INDIGO },
    { label: 'Klaim BPS', short: 'BPS', xs: 'BPS', val: row.pdb, type: 'compare', col: C.RED }
  ];

  let running = 0;
  const plotted = steps.map(s => {
    if (s.type === 'total') {
      running = s.val;
      return { ...s, start: 0, end: s.val };
    }
    if (s.type === 'compare') {
      return { ...s, start: 0, end: s.val };
    }
    const st = running;
    running += s.val;
    return { ...s, start: st, end: running, col: s.val >= 0 ? C.TEAL : C.RED };
  });

  const padL = 42, padR = 16, padT = 24, padB = 30;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  let vals = [0, 6.0]; plotted.forEach(p => { vals.push(p.start, p.end); });
  const { minY, maxY, ticks } = makeCleanTicks(Math.min(0, ...vals), Math.max(...vals) + 0.3, 5);
  const yOf = v => padT + plotH - ((v - minY) / (maxY - minY)) * plotH;

  let html = '';
  ticks.forEach(v => {
    const y = yOf(v);
    html += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="${C.BORDER}" stroke-dasharray="2,2" />`;
    html += `<text x="${padL - 8}" y="${y + 3.5}" fill="${C.MUTED}" font-family="JetBrains Mono, monospace" font-size="9.5" text-anchor="end">${v.toFixed(1)}%</text>`;
  });

  const gW = plotW / plotted.length, bW = Math.min(32, gW * 0.58);
  plotted.forEach((p, idx) => {
    const cx = padL + idx * gW + gW / 2;
    const yA = yOf(p.start), yB = yOf(p.end);
    const top = Math.min(yA, yB), h = Math.max(2.5, Math.abs(yB - yA));
    html += `<rect x="${cx - bW/2}" y="${top}" width="${bW}" height="${h}" fill="${p.col}" opacity="${p.type==='delta'?0.9:0.92}" />`;
    if (idx < 5) {
      const nextX = padL + (idx + 1) * gW + gW / 2;
      html += `<line x1="${cx + bW/2}" y1="${yOf(p.end)}" x2="${nextX - bW/2}" y2="${yOf(p.end)}" stroke="${C.MUTED}" stroke-width="0.9" stroke-dasharray="2,2" />`;
    }
    if (idx === 5) {
      const sepX = cx + gW / 2;
      html += `<line x1="${sepX}" y1="${padT}" x2="${sepX}" y2="${padT + plotH}" stroke="${C.INK}" stroke-width="1" stroke-dasharray="3,3" opacity="0.4" />`;
    }
    const txt = p.type !== 'delta' ? `${p.val.toFixed(2)}` : `${p.val >= 0 ? '+' : ''}${p.val.toFixed(2)}`;
    const lblY = (p.type === 'delta' && p.val < 0) ? (Math.max(yA, yB) + 11) : (top - 5);
    const xLbl = W < 380 ? p.xs : (W < 540 ? p.short : p.label);
    html += `<text x="${cx}" y="${lblY}" fill="${p.col}" font-family="JetBrains Mono, monospace" font-size="${W < 420 ? 7.6 : 8.5}" font-weight="600" text-anchor="middle">${txt}</text>`;
    html += `<text x="${cx}" y="${H - 7}" fill="${C.MUTED}" font-size="${W < 380 ? 7.8 : (W < 460 ? 8.2 : 9.3)}" font-weight="500" text-anchor="middle">${xLbl}</text>`;
  });
  svg.innerHTML = html;
}

function renderPage3All() {
  p3UpdateKPI(); p3RenderClassChart(); p3RenderWaterfallChart();
}

// ============================================================================
// SORTING & CSV EXPORT
// ============================================================================
function sortTable(page, col) {
  const st = page === 1 ? appState.p1Sort : appState.p2Sort;
  if (st.col === col) st.asc = !st.asc;
  else { st.col = col; st.asc = true; }
  if (page === 1) p1RenderTable();
  else p2RenderTable();
}

function exportTableCSV(page) {
  const rows = page === 1 ? p1GetTableRows() : p2GetTableRows();
  if (!rows.length) return;
  const headers = page === 1
    ? ['q','status','pdb','pdb_5comp_bps','disc_wedge_bps','pkrt','pmtb','pmtb_bangunan','pmtb_nonbangunan','pkp','ekspor','impor','inflasi','bi_rate']
    : ['q','plaus_dyn','n_models_flagged','pdb','audit_sim','nowcast_sim','pdb_oos_exp_a','dev_active','disc_wedge_bps','pkrt','pkrt_sim','pmtb_bangunan','bgn_sim','pmtb_nonbangunan','non_sim','semen_yoy','impor_modal_yoy','pmi','w_mc','icor','pdb_democratic'];
  const csv = [
    headers.join(','),
    ...rows.map(r => headers.map(h => JSON.stringify(r[h] ?? '')).join(','))
  ].join('\\n');
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = page === 1 ? 'rekonsiliasi_pdb_dan_diskrepansi_bps_2011_2026.csv' : 'perbandingan_dual_mode_pdb_2011_2026.csv';
  a.click();
  URL.revokeObjectURL(url);
}

// INIT
detectEmbedMode();
try {
  const params = new URLSearchParams(window.location.search);
  const qTheme = params.get('theme');
  const saved = localStorage.getItem('id_macro_v6_swiss_theme');
  if (qTheme === 'dark' || qTheme === 'light') setTheme(qTheme);
  else if (saved === 'dark' || saved === 'light') setTheme(saved);
  else setTheme('light');
} catch (e) { setTheme('light'); }

initPage1();
initPage2();
initPage3();

(function applyInitialRoute() {
  try {
    const params = new URLSearchParams(window.location.search);
    const pParam = parseInt(params.get('page') || '', 10);
    const hMatch = (window.location.hash || '').match(/^#0?([0123])$/);
    const qParam = params.get('q');
    if (qParam && DATA.some(d => d.q === qParam)) {
      selectSharedQuarter(qParam);
    }
    if ([0, 1, 2, 3].includes(pParam)) {
      switchPage(pParam, false);
      return;
    }
    if (hMatch) {
      switchPage(parseInt(hMatch[1], 10), false);
      return;
    }
  } catch (e) {}
  renderActivePage();
})();

window.addEventListener('resize', () => renderActivePage());
if (typeof ResizeObserver !== 'undefined') {
  const ro = new ResizeObserver(() => broadcastIframeHeight());
  ro.observe(document.getElementById('id-macro-root'));
}
window.addEventListener('load', () => setTimeout(broadcastIframeHeight, 120));
</script>
</body>
</html>"""
    return html_template.replace("__BUNDLE_JSON__", bundle_json)


def build_wordpress_plugin_package(html_content: str) -> Path:
    """
    Membangun paket plugin WordPress mandiri sesuai standar `iiijul-deploy-portfolio`:
    - `wp-plugin/ekonomibeda-audit-dashboard/ekonomibeda-audit-dashboard.php`
    - `wp-plugin/ekonomibeda-audit-dashboard/assets/index.html`
    - `wp-plugin/ekonomibeda-audit-dashboard.zip`
    - `wp-plugin/PORTFOLIO_IIIJUL_ID_SNIPPETS.md`
    """
    wp_root = BASE_DIR / "wp-plugin"
    plug_dir = wp_root / "ekonomibeda-audit-dashboard"
    assets_dir = plug_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    (assets_dir / "index.html").write_text(html_content, encoding="utf-8")

    php_code = f"""<?php
/**
 * Plugin Name: Membaca Angka Pertumbuhan Ekonomi Indonesia (iiijul.id)
 * Description: Dashboard interaktif untuk membandingkan angka pertumbuhan PDB Indonesia (2011-2026) dengan data lapangan dan survei rumah tangga. Gunakan shortcode [ekonomibeda_audit_dashboard].
 * Version: {PLUGIN_VERSION}
 * Author: Julianda Rosyadi
 * Author URI: https://iiijul.id
 * License: MIT
 */

if ( ! defined( 'ABSPATH' ) ) {{
    exit;
}}

function iiijul_ekonomibeda_dashboard_shortcode( $atts ) {{
    $ver = '{PLUGIN_VERSION}';
    $asset_url = plugin_dir_url( __FILE__ ) . 'assets/index.html?v=' . rawurlencode( $ver );

    ob_start();
    ?>
    <div class="ekonomibeda-dashboard-shell" style="width:100%;max-width:1360px;margin:0 auto;">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:12px;">
        <span class="mobile-landscape-hint" style="display:none;font-family:'Plus Jakarta Sans',sans-serif;font-size:0.78rem;color:#686863;">Geser tabel ke samping atau putar layar untuk tampilan penuh.</span>
        <a class="portfolio-fullscreen-btn" href="<?php echo esc_url( $asset_url ); ?>" target="_blank" rel="noopener" style="margin-left:auto;font-family:'Plus Jakarta Sans',sans-serif;font-size:0.85rem;font-weight:600;color:#C41E14;text-decoration:none;border-bottom:1px solid #C41E14;padding-bottom:2px;">Buka layar penuh &#8599;</a>
      </div>
      <iframe
        id="ekonomibeda-audit-iframe"
        src="<?php echo esc_url( $asset_url ); ?>"
        title="Audit Forensik & Dual-Mode Nowcasting Pertumbuhan Ekonomi Indonesia (2017-2026)"
        style="width:100%;min-height:920px;height:1560px;border:1px solid rgba(17,17,17,0.12);background:#F7F7F5;display:block;"
        loading="lazy"
      ></iframe>
    </div>
    <script>
      (function () {{
        var iframe = document.getElementById("ekonomibeda-audit-iframe");
        if (!iframe) return;
        window.addEventListener("message", function (e) {{
          if (e.origin !== window.location.origin) return;
          if (e.data && (e.data.type === "ekonomibeda-audit-height" || e.data.type === "iiijul-iframe-height") && e.data.height > 360) {{
            iframe.style.height = (Math.ceil(e.data.height) + 16) + "px";
          }}
        }});
      }})();
    </script>
    <?php
    return ob_get_clean();
}}
add_shortcode( 'ekonomibeda_audit_dashboard', 'iiijul_ekonomibeda_dashboard_shortcode' );
"""
    (plug_dir / "ekonomibeda-audit-dashboard.php").write_text(php_code, encoding="utf-8")

    zip_path = wp_root / "ekonomibeda-audit-dashboard.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(plug_dir / "ekonomibeda-audit-dashboard.php", "ekonomibeda-audit-dashboard/ekonomibeda-audit-dashboard.php")
        zf.write(assets_dir / "index.html", "ekonomibeda-audit-dashboard/assets/index.html")

    snippets_md = f"""# Panduan & Blok Siap Pakai Deployment ke `iiijul.id` (`wpcom_site: 68432455`)

Paket plugin WordPress telah dibundel di `wp-plugin/ekonomibeda-audit-dashboard.zip` (v{PLUGIN_VERSION}), selaras penuh dengan desain Swiss International Typographic `iiijul.id` (*in litera, in cortice*) dan alur kerja `iiijul-deploy-portfolio`.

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
<!-- wp:group {{"style":{{"border":{{"bottom":{{"color":"rgba(17,17,17,0.12)","style":"solid","width":"1px"}}}},"spacing":{{"margin":{{"top":"0","bottom":"24px"}},"padding":{{"top":"24px","bottom":"24px"}}}}}},"layout":{{"type":"flow"}}}} -->
<div class="wp-block-group" style="border-bottom-color:rgba(17,17,17,0.12);border-bottom-style:solid;border-bottom-width:1px;margin-top:0;margin-bottom:24px;padding-top:24px;padding-bottom:24px">
<!-- wp:paragraph {{"className":"swiss-section-label","style":{{"spacing":{{"margin":{{"bottom":"8px"}}}}}}}} -->
<p class="swiss-section-label" style="margin-bottom:8px">04 · Ekonomi &amp; Ekonometrika</p>
<!-- /wp:paragraph -->

<!-- wp:heading {{"style":{{"spacing":{{"margin":{{"top":"0","bottom":"12px"}}}}}}}} -->
<h2 class="wp-block-heading" style="margin-top:0;margin-bottom:12px"><a href="https://iiijul.id/audit-pertumbuhan-ekonomi/">Audit Forensik &amp; Dual-Mode Nowcasting PDB Indonesia (2017–2026)</a></h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Observatorium ekonometrika interaktif bebas bias prior (<em>Centered LOOCV Ridge</em> &amp; <em>Dynamic Factor PCA</em>) untuk menguji plausibilitas rilis pertumbuhan ekonomi kuartalan BPS terhadap indikator fisik sektoral, mengurai perataan Diskrepansi Statistik (<em>r = −0,98</em>), membedah investasi bangunan vs mesin/impor barang modal, serta membandingkan pertumbuhan PDB berbobot Rupiah dengan pertumbuhan demokratis rumah tangga Susenas.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {{"style":{{"spacing":{{"margin":{{"top":"16px","bottom":"0"}}}}}}}} -->
<p style="margin-top:16px;margin-bottom:0"><strong><a href="https://iiijul.id/audit-pertumbuhan-ekonomi/">Buka observatorium interaktif →</a></strong> &nbsp;·&nbsp; <a href="https://iiijul.id/wp-content/plugins/ekonomibeda-audit-dashboard/assets/index.html?v={PLUGIN_VERSION}" target="_blank" rel="noopener">Mode layar penuh ↗</a></p>
<!-- /wp:paragraph -->
</div>
<!-- /wp:group -->
```

## 3. Sinkronisasi Navigasi `HALAMAN` (Nav ID `973`)
Tambahkan tautan submenu di bawah dropdown `Portfolio ⌄` menuju `https://iiijul.id/audit-pertumbuhan-ekonomi/` dengan label `Audit Forensik PDB Indonesia`.
"""
    (wp_root / "PORTFOLIO_IIIJUL_ID_SNIPPETS.md").write_text(snippets_md, encoding="utf-8")
    return zip_path


def build_clean_notebook(bundle: dict) -> dict:
    m = bundle["metrics"]
    md_intro = f"""## Observatorium Forensik Ekonometrika & Dual-Mode Nowcasting Pertumbuhan Ekonomi Indonesia (2017 – 2026)

Notebook ini menjalankan pipeline modular bebas bias *prior* (*zero regression theater*), bebas *double-counting* struktural, dan menghasilkan dashboard bergaya **Swiss International Typographic** yang siap dideploy ke **iiijul.id**:

1. **Verifikasi Sumber Primer & Rekonsiliasi Identitas Pengeluaran Terbuka (`2016 Q1 – 2026 Q4*`):**
   - Mencakup pengurang **Impor Barang & Jasa (`-M`)**, pemecahan **PMTB Bangunan (73,5%) vs PMTB Mesin/Non-Bangunan (26,5%)**, serta bukti empiris **Wedge Inventori + Diskrepansi Statistik BPS** (`r = {m['corr_disc_smoothing']:+.4f}`, meredam simpangan baku komponen inti dari `{m['std_5comp_normal']:.3f} pp` ke `{m['std_headline_normal']:.3f} pp`).
2. **Dual-Mode Evaluasi Ekonometrika (Zero Subjective Prior, Centered LOOCV Ridge & Dynamic Factor PCA):**
   - **Mode B — *Ex-Post BPS Forensic Component Audit*:** `PK-RT` ($R^2_{{\\text{{normal}}}} = {m['r2_normal_pkrt']:.3f}$), `PMTB Bangunan` ($R^2_{{\\text{{normal}}}} = {m['r2_normal_pmtb_bgn']:.3f}$), `PMTB Mesin` ($R^2_{{\\text{{normal}}}} = {m['r2_normal_pmtb_non']:.3f}$).
   - **Mode A — *Pure Pre-Release Nowcasting* (Ex-Ante):** $R^2_{{\\text{{normal}}}} = {m['r2_normal_nowcast']:.3f}$, `LOOCV RMSE` $= {m['rmse_nowcast_loocv']:.3f}\\text{{ pp}}$, `Rolling OOS RMSE` $= {m['rmse_oos_expanding']:.3f}\\text{{ pp}}$.
3. **Atribusi Potensi Struktural (vs 2019 = 5,30%) & Pertumbuhan Demokratis + Paket WordPress Plugin `iiijul.id`.**"""

    code_cell_1 = """# 1. Jalankan Pipeline Ekonometrika Forensik & Tampilkan Ringkasan Diagnostik
import pandas as pd
from IPython.display import display
from pipeline_ekonometrika import run_pipeline

MODEL_BUNDLE = run_pipeline()
m = MODEL_BUNDLE["metrics"]

df_res = pd.DataFrame(MODEL_BUNDLE["records"])
cols_audit = [
    "q", "pdb", "pdb_5comp_bps", "disc_wedge_bps",
    "pdb_forensic_audit", "dev_bridge",
    "pdb_prerelease_nowcast", "dev_nowcast",
    "n_models_flagged", "plaus_status"
]
print(f"Kalibrasi          : {m['cal_period']}")
print(f"Mode-A Normal R²   : {m['r2_normal_nowcast']:.4f} | LOOCV RMSE: {m['rmse_nowcast_loocv']:.3f} pp | Rolling OOS RMSE: {m['rmse_oos_expanding']:.3f} pp")
print(f"Komponen Normal R² : PK-RT={m['r2_normal_pkrt']:.4f}, PMTB-Bgn={m['r2_normal_pmtb_bgn']:.4f}, PMTB-Mesin={m['r2_normal_pmtb_non']:.4f}")
print(f"Perataan Diskrep.  : Corr={m['corr_disc_smoothing']:+.4f} (Std 5-Komp {m['std_5comp_normal']:.3f} pp -> Headline {m['std_headline_normal']:.3f} pp)\\n")
display(df_res[df_res["year"] >= 2023][cols_audit])
"""

    code_cell_2 = """# 2. Render Dashboard Swiss Editorial HTML & Paket Plugin WordPress (iiijul.id)
from pathlib import Path
from IPython.display import HTML, display
from build_dashboard_and_notebook import build_html, build_wordpress_plugin_package

html_str = build_html(MODEL_BUNDLE)
out_html = Path("dashboard_ekonometrika_terpadu_2017_2026.html")
out_html.write_text(html_str, encoding="utf-8")
zip_pkg = build_wordpress_plugin_package(html_str)
print(f"Dashboard HTML : {out_html.resolve()} ({len(html_str):,} bytes)")
print(f"WP Plugin ZIP  : {zip_pkg.resolve()} ({zip_pkg.stat().st_size:,} bytes)")
display(HTML(html_str))
"""

    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in md_intro.splitlines()]},
            {"cell_type": "code", "execution_count": 1, "metadata": {}, "outputs": [], "source": [line + "\n" for line in code_cell_1.splitlines()]},
            {"cell_type": "code", "execution_count": 2, "metadata": {}, "outputs": [], "source": [line + "\n" for line in code_cell_2.splitlines()]},
        ],
    }


def main() -> None:
    with open(BASE_DIR / "model_bundle_2017_2026.json", "r", encoding="utf-8") as f:
        bundle = json.load(f)

    html_out = build_html(bundle)
    (BASE_DIR / "dashboard_ekonometrika_terpadu_2017_2026.html").write_text(html_out, encoding="utf-8")

    zip_path = build_wordpress_plugin_package(html_out)

    nb_files = glob.glob(str(BASE_DIR / "*.ipynb"))
    nb_path = Path(nb_files[0]) if nb_files else (BASE_DIR / "Dashboard_Forensik_Pertumbuhan_Ekonomi_Indonesia_2017_2026.ipynb")
    nb_obj = build_clean_notebook(bundle)
    with open(nb_path, "w", encoding="utf-8") as nf:
        json.dump(nb_obj, nf, ensure_ascii=False, indent=2)

    print(f"Berhasil memperbarui Swiss HTML ({len(html_out):,} bytes), WP Plugin ({zip_path.name}, {zip_path.stat().st_size:,} bytes), dan Notebook ({nb_path.name}).")


if __name__ == "__main__":
    main()
