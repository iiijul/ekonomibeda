<?php
/**
 * Plugin Name: Membaca Angka Pertumbuhan Ekonomi Indonesia (iiijul.id)
 * Description: Dashboard interaktif untuk membandingkan angka pertumbuhan PDB Indonesia (2011-2026) dengan data lapangan dan survei rumah tangga. Gunakan shortcode [ekonomibeda_audit_dashboard].
 * Version: 1.0.0
 * Author: Julianda Rosyadi
 * Author URI: https://iiijul.id
 * License: MIT
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

function iiijul_ekonomibeda_dashboard_shortcode( $atts ) {
    $ver = '1.0.0';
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
      (function () {
        var iframe = document.getElementById("ekonomibeda-audit-iframe");
        if (!iframe) return;
        window.addEventListener("message", function (e) {
          if (e.origin !== window.location.origin) return;
          if (e.data && (e.data.type === "ekonomibeda-audit-height" || e.data.type === "iiijul-iframe-height") && e.data.height > 360) {
            iframe.style.height = (Math.ceil(e.data.height) + 16) + "px";
          }
        });
      })();
    </script>
    <?php
    return ob_get_clean();
}
add_shortcode( 'ekonomibeda_audit_dashboard', 'iiijul_ekonomibeda_dashboard_shortcode' );
