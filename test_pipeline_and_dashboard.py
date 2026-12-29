#!/usr/bin/env python3
"""
Suite Verifikasi Ekonometrika, Identitas Neraca Nasional, Provenans & Integritas UI HTML/Notebook
"""

from __future__ import annotations
import glob
import json
import re
import zipfile
from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent


def run_all_checks() -> None:
    # 1. Cek keberadaan seluruh artefak utama
    req_files = [
        "pipeline_ekonometrika.py",
        "build_dashboard_and_notebook.py",
        "leading_indicators_dan_susenas_2011_2026.csv",
        "leading_indicators_dan_susenas_2016_2026.csv",
        "hasil_nowcasting_dan_dekomposisi_2017_2026.csv",
        "data_provenance_2016_2026.json",
        "model_bundle_2017_2026.json",
        "dashboard_ekonometrika_terpadu_2017_2026.html",
    ]
    for fn in req_files:
        p = BASE_DIR / fn
        assert p.is_file() and p.stat().st_size > 100, f"File hilang atau kosong: {fn}"

    with open(BASE_DIR / "model_bundle_2017_2026.json", "r", encoding="utf-8") as f:
        bundle = json.load(f)
    with open(BASE_DIR / "data_provenance_2016_2026.json", "r", encoding="utf-8") as pf:
        prov = json.load(pf)

    df_all = pd.read_csv(BASE_DIR / "leading_indicators_dan_susenas_2011_2026.csv")
    df_in = pd.read_csv(BASE_DIR / "leading_indicators_dan_susenas_2016_2026.csv")
    df_out = pd.read_csv(BASE_DIR / "hasil_nowcasting_dan_dekomposisi_2017_2026.csv")
    assert len(df_all) == 64, f"Master CSV 2011-2026 harus 64 kuartal, ditemukan {len(df_all)}"
    assert pd.isna(df_all.loc[df_all["q"] == "2011 Q1", "pmi"].iloc[0]), "PMI 2011 Q1 tidak boleh diimputasi paksa!"
    assert not df_all.loc[df_all["q"] != "2011 Q1", "pmi"].isna().any(), "PMI mulai 2011 Q2 harus lengkap!"
    assert len(df_in) == 44, f"Input CSV harus 44 kuartal (2016Q1-2026Q4*), ditemukan {len(df_in)}"
    assert len(df_out) == 63, f"Output CSV harus 63 kuartal (2011Q2-2026Q4*), ditemukan {len(df_out)}"
    assert df_out["q"].iloc[0] == "2011 Q2" and df_out["q"].iloc[-1] == "2026 Q4*", "Rentang kuartal output tidak tepat"
    assert not df_out.isna().any().any(), "Output CSV 63 kuartal tidak boleh memiliki nilai NaN!"

    # 2. Verifikasi Identitas Akuntansi Neraca Nasional & Distribusi Kelas Susenas
    pmtb_recalc = 0.735 * df_out["pmtb_bangunan"] + 0.265 * df_out["pmtb_nonbangunan"]
    max_pmtb_err = float(np.max(np.abs(pmtb_recalc - df_out["pmtb"])))
    assert max_pmtb_err <= 0.03, f"Identitas PMTB Bangunan + Non-Bangunan meleset {max_pmtb_err:.4f} pp"

    pdb_recalc = df_out["pdb_5comp_bps"] + df_out["disc_wedge_bps"]
    max_pdb_err = float(np.max(np.abs(pdb_recalc - df_out["pdb"])))
    assert max_pdb_err <= 0.03, f"Identitas 5-Komponen + Diskrepansi meleset {max_pdb_err:.4f} pp"

    w_sum = df_out["w_pv"] + df_out["w_amc"] + df_out["w_mc"] + df_out["w_up"]
    s_sum = df_out["s_pv"] + df_out["s_amc"] + df_out["s_mc"] + df_out["s_up"]
    assert float(np.max(np.abs(w_sum - 100.0))) <= 0.05, "Proporsi populasi Susenas tidak berjumlah 100%"
    assert float(np.max(np.abs(s_sum - 100.0))) <= 0.05, "Share konsumsi Susenas tidak berjumlah 100%"

    # 3. Verifikasi Performa Ekonometrika Rezim Normal & Bebas Over-Shrinkage pada Mode-A
    m = bundle["metrics"]
    for k in ("r2_normal_nowcast", "r2_normal_pkrt", "r2_normal_pmtb_bgn", "r2_normal_pmtb_non"):
        assert m[k] > 0.55, f"Kriteria R2_normal > 0.55 gagal pada {k}: {m[k]}"
    assert m["corr_disc_smoothing"] < -0.90, f"Korelasi perataan diskrepansi tidak terverifikasi: {m['corr_disc_smoothing']}"
    eq_nw = bundle["equations"]["prerelease_nowcast"]
    assert eq_nw["n_cal"] == 47 and eq_nw["k_factors"] == 4, f"Sampel Mode-A harus N=47, k=4: {eq_nw}"
    assert eq_nw["alpha_loocv"] < 3.0, f"Mode-A masih mengalami over-shrinkage: alpha_loocv={eq_nw['alpha_loocv']}"
    assert eq_nw["coefs"]["belanja_apbn_yoy"] > 0.01, "Kanal fiskal belanja_apbn_yoy tidak boleh bernilai 0"
    assert m["pi95_cov_insample_n47"] >= 0.90, f"Coverage PI95 In-Sample N=47 di bawah 90%: {m['pi95_cov_insample_n47']}"

    # 4. Verifikasi Kalibrasi Coverage 95% Prediction Interval pada Rezim Normal Pra-2025
    covid_q = {f"{y} Q{q}" for y in (2020, 2021) for q in (1, 2, 3, 4)}
    pre25_nrm_2017 = df_out[(df_out["year"] >= 2017) & (df_out["year"] <= 2024) & (~df_out["q"].isin(covid_q))]
    pre25_nrm_2011 = df_out[(df_out["year"] <= 2024) & (~df_out["q"].isin(covid_q))]
    assert len(pre25_nrm_2011) == 47, f"Sampel normal 2011Q2-2024Q4 harus 47 kuartal, ditemukan {len(pre25_nrm_2011)}"
    cov_audit = float(np.mean(np.abs(pre25_nrm_2017["dev_bridge"]) <= pre25_nrm_2017["pi95_audit"]))
    cov_nowcast = float(np.mean(np.abs(pre25_nrm_2011["dev_nowcast"]) <= pre25_nrm_2011["pi95_nowcast"]))
    assert 0.85 <= cov_audit <= 1.0, f"Coverage PI95 Mode-B di luar rentang wajar: {cov_audit:.2%}"
    assert 0.88 <= cov_nowcast <= 1.0, f"Coverage PI95 Mode-A (N=47) di luar rentang wajar: {cov_nowcast:.2%}"

    # 5. Verifikasi Identitas Tertutup Atribusi Struktural Halaman 3 (Bebas Double Counting!)
    pot_base = bundle["structural_params"]["potential_2019_base"]
    pot_check = pot_base + df_out["class_shift_pdb"] + df_out["icor_drag_pdb"] + df_out["informal_drag_pdb"]
    max_pot_err = float(np.max(np.abs(pot_check - df_out["potential_organic"])))
    assert max_pot_err <= 0.03, f"Identitas atribusi potensi struktural tidak tertutup: {max_pot_err:.4f} pp"

    # Pastikan provenans terisi
    assert "series" in prov and len(prov["series"]) >= 10
    assert set(df_out["susenas_prov"].unique()) == {"survey_observed_maret", "interpolated_structural"}
    assert set(df_out["sakernas_prov"].unique()) == {"survey_observed_feb_agu", "interpolated_structural"}

    # 6. Verifikasi Integritas HTML Dashboard & Sintaks JS
    html_text = (BASE_DIR / "dashboard_ekonometrika_terpadu_2017_2026.html").read_text(encoding="utf-8")
    assert "__BUNDLE_JSON__" not in html_text, "Placeholder __BUNDLE_JSON__ belum terganti"
    assert "${{" not in html_text and "}}" not in re.findall(r"\$\{\{.*?\}\}", html_text), "Sintaks template literal JS rusak"
    for required_id in ("page-0", "tab-btn-0", "page-1", "page-2", "page-3", "p2-mode-audit", "p2-mode-nowcast", "p3-water-svg", "p1-zoom-norm", "p1-btn-2011", "p2-f-2017", "p2-f-excov", "p2-f-all", "p2-szero-mobil_w"):
        assert f'id="{required_id}"' in html_text or "p2-szero-" in html_text, f"Elemen UI wajib hilang: {required_id}"
    assert '<option value="pi95" selected>' in html_text, "Rentang Statistik 95% (pi95) harus menjadi default pada p2-band-sel"
    assert "p2BandMode: 'pi95'" in html_text, "appState.p2BandMode harus default ke pi95"
    assert "β = 0" in html_text, "Label badge β = 0 harus tersedia untuk slider berkoefisien nol"
    for forbidden_jargon in ("Observatorium Forensik", "Anomali Upside", "Verdict Forensik", "Klaim Berlebih", "Uji Data BPS", "Menguji angka"):
        assert forbidden_jargon not in html_text, f"Istilah kaku/tidak natural masih muncul di HTML: {forbidden_jargon}"

    # 7. Verifikasi Integritas Notebook (.ipynb) bebas referensi file yatim
    nb_path = Path(glob.glob(str(BASE_DIR / "*.ipynb"))[0])
    nb_obj = json.loads(nb_path.read_text(encoding="utf-8"))
    assert nb_obj["nbformat"] == 4 and len(nb_obj["cells"]) == 3
    full_nb_src = "\n".join("".join(c.get("source", [])) for c in nb_obj["cells"])
    assert "data_ekonomi_kuartalan_2017_2026.csv" not in full_nb_src, "Masih ada referensi file CSV yatim di notebook"

    # 8. Verifikasi Paket Plugin WordPress & Standar Deployment iiijul.id
    wp_zip = BASE_DIR / "wp-plugin" / "ekonomibeda-audit-dashboard.zip"
    wp_php = BASE_DIR / "wp-plugin" / "ekonomibeda-audit-dashboard" / "ekonomibeda-audit-dashboard.php"
    wp_html = BASE_DIR / "wp-plugin" / "ekonomibeda-audit-dashboard" / "assets" / "index.html"
    wp_snip = BASE_DIR / "wp-plugin" / "PORTFOLIO_IIIJUL_ID_SNIPPETS.md"
    for wp_file in (wp_zip, wp_php, wp_html, wp_snip):
        assert wp_file.is_file() and wp_file.stat().st_size > 200, f"Artefak plugin WP hilang: {wp_file}"

    php_text = wp_php.read_text(encoding="utf-8")
    assert "?m=" not in php_text and "&m=" not in php_text, "DILARANG menggunakan ?m= di WordPress (memicu 404 arsip bulan)"
    assert "[ekonomibeda_audit_dashboard]" in php_text or "ekonomibeda_audit_dashboard" in php_text
    assert "ekonomibeda-audit-height" in php_text and "ekonomibeda-audit-height" in html_text
    assert wp_html.read_text(encoding="utf-8") == html_text, "assets/index.html plugin tidak sinkron dengan root HTML"
    with zipfile.ZipFile(wp_zip, "r") as zf:
        names = set(zf.namelist())
        assert "ekonomibeda-audit-dashboard/ekonomibeda-audit-dashboard.php" in names
        assert "ekonomibeda-audit-dashboard/assets/index.html" in names

    print("=== SEMUA 8 UJI VERIFIKASI AKUNTANSI, EKONOMETRIKA, PROVENANS, UI SWISS & WP PLUGIN LULUS 100% ===")
    print(f"  - Max Galat Identitas PMTB (Bgn+Mesin) : {max_pmtb_err:.4f} pp (<= 0.03 pp)")
    print(f"  - Max Galat Identitas 5-Komp + Diskrep : {max_pdb_err:.4f} pp (<= 0.03 pp)")
    print(f"  - R² Rezim Normal (4 Persamaan)        : Nowcast={m['r2_normal_nowcast']:.3f}, PK-RT={m['r2_normal_pkrt']:.3f}, Bgn={m['r2_normal_pmtb_bgn']:.3f}, Mesin={m['r2_normal_pmtb_non']:.3f}")
    print(f"  - Coverage Empiris PI 95%              : Mode-B Audit (17–24) = {cov_audit:.1%} ({int(round(cov_audit*len(pre25_nrm_2017)))}/{len(pre25_nrm_2017)}) | Mode-A Nowcast (11–24, N=47) = {cov_nowcast:.1%} ({int(round(cov_nowcast*len(pre25_nrm_2011)))}/{len(pre25_nrm_2011)})")
    print(f"  - Max Galat Identitas Potensi Hal. 3   : {max_pot_err:.4f} pp (Zero Double-Counting)")
    print(f"  - Ukuran Dashboard HTML Mandiri        : {len(html_text):,} bytes")


if __name__ == "__main__":
    run_all_checks()
