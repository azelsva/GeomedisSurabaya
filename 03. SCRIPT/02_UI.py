# ==============================================================================
# GeoMedis Surabaya (Versi Ringkas FastAPI + Leaflet.js) - 02_UI.py
# Berisi seluruh antarmuka UI/UX (CSS Medical Warmth Palette & 5 Halaman HTML/JS)
# ==============================================================================

from jinja2 import DictLoader, Environment

STYLES_CSS = """
:root {
  --color-deep-teal: #195A5F;
  --color-care-teal: #12B8B0;
  --color-alert-coral: #D97F6C;
  --color-amber-buffer: #D99B26;
  --color-warm-white: #F3EDE6;
  --color-surface-white: #FFFFFF;
  --color-surface-low: #F9F3EC;
  --color-sos-crimson: #BA3C28;
  --color-text-dark: #1D1B17;
  --color-text-muted: #5C7678;
  --color-border-subtle: #E2DACF;
  --color-border-strong: #C5BCB0;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  background-color: var(--color-warm-white);
  color: var(--color-text-dark);
  line-height: 1.5;
}

.mono { font-family: 'JetBrains Mono', monospace; }
.app-shell { display: flex; min-height: 100vh; }

.sidebar {
  width: 260px;
  background: var(--color-deep-teal);
  color: #FFFFFF;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 20px 16px;
  position: fixed;
  top: 0; bottom: 0; left: 0;
  z-index: 1000;
  transition: transform 0.25s ease;
}

.brand { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 28px; padding: 0 4px; }
.brand-left { display: flex; align-items: center; gap: 12px; }
.brand img { width: 40px; height: 40px; border-radius: 8px; object-fit: contain; background: #FFFFFF; padding: 2px; }
.brand-title { font-size: 18px; font-weight: 700; line-height: 1.15; }
.brand-sub { font-size: 11px; color: #94CFD5; font-weight: 500; }
.sidebar-close {
  display: none; background: rgba(255,255,255,0.16); color: #FFFFFF; border: none;
  border-radius: 8px; width: 32px; height: 32px; font-size: 16px; font-weight: 700; cursor: pointer;
}
.sidebar-backdrop { display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.38); z-index: 950; }
.sidebar-backdrop.open { display: block; }
body.mobile-mode .sidebar-backdrop { position: absolute; }
body.mobile-mode .sidebar-close { display: inline-flex; align-items: center; justify-content: center; }

.nav-list { display: flex; flex-direction: column; gap: 6px; }
.nav-item {
  display: flex; align-items: center; gap: 10px;
  padding: 11px 12px; border-radius: 8px;
  color: #D7ECEE; text-decoration: none;
  font-size: 13px; font-weight: 500;
  background: rgba(255,255,255,0.06);
  transition: background 0.15s ease;
}
.nav-item:hover { background: rgba(255,255,255,0.14); }
.nav-item.active { background: var(--color-care-teal); color: #FFFFFF; font-weight: 700; }
.nav-code { font-family: 'JetBrains Mono', monospace; font-size: 11px; opacity: 0.85; }

.sidebar-footer {
  background: #124246;
  border: 1px solid #29676C;
  border-radius: 10px;
  padding: 12px;
  font-size: 11px;
  color: #D7ECEE;
}

.main-area { margin-left: 260px; flex: 1; display: flex; flex-direction: column; min-width: 0; }

.topbar {
  min-height: 64px;
  background: var(--color-surface-white);
  border-bottom: 1px solid var(--color-border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 20px;
  gap: 12px;
  flex-wrap: wrap;
  position: sticky; top: 0; z-index: 900;
}

.topbar-left { display: flex; align-items: center; gap: 12px; }
.menu-toggle { display: none; background: var(--color-deep-teal); color: #fff; border: none; border-radius: 8px; padding: 8px 10px; cursor: pointer; }
.page-title { font-size: 17px; font-weight: 700; color: var(--color-deep-teal); }
.topbar-right { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }

.view-switch {
  display: inline-flex; align-items: center; gap: 4px;
  background: var(--color-surface-low); border: 1px solid var(--color-border-strong);
  border-radius: 9999px; padding: 3px;
}
.view-btn {
  border: none; border-radius: 9999px; padding: 5px 12px; font-size: 11px;
  font-weight: 700; cursor: pointer; background: transparent; color: var(--color-deep-teal);
}
.view-btn.active { background: var(--color-care-teal); color: #FFFFFF; }

body.mobile-mode { background: #DCD6CE; padding: 14px 0; }
body.mobile-mode .app-shell {
  max-width: 410px; min-height: calc(100vh - 28px); margin: 0 auto;
  border: 6px solid var(--color-deep-teal); border-radius: 26px;
  overflow: hidden; position: relative; background: var(--color-warm-white);
  box-shadow: 0 20px 44px rgba(25, 90, 95, 0.25);
}
body.mobile-mode .sidebar { position: absolute; transform: translateX(-100%); }
body.mobile-mode .sidebar.open { transform: translateX(0); }
body.mobile-mode .main-area { margin-left: 0; }
body.mobile-mode .menu-toggle { display: inline-block; }
body.mobile-mode .topbar { padding: 8px 12px; }
body.mobile-mode .page-title { font-size: 14px; }
body.mobile-mode .grid-4, body.mobile-mode .grid-3, body.mobile-mode .grid-2 { grid-template-columns: minmax(0, 1fr); }
body.mobile-mode .content { padding: 14px; gap: 14px; }
body.mobile-mode .map-wrapper { height: 520px; min-height: 460px; }
body.mobile-mode .basemap-bar { top: 10px; bottom: auto; right: 10px; left: 52px; height: auto; align-items: center; overflow-x: auto; flex-wrap: nowrap; padding: 4px; scrollbar-width: none; }
body.mobile-mode .bm-btn { padding: 5px 10px; font-size: 11px; white-space: nowrap; flex-shrink: 0; }
body.mobile-mode .map-overlay-left { top: 58px; left: 10px; width: 205px; padding: 10px; font-size: 11px; }
body.mobile-mode .route-banner { bottom: 10px; left: 10px; right: 10px; padding: 10px 12px; flex-direction: column; align-items: flex-start; gap: 6px; }
body.mobile-mode #routeHeadline { font-size: 13px !important; line-height: 1.3; }
body.mobile-mode #routeMeta { font-size: 10.5px !important; }
body.mobile-mode .badge { font-size: 10px; padding: 3px 8px; white-space: nowrap; }
body.mobile-mode table { font-size: 11px; }
body.mobile-mode thead th { font-size: 10px; padding: 8px; white-space: nowrap; }
body.mobile-mode tbody td { padding: 8px; }
body.mobile-mode .btn { font-size: 11px; padding: 6px 10px; white-space: nowrap; }
body.mobile-mode .kpi-value { font-size: 20px; }

.content { padding: 24px; display: flex; flex-direction: column; gap: 20px; }
.card {
  background: var(--color-surface-white);
  border: 1px solid var(--color-border-subtle);
  border-radius: 12px;
  padding: 20px;
  min-width: 0; max-width: 100%;
  box-shadow: 0 2px 6px -1px rgba(25, 90, 95, 0.06);
}

.grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }

.kpi-card { border-top: 4px solid var(--color-deep-teal); }
.kpi-label { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: var(--color-text-muted); font-weight: 600; }
.kpi-value { font-size: 26px; font-weight: 700; color: var(--color-deep-teal); margin: 6px 0 4px; }

.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 6px;
  padding: 9px 16px; border-radius: 8px; font-size: 13px; font-weight: 600;
  cursor: pointer; text-decoration: none; border: 1px solid transparent;
}
.btn-primary { background: var(--color-care-teal); color: #FFFFFF; }
.btn-primary:hover { background: #0EA39C; }
.btn-inst { background: var(--color-deep-teal); color: #FFFFFF; }
.btn-outline { background: #FFFFFF; border-color: var(--color-deep-teal); color: var(--color-deep-teal); }
.btn-outline:hover { background: rgba(25, 90, 95, 0.06); }

.badge {
  display: inline-block; padding: 4px 10px; border-radius: 9999px;
  font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700;
  white-space: nowrap;
}
.badge-safe { background: #E3F6F5; color: #006A65; }
.badge-warn { background: #FBF2DF; color: #9E6D14; }
.badge-fatal { background: #FAE8E4; color: #BA3C28; }

.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: 13px; }
thead th {
  background: var(--color-deep-teal); color: #FFFFFF; text-align: left;
  padding: 10px 12px; font-family: 'JetBrains Mono', monospace; font-size: 11px;
}
tbody td { padding: 11px 12px; border-bottom: 1px solid var(--color-border-subtle); }
tbody tr:nth-child(even) { background: var(--color-surface-low); }

.map-wrapper { position: relative; height: 68vh; min-height: 520px; width: 100%; }
#map { width: 100%; height: 100%; z-index: 1; }
.leaflet-interactive:focus, .leaflet-container path:focus, .leaflet-container svg:focus { outline: none !important; }

.leaflet-tooltip.rs-tooltip {
  padding: 0 !important;
  border: 1px solid var(--color-border-subtle) !important;
  border-radius: 18px !important;
  box-shadow: 0 14px 30px -6px rgba(25, 90, 95, 0.24) !important;
  background: #FFFFFF !important;
  color: var(--color-text-dark);
  white-space: normal;
  width: 260px;
  overflow: hidden !important;
}

.basemap-bar {
  position: absolute; top: 16px; right: 16px; z-index: 500;
  background: #FFFFFF; border: 1px solid var(--color-border-strong);
  border-radius: 9999px; padding: 6px; display: flex; gap: 6px;
  box-shadow: 0 10px 24px -4px rgba(25,90,95,0.14);
}
.bm-btn {
  border: none; border-radius: 9999px; padding: 7px 14px; font-size: 12px;
  font-weight: 600; cursor: pointer; background: var(--color-surface-low); color: var(--color-deep-teal);
}
.bm-btn.active { background: var(--color-deep-teal); color: #FFFFFF; }

.map-overlay-left {
  position: absolute; top: 86px; left: 16px; z-index: 500; width: 248px;
  background: #FFFFFF; border: 1px solid var(--color-border-strong);
  border-radius: 12px; padding: 14px;
  box-shadow: 0 10px 24px -4px rgba(25,90,95,0.14);
}

.route-banner {
  position: absolute; bottom: 16px; left: 16px; right: 16px; z-index: 500;
  background: #FFFFFF; border: 1px solid var(--color-border-strong);
  border-radius: 12px; padding: 14px 18px;
  display: flex; justify-content: space-between; align-items: center; gap: 12px;
  box-shadow: 0 10px 24px -4px rgba(25,90,95,0.16);
}

@media (max-width: 1023px) {
  .grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .grid-3, .grid-2 { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 767px) {
  .sidebar { transform: translateX(-100%); }
  .sidebar.open { transform: translateX(0); }
  .sidebar-close { display: inline-flex; align-items: center; justify-content: center; }
  .main-area { margin-left: 0; }
  .menu-toggle { display: inline-block; }
  .grid-4 { grid-template-columns: minmax(0, 1fr); }
  .badge { font-size: 10px; padding: 3px 8px; white-space: nowrap; }
  table { font-size: 11px; }
  thead th { font-size: 10px; padding: 8px; white-space: nowrap; }
  tbody td { padding: 8px; }
  .btn { font-size: 11px; padding: 6px 10px; white-space: nowrap; }
  .basemap-bar { top: 10px; bottom: auto; right: 10px; left: 52px; height: auto; align-items: center; overflow-x: auto; flex-wrap: nowrap; padding: 4px; scrollbar-width: none; }
  .bm-btn { padding: 5px 10px; font-size: 11px; white-space: nowrap; flex-shrink: 0; }
  .map-overlay-left { top: 58px; left: 10px; width: 205px; padding: 10px; font-size: 11px; }
}

#splashLoader {
  position: fixed; inset: 0; z-index: 9999;
  background: radial-gradient(circle at center, #1E6D73 0%, #14363A 100%);
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  gap: 16px; color: #FFFFFF; transition: opacity 0.45s ease, visibility 0.45s ease;
}
#splashLoader.hide { opacity: 0; visibility: hidden; pointer-events: none; }
.splash-ring-wrap {
  position: relative; width: 116px; height: 116px;
  display: flex; align-items: center; justify-content: center;
}
.splash-ring {
  position: absolute; inset: 0; border-radius: 50%;
  border: 3px solid rgba(148, 207, 213, 0.22);
  border-top-color: #94CFD5; border-right-color: #FFFFFF;
  animation: splashSpin 1.15s linear infinite;
}
.splash-logo {
  width: 72px; height: 72px; object-fit: contain; border-radius: 14px;
  animation: splashPulse 1.8s ease-in-out infinite;
}
.splash-bar-track {
  width: 220px; height: 6px; border-radius: 999px;
  background: rgba(255,255,255,0.16); overflow: hidden;
}
.splash-bar-fill {
  height: 100%; width: 0%; border-radius: 999px;
  background: linear-gradient(90deg, #94CFD5, #FFFFFF);
  transition: width 0.25s ease;
}
@keyframes splashSpin { to { transform: rotate(360deg); } }
@keyframes splashPulse { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.06); } }
"""

TEMPLATES: dict[str, str] = {
    "base.html": """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{ page_title }} — GeoMedis Surabaya</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/static/styles.css" />
  {% block head_extra %}{% endblock %}
</head>
<body>
  <div id="splashLoader">
    <div class="splash-ring-wrap">
      <div class="splash-ring"></div>
      <img src="/static/Logo.png" alt="Logo GeoMedis" class="splash-logo" />
    </div>
    <div style="text-align:center;">
      <div style="font-size:20px;font-weight:700;letter-spacing:0.3px;">GeoMedis Surabaya</div>
      <div id="splashStatus" class="mono" style="font-size:11.5px;color:#94CFD5;margin-top:4px;">Memuat data spasial &amp; peta...</div>
    </div>
    <div class="splash-bar-track"><div id="splashBar" class="splash-bar-fill"></div></div>
  </div>
  <script>
    (function initSplash() {
      const el = document.getElementById('splashLoader');
      const bar = document.getElementById('splashBar');
      if (sessionStorage.getItem('geomedis_splash_shown')) {
        el.style.display = 'none';
        return;
      }
      let pct = 15;
      bar.style.width = pct + '%';
      const minDone = new Promise(r => setTimeout(r, 2600));
      const pageDone = (document.readyState === 'complete')
        ? Promise.resolve()
        : new Promise(r => window.addEventListener('load', r, { once: true }));
      const maxWait = new Promise(r => setTimeout(r, 6500));
      const timer = setInterval(() => {
        pct = Math.min(92, pct + 11);
        bar.style.width = pct + '%';
      }, 320);
      Promise.race([Promise.all([minDone, pageDone]), maxWait]).then(() => {
        clearInterval(timer);
        bar.style.width = '100%';
        sessionStorage.setItem('geomedis_splash_shown', '1');
        setTimeout(() => el.classList.add('hide'), 280);
      });
    })();
  </script>
  <div class="app-shell">
    <div id="sidebarBackdrop" class="sidebar-backdrop" onclick="toggleSidebar(false)"></div>
    <aside class="sidebar" id="sidebar">
      <div>
        <div class="brand">
          <div class="brand-left">
            <img src="/static/Logo.png" alt="Logo GeoMedis" />
            <div>
              <div class="brand-title">GeoMedis</div>
              <div class="brand-sub">Surabaya WebGIS</div>
            </div>
          </div>
          <button class="sidebar-close" onclick="toggleSidebar(false)" aria-label="Tutup Menu">&#10005;</button>
        </div>
        <nav class="nav-list">
          <a href="/peta" class="nav-item {% if active_page == 'peta' %}active{% endif %}"><span class="nav-code">01</span> Rute Layanan Kesehatan</a>
          <a href="/dashboard" class="nav-item {% if active_page == 'dashboard' %}active{% endif %}"><span class="nav-code">02</span> Persebaran Layanan</a>
          <a href="/katalog" class="nav-item {% if active_page == 'katalog' %}active{% endif %}"><span class="nav-code">03</span> Katalog RS Kemenkes</a>
          <a href="/wms-wfs" class="nav-item {% if active_page == 'wms' %}active{% endif %}"><span class="nav-code">04</span> Layanan WMS / WFS</a>
          <a href="/tentang" class="nav-item {% if active_page == 'tentang' %}active{% endif %}"><span class="nav-code">05</span> Tentang</a>
        </nav>
      </div>
    </aside>

    <div class="main-area">
      <header class="topbar">
        <div class="topbar-left">
          <button class="menu-toggle" onclick="toggleSidebar()">☰</button>
          <div class="page-title">{{ page_title }}</div>
        </div>
        <div class="topbar-right">
          <div class="view-switch">
            <button id="btnDesktop" class="view-btn active" onclick="setViewMode('desktop')">Desktop</button>
            <button id="btnMobile" class="view-btn" onclick="setViewMode('mobile')">Mobile</button>
          </div>
          <span class="badge" style="background:var(--color-deep-teal);color:#FFFFFF;padding:7px 14px;font-family:'Plus Jakarta Sans',sans-serif;font-size:12px;">
            Infrastruktur Informasi Geospasial
          </span>
        </div>
      </header>
      {% block content %}{% endblock %}
    </div>
  </div>
  <script>
    function toggleSidebar(force) {
      const sb = document.getElementById('sidebar');
      const bd = document.getElementById('sidebarBackdrop');
      const open = (typeof force === 'boolean') ? force : !sb.classList.contains('open');
      sb.classList.toggle('open', open);
      if (bd) bd.classList.toggle('open', open);
    }
    function setViewMode(mode) {
      const isMob = (mode === 'mobile');
      document.body.classList.toggle('mobile-mode', isMob);
      document.getElementById('btnDesktop').classList.toggle('active', !isMob);
      document.getElementById('btnMobile').classList.toggle('active', isMob);
      if (typeof toggleLayerPanel === 'function') {
        toggleLayerPanel(!isMob);
      }
      if (typeof map !== 'undefined' && map && map.invalidateSize) {
        setTimeout(() => map.invalidateSize(), 150);
      }
    }
    function syncAutoViewMode() {
      setViewMode(window.innerWidth <= 768 ? 'mobile' : 'desktop');
    }
    syncAutoViewMode();
    window.addEventListener('resize', () => {
      const wantMobile = window.innerWidth <= 768;
      if (wantMobile !== document.body.classList.contains('mobile-mode')) {
        setViewMode(wantMobile ? 'mobile' : 'desktop');
      }
    });
  </script>
  {% block scripts %}{% endblock %}
</body>
</html>""",

    "peta.html": """{% extends "base.html" %}
{% block head_extra %}
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
{% endblock %}
{% block content %}
<div class="map-wrapper">
  <div id="map"></div>
  <div class="basemap-bar">
    {% for bm in map_payload.basemaps %}
      <button class="bm-btn {% if loop.first %}active{% endif %}" onclick="switchBasemap('{{ bm.id }}', this)">{{ bm.name }}</button>
    {% endfor %}
  </div>
  <div class="map-overlay-left" id="layerPanel">
    <div onclick="toggleLayerPanel()" style="display:flex;justify-content:space-between;align-items:center;cursor:pointer;gap:10px;">
      <h4 style="color:var(--color-deep-teal);margin:0;">Kontrol Layer</h4>
      <span id="layerPanelToggle" class="mono" style="font-size:12px;font-weight:700;color:var(--color-deep-teal);background:var(--color-surface-low);padding:2px 7px;border-radius:6px;line-height:1.2;">&#10005;</span>
    </div>
    <div id="layerPanelBody" style="margin-top:8px;">
      <div style="display:flex;flex-direction:column;gap:6px;font-size:12px;margin-bottom:10px;">
        <label style="display:flex;align-items:center;gap:6px;"><input type="checkbox" checked onchange="toggleLayer('kecamatan', this.checked)" /><span style="width:12px;height:10px;border:1.5px solid #195A5F;background:rgba(18,184,176,0.22);border-radius:2px;display:inline-block;flex-shrink:0;"></span> Batas Kecamatan</label>
        <label style="display:flex;align-items:center;gap:6px;"><input type="checkbox" checked onchange="toggleLayer('jalan', this.checked)" /><span style="width:13px;height:3px;background:#334155;border-radius:2px;display:inline-block;flex-shrink:0;"></span> Jaringan Jalan</label>
        <label style="display:flex;align-items:center;gap:6px;"><input type="checkbox" checked onchange="toggleLayer('rs', this.checked)" /><span style="width:11px;height:11px;border-radius:50%;background:#195A5F;border:2px solid #fff;box-shadow:0 0 0 1px #195A5F;display:inline-block;flex-shrink:0;"></span> Rumah Sakit (Kemenkes)</label>
        <label style="display:flex;align-items:center;gap:6px;"><input type="checkbox" checked onchange="toggleLayer('buffer', this.checked)" /><span style="width:12px;height:12px;border-radius:50%;background:radial-gradient(circle,#16A34A 25%,#EAB308 58%,#DC2626 95%);border:1px solid rgba(0,0,0,0.25);display:inline-block;flex-shrink:0;"></span> Buffer Gradasi</label>
        <label style="display:flex;align-items:center;gap:6px;"><input type="checkbox" checked onchange="toggleLayer('bottleneck', this.checked)" /><span style="width:11px;height:11px;border-radius:50%;background:#BA3C28;border:2px solid #fff;box-shadow:0 0 0 1px #BA3C28;display:inline-block;flex-shrink:0;"></span> Bottleneck Rel KA</label>
      </div>
      <div style="border-top:1px solid var(--color-border-subtle);padding-top:8px;display:flex;flex-direction:column;gap:6px;">
        <label style="font-size:12px;"><input type="checkbox" id="detourCheck" onchange="recomputeCurrent()" /> Detour Flyover</label>
        <div id="liveCondText" class="mono" style="font-size:11px;color:var(--color-text-muted);">Deteksi jam &amp; cuaca...</div>
        <button class="btn btn-primary" style="width:100%;padding:7px 10px;font-size:12px;" onclick="useMyLocation()">Gunakan Lokasi Saya</button>
      </div>
    </div>
  </div>
  <div class="route-banner">
    <div>
      <div id="routeHeadline" style="font-size:15px;font-weight:700;color:var(--color-deep-teal);">
        Klik peta untuk rute ke RS terdekat, atau klik titik RS untuk rute ke RS pilihan.
      </div>
      <div id="routeMeta" class="mono" style="font-size:12px;color:var(--color-text-muted);">
        Basemap: {{ map_payload.basemaps[0].name }}
      </div>
    </div>
    <div style="display:flex;align-items:center;gap:8px;flex-shrink:0;">
      <span id="routeZoneBadge" class="badge badge-safe">SIAP</span>
      <button class="btn btn-inst" style="padding:7px 12px;font-size:12px;" onclick="downloadActiveMapPdf()">Unduh Peta (PDF)</button>
    </div>
  </div>
</div>

<div class="content">
  <div class="card" style="padding:14px 20px;">
    <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
      <strong style="color:var(--color-deep-teal);font-size:13px;">Legenda Prioritas RS:</strong>
      <div style="display:flex;flex-wrap:wrap;gap:14px;font-size:12px;">
        <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:11px;height:11px;border-radius:50%;background:#16A34A;display:inline-block;"></span> Terdekat (&le;12 mnt)</span>
        <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:11px;height:11px;border-radius:50%;background:#84CC16;display:inline-block;"></span> Dekat (12–25 mnt)</span>
        <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:11px;height:11px;border-radius:50%;background:#EAB308;display:inline-block;"></span> Sedang (25–40 mnt)</span>
        <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:11px;height:11px;border-radius:50%;background:#F97316;display:inline-block;"></span> Jauh (40–55 mnt)</span>
        <span style="display:inline-flex;align-items:center;gap:6px;"><span style="width:11px;height:11px;border-radius:50%;background:#DC2626;display:inline-block;"></span> Kritis (&gt;55 mnt)</span>
      </div>
    </div>
  </div>
  <div id="petaSqlPanel" class="card" style="display:none;">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:10px;margin-bottom:14px;">
      <div>
        <h3 style="color:var(--color-deep-teal);margin:0;">Panel Query &amp; Hasil Analisis Spasial PostGIS</h3>
        <div id="sqlPanelCoords" class="mono" style="font-size:11.5px;color:var(--color-text-muted);margin-top:3px;">Titik Aktif: -7.25750, 112.75210</div>
      </div>
      <div style="display:flex;align-items:center;gap:8px;">
        <span class="badge badge-safe">{{ db_status }}</span>
        <button class="btn btn-outline" style="padding:4px 10px;font-size:11px;" onclick="document.getElementById('petaSqlPanel').style.display='none';">Tutup</button>
      </div>
    </div>
    <div class="grid-2" style="align-items:start;">
      <div style="background:var(--color-surface-low);padding:14px;border-radius:10px;min-width:0;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
          <div style="font-size:13px;font-weight:700;color:var(--color-deep-teal);">1. RS dalam Radius <span id="sqlRsCount" class="mono" style="font-weight:500;color:var(--color-text-muted);">(0 RS)</span></div>
          <div style="display:flex;gap:4px;">
            <button class="btn btn-outline rs-rad-btn" data-r="2000" style="padding:3px 9px;font-size:11px;" onclick="setSqlRsRadius(2000, this)">2 km</button>
            <button class="btn btn-primary rs-rad-btn" data-r="5000" style="padding:3px 9px;font-size:11px;" onclick="setSqlRsRadius(5000, this)">5 km</button>
            <button class="btn btn-outline rs-rad-btn" data-r="10000" style="padding:3px 9px;font-size:11px;" onclick="setSqlRsRadius(10000, this)">10 km</button>
          </div>
        </div>
        <pre id="sqlRsCode" class="mono" style="background:#163336;color:#E3F6F5;padding:10px 12px;border-radius:8px;font-size:11px;overflow:auto;margin:0 0 10px 0;white-space:pre-wrap;">SELECT kode_rs, nama_rs, tipe_rs, alamat, telepon, jarak_m
FROM fn_rs_dalam_radius(112.752100, -7.257500, 5000);</pre>
        <div class="table-wrap" style="max-height:240px;overflow-y:auto;background:#FFFFFF;border-radius:8px;border:1px solid var(--color-border-subtle);">
          <table>
            <thead><tr><th>#</th><th>KODE</th><th>NAMA RS</th><th>TIPE</th><th>JARAK</th><th>AKSI</th></tr></thead>
            <tbody id="sqlRsBody"><tr><td colspan="6" style="color:var(--color-text-muted);">Klik peta untuk memuat hasil query.</td></tr></tbody>
          </table>
        </div>
      </div>
      <div style="background:var(--color-surface-low);padding:14px;border-radius:10px;min-width:0;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
          <div style="font-size:13px;font-weight:700;color:var(--color-deep-teal);">2. Bottleneck Rel KA Sekitar <span id="sqlBnCount" class="mono" style="font-weight:500;color:var(--color-text-muted);">(0 titik)</span></div>
          <div style="display:flex;gap:4px;">
            <button class="btn btn-outline bn-rad-btn" data-r="1000" style="padding:3px 9px;font-size:11px;" onclick="setSqlBnRadius(1000, this)">1 km</button>
            <button class="btn btn-primary bn-rad-btn" data-r="3000" style="padding:3px 9px;font-size:11px;" onclick="setSqlBnRadius(3000, this)">3 km</button>
            <button class="btn btn-outline bn-rad-btn" data-r="5000" style="padding:3px 9px;font-size:11px;" onclick="setSqlBnRadius(5000, this)">5 km</button>
          </div>
        </div>
        <pre id="sqlBnCode" class="mono" style="background:#163336;color:#E3F6F5;padding:10px 12px;border-radius:8px;font-size:11px;overflow:auto;margin:0 0 10px 0;white-space:pre-wrap;">SELECT kode_bottleneck, nama_lokasi, kecamatan, delay_menit, jarak_m
FROM fn_bottleneck_sekitar_titik(112.752100, -7.257500, 3000);</pre>
        <div class="table-wrap" style="max-height:240px;overflow-y:auto;background:#FFFFFF;border-radius:8px;border:1px solid var(--color-border-subtle);">
          <table>
            <thead><tr><th>#</th><th>KODE</th><th>LOKASI</th><th>KECAMATAN</th><th>DELAY</th><th>JARAK</th></tr></thead>
            <tbody id="sqlBnBody"><tr><td colspan="6" style="color:var(--color-text-muted);">Klik peta untuk memuat hasil query.</td></tr></tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
  <div class="card">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;flex-wrap:wrap;gap:8px;">
      <h3 style="color:var(--color-deep-teal);">Hasil Prioritas Rumah Sakit</h3>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button class="btn btn-inst" style="padding:6px 12px;font-size:12px;" onclick="const p=document.getElementById('petaSqlPanel');p.style.display=p.style.display==='none'?'block':'none';">Query &amp; Hasil PostGIS</button>
        <button class="btn btn-outline" style="padding:6px 12px;font-size:12px;" onclick="recomputeCurrent(null)">Reset ke RS Terdekat</button>
      </div>
    </div>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>#</th><th>NAMA RUMAH SAKIT</th><th>KELAS / JENIS</th><th>JARAK JALAN</th><th>ESTIMASI WAKTU</th><th>HAMBATAN REL</th><th>PRIORITAS</th><th>AKSI</th></tr>
        </thead>
        <tbody id="priorityTableBody">
          <tr><td colspan="8" style="color:var(--color-text-muted);">Klik peta atau aktifkan lokasi untuk melihat peringkat prioritas RS.</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>
{% endblock %}
{% block scripts %}
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
  const PAYLOAD = {{ map_payload | tojson }};
  const map = L.map('map').setView(PAYLOAD.center, PAYLOAD.zoom);
  const tileLayers = {};
  PAYLOAD.basemaps.forEach((bm, idx) => {
    tileLayers[bm.id] = L.tileLayer(bm.url, { attribution: bm.attribution });
    if (idx === 0) tileLayers[bm.id].addTo(map);
  });
  let currentBm = PAYLOAD.basemaps[0].id;
  let currentBmName = PAYLOAD.basemaps[0].name;
  let activePoint = null;
  let activeTargetKode = null;

  function switchBasemap(id, btn) {
    if (tileLayers[currentBm]) map.removeLayer(tileLayers[currentBm]);
    tileLayers[id].addTo(map);
    currentBm = id;
    document.querySelectorAll('.bm-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const bm = PAYLOAD.basemaps.find(b => b.id === id);
    if (bm) { currentBmName = bm.name; document.getElementById('routeMeta').innerText = `Basemap: ${bm.name}`; }
  }

  map.createPane('paneKecamatan').style.zIndex = 410;
  map.createPane('paneBuffer').style.zIndex = 420;
  map.createPane('paneJalan').style.zIndex = 430;
  map.createPane('paneRoute').style.zIndex = 440;
  map.createPane('paneBottleneck').style.zIndex = 450;
  map.createPane('paneRs').style.zIndex = 460;

  const layers = {
    kecamatan: L.geoJSON(PAYLOAD.kecamatan, { pane: 'paneKecamatan', interactive: false, style: { color: '#195A5F', weight: 1, fillOpacity: 0.03, fillColor: '#12B8B0' } }).addTo(map),
    jalan: L.geoJSON(PAYLOAD.jaringan_jalan, {
      pane: 'paneJalan',
      interactive: false,
      style: (f) => {
        const k = f.properties.kelas_jalan || '';
        return (k.includes('Tol') || k.includes('Arteri') || k.includes('Nasional'))
          ? { color: '#334155', weight: 2.4, opacity: 0.85 }
          : { color: '#475569', weight: 1.3, opacity: 0.72 };
      }
    }).addTo(map),
    buffer: L.layerGroup().addTo(map),
    rs: L.layerGroup().addTo(map),
    bottleneck: L.layerGroup().addTo(map),
    route: L.layerGroup().addTo(map),
  };

  function formatTelp(t) {
    if (!t) return 'Tidak tersedia';
    const s = String(t).trim();
    return /^31\\d+$/.test(s) ? '(031) ' + s.slice(2) : s;
  }

  function buildHospitalTooltipHtml(props, evaluatedInfo = null) {
    const nama = props.nama_rs || 'Rumah Sakit';
    const tipe = props.tipe_rs || '-';
    const telp = formatTelp(props.telepon);
    const alamat = props.alamat || 'Kota Surabaya';
    const badgeColor = evaluatedInfo ? evaluatedInfo.zone_color : '#195A5F';
    const extra = evaluatedInfo
      ? `<div style="margin-top:6px;padding-top:6px;border-top:1px solid #E2DACF;font-size:11px;font-weight:700;color:${badgeColor};">${evaluatedInfo.zona} • ${evaluatedInfo.network_min} mnt (${evaluatedInfo.network_km} km)</div>`
      : '';
    const imgUrl = `https://tse2.mm.bing.net/th?q=${encodeURIComponent(nama + ' Surabaya')}&w=320&h=160&c=7&rs=1&p=0`;
    return `
      <div style="font-family:'Plus Jakarta Sans',sans-serif;">
        <div style="height:105px;background:#195A5F;position:relative;overflow:hidden;">
          <img src="${imgUrl}" alt="${nama}" style="width:100%;height:100%;object-fit:cover;display:block;" onerror="this.style.display='none';" />
          <span style="position:absolute;top:6px;right:8px;background:rgba(255,255,255,0.94);color:#195A5F;font-size:10px;font-weight:700;padding:2px 7px;border-radius:999px;">${tipe}</span>
        </div>
        <div style="padding:10px 12px;">
          <div style="font-size:13px;font-weight:700;color:#195A5F;line-height:1.25;margin-bottom:4px;">${nama}</div>
          <div style="font-size:11px;color:#5C7678;margin-bottom:3px;">&#128222; <span style="font-family:'JetBrains Mono',monospace;color:#1D1B17;">${telp}</span></div>
          <div style="font-size:11px;color:#5C7678;line-height:1.3;">&#128205; ${alamat}</div>
          ${extra}
        </div>
      </div>`;
  }

  function routeToHospital(kode) {
    if (!activePoint) activePoint = { lat: -7.2575, lon: 112.7521 };
    evaluatePoint(activePoint.lat, activePoint.lon, kode);
  }

  function renderHospitals(evaluated) {
    layers.rs.clearLayers();
    if (evaluated) {
      evaluated.forEach(h => {
        const m = L.circleMarker([h.lat, h.lon], {
          pane: 'paneRs',
          radius: (activeTargetKode === h.kode_rs) ? 9 : 7, color: '#FFFFFF',
          weight: (activeTargetKode === h.kode_rs) ? 3 : 2, fillColor: h.zone_color, fillOpacity: 0.95
        }).bindTooltip(buildHospitalTooltipHtml(h, h), { className: 'rs-tooltip', direction: 'top', offset: [0, -6], opacity: 1 });
        m.on('click', (ev) => { L.DomEvent.stopPropagation(ev); routeToHospital(h.kode_rs); });
        m.addTo(layers.rs);
      });
    } else {
      L.geoJSON(PAYLOAD.rumah_sakit, {
        pointToLayer: (f, latlng) => {
          const m = L.circleMarker(latlng, { pane: 'paneRs', radius: 6.5, color: '#FFFFFF', weight: 2, fillColor: '#195A5F', fillOpacity: 0.92 })
            .bindTooltip(buildHospitalTooltipHtml(f.properties, null), { className: 'rs-tooltip', direction: 'top', offset: [0, -6], opacity: 1 });
          m.on('click', (ev) => { L.DomEvent.stopPropagation(ev); routeToHospital(f.properties.kode_rs); });
          return m;
        }
      }).addTo(layers.rs);
    }
  }

  function renderGradientBuffer(lat, lon) {
    layers.buffer.clearLayers();
    [{ r: 9000, color: '#DC2626', op: 0.08 }, { r: 6500, color: '#F97316', op: 0.10 }, { r: 4000, color: '#EAB308', op: 0.13 }, { r: 2000, color: '#16A34A', op: 0.18 }]
      .forEach(rg => L.circle([lat, lon], { pane: 'paneBuffer', radius: rg.r, color: rg.color, weight: 1.2, opacity: 0.6, fillColor: rg.color, fillOpacity: rg.op, interactive: false }).addTo(layers.buffer));
  }

  renderHospitals(null);
  PAYLOAD.bottlenecks.forEach(bn => {
    L.circleMarker([bn.lat, bn.lon], { pane: 'paneBottleneck', radius: 6, color: '#FFFFFF', weight: 2, fillColor: '#BA3C28', fillOpacity: 0.95 })
      .bindTooltip(`${bn.nama} (+${bn.delay_menit}m)`).addTo(layers.bottleneck);
  });

  function toggleLayer(name, visible) { if (visible) layers[name].addTo(map); else map.removeLayer(layers[name]); }

  async function evaluatePoint(lat, lon, targetKode = null) {
    activePoint = { lat, lon };
    activeTargetKode = targetKode;
    const detour = document.getElementById('detourCheck').checked;
    let url = `/api/route?lat=${lat}&lon=${lon}&detour=${detour}`;
    if (targetKode) url += `&target_kode=${encodeURIComponent(targetKode)}`;
    const res = await fetch(url);
    const data = await res.json();

    renderGradientBuffer(lat, lon);
    layers.route.clearLayers();
    L.circleMarker([lat, lon], { pane: 'paneRoute', radius: 8, color: '#FFFFFF', weight: 2, fillColor: '#BA3C28', fillOpacity: 1, interactive: false }).addTo(layers.route);
    if (data.route_latlon && data.route_latlon.length) {
      L.polyline(data.route_latlon, { pane: 'paneRoute', color: '#16A34A', weight: 5, opacity: 0.95, interactive: false }).addTo(layers.route);
    }
    renderHospitals(data.hospitals);
    if (data.conditions) {
      document.getElementById('liveCondText').innerText = `${data.conditions.waktu_lokal} • ${data.conditions.traffic_label} • ${data.conditions.weather_label}`;
    }
    refreshSqlPanels(lat, lon);
    const best = data.recommended_hospital;
    if (best) {
      const prefix = data.is_custom_target ? 'Rute Pilihan' : 'RS Terdekat';
      document.getElementById('routeHeadline').innerText = `${prefix}: ${best.nama_rs} — ${best.network_min} mnt (${best.network_km} km)`;
      const pgInfo = data.postgis_analysis ? ` | PostGIS 5km: ${data.postgis_analysis.radius_5km_rs_count} RS, 3km: ${data.postgis_analysis.radius_3km_bottleneck_count} rel` : '';
      document.getElementById('routeMeta').innerText = `Basemap: ${currentBmName} | ${data.routing_source} | ${best.bottleneck_terdekat}${pgInfo}`;
      const badge = document.getElementById('routeZoneBadge');
      badge.innerText = best.zona.toUpperCase();
      badge.style.background = best.zone_color;
      badge.style.color = '#FFFFFF';
    }
    document.getElementById('priorityTableBody').innerHTML = data.hospitals.slice(0, 15).map((h, idx) => `
      <tr>
        <td class="mono">${idx + 1}</td><td><strong>${h.nama_rs}</strong></td><td>${h.tipe_rs}</td>
        <td class="mono">${h.network_km} km</td><td class="mono"><b>${h.network_min} mnt</b></td>
        <td>${h.bottleneck_terdekat}</td>
        <td><span class="badge" style="background:${h.zone_color};color:#fff;">${h.zona}</span></td>
        <td><button class="btn btn-primary" style="padding:5px 10px;font-size:11px;" onclick="routeToHospital('${h.kode_rs}')">Rute ke RS</button></td>
      </tr>`).join('');
  }

  let sqlRsRadius = 5000;
  let sqlBnRadius = 3000;

  function _setRadBtnActive(cls, val) {
    document.querySelectorAll('.' + cls).forEach(b => {
      const on = Number(b.getAttribute('data-r')) === val;
      b.classList.toggle('btn-primary', on);
      b.classList.toggle('btn-outline', !on);
    });
  }

  function setSqlRsRadius(r, btn) {
    sqlRsRadius = r;
    _setRadBtnActive('rs-rad-btn', r);
    const pt = activePoint || { lat: -7.2575, lon: 112.7521 };
    loadSqlRs(pt.lat, pt.lon, r);
  }

  function setSqlBnRadius(r, btn) {
    sqlBnRadius = r;
    _setRadBtnActive('bn-rad-btn', r);
    const pt = activePoint || { lat: -7.2575, lon: 112.7521 };
    loadSqlBn(pt.lat, pt.lon, r);
  }

  async function loadSqlRs(lat, lon, r) {
    document.getElementById('sqlRsCode').innerText = `SELECT kode_rs, nama_rs, tipe_rs, alamat, telepon, jarak_m\nFROM fn_rs_dalam_radius(${lon.toFixed(6)}, ${lat.toFixed(6)}, ${r});`;
    const res = await fetch(`/api/analisis/radius-rs?lat=${lat}&lon=${lon}&radius_m=${r}`);
    const d = await res.json();
    const rows = d.rows || [];
    document.getElementById('sqlRsCount').innerText = `(${rows.length} RS)`;
    document.getElementById('sqlRsBody').innerHTML = rows.length
      ? rows.map((x, i) => `<tr><td class="mono">${i + 1}</td><td class="mono" style="white-space:nowrap;">${x.kode_rs}</td><td><strong>${x.nama_rs}</strong></td><td>${x.tipe_rs}</td><td class="mono" style="white-space:nowrap;">${x.jarak_m.toLocaleString('en-US')} m</td><td><button class="btn btn-primary" style="padding:3px 9px;font-size:11px;" onclick="routeToHospital('${x.kode_rs}')">Rute</button></td></tr>`).join('')
      : '<tr><td colspan="6" style="color:var(--color-text-muted);">Tidak ada rumah sakit dalam radius ini.</td></tr>';
  }

  async function loadSqlBn(lat, lon, r) {
    document.getElementById('sqlBnCode').innerText = `SELECT kode_bottleneck, nama_lokasi, kecamatan, delay_menit, jarak_m\nFROM fn_bottleneck_sekitar_titik(${lon.toFixed(6)}, ${lat.toFixed(6)}, ${r});`;
    const res = await fetch(`/api/analisis/bottleneck-sekitar?lat=${lat}&lon=${lon}&radius_m=${r}`);
    const d = await res.json();
    const rows = d.rows || [];
    document.getElementById('sqlBnCount').innerText = `(${rows.length} titik)`;
    document.getElementById('sqlBnBody').innerHTML = rows.length
      ? rows.map((x, i) => `<tr><td class="mono">${i + 1}</td><td class="mono" style="white-space:nowrap;">${x.kode_bottleneck}</td><td><strong>${x.nama_lokasi}</strong></td><td>${x.kecamatan || '-'}</td><td class="mono" style="white-space:nowrap;">+${x.delay_menit} mnt</td><td class="mono" style="white-space:nowrap;">${x.jarak_m.toLocaleString('en-US')} m</td></tr>`).join('')
      : '<tr><td colspan="6" style="color:var(--color-text-muted);">Tidak ada titik bottleneck rel KA dalam radius ini.</td></tr>';
  }

  function refreshSqlPanels(lat, lon) {
    document.getElementById('sqlPanelCoords').innerText = `Titik Aktif: ${lat.toFixed(5)}, ${lon.toFixed(5)}`;
    loadSqlRs(lat, lon, sqlRsRadius);
    loadSqlBn(lat, lon, sqlBnRadius);
  }

  function recomputeCurrent(overrideTarget) {
    if (!activePoint) return;
    evaluatePoint(activePoint.lat, activePoint.lon, (overrideTarget === null) ? null : activeTargetKode);
  }

  function downloadActiveMapPdf() {
    const params = new URLSearchParams({
      basemap: currentBm,
      show_kec: map.hasLayer(layers.kecamatan),
      show_jalan: map.hasLayer(layers.jalan),
      show_rs: map.hasLayer(layers.rs),
      show_buffer: map.hasLayer(layers.buffer),
      show_bn: map.hasLayer(layers.bottleneck),
      detour: document.getElementById('detourCheck').checked,
    });
    if (activePoint) {
      params.set('lat', activePoint.lat);
      params.set('lon', activePoint.lon);
    }
    if (activeTargetKode) {
      params.set('target_kode', activeTargetKode);
    }
    window.location.href = `/api/export/pdf?${params.toString()}`;
  }
  function useMyLocation() {
    if (!navigator.geolocation) return;
    navigator.geolocation.getCurrentPosition((pos) => {
      map.setView([pos.coords.latitude, pos.coords.longitude], 13);
      evaluatePoint(pos.coords.latitude, pos.coords.longitude, null);
    });
  }
  function toggleLayerPanel(forceOpen) {
    const body = document.getElementById('layerPanelBody');
    const panel = document.getElementById('layerPanel');
    const lbl = document.getElementById('layerPanelToggle');
    const willOpen = (forceOpen !== undefined) ? forceOpen : (body.style.display === 'none');
    body.style.display = willOpen ? 'block' : 'none';
    lbl.innerHTML = willOpen ? '&#10005;' : '+';
    panel.style.width = willOpen ? '' : 'auto';
  }
  if (window.innerWidth <= 768 || document.body.classList.contains('mobile-mode')) {
    toggleLayerPanel(false);
  }
  map.on('click', (e) => evaluatePoint(e.latlng.lat, e.latlng.lng, null));
  useMyLocation();
</script>
{% endblock %}""",

    "dashboard.html": """{% extends "base.html" %}
{% block content %}
<div class="content">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
    <span class="badge badge-safe">{{ total_kecamatan }} Kecamatan &bull; {{ total_rs }} Rumah Sakit Kemenkes</span>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <button class="btn btn-outline" onclick="const p=document.getElementById('dashSqlPanel');p.style.display=p.style.display==='none'?'block':'none';">Query SQL</button>
      <a href="/api/export/pdf" class="btn btn-outline">Cetak Peta Kartografi A3 (PDF)</a>
      <a href="/api/export/csv" class="btn btn-inst">Ekspor CSV</a>
      <a href="/api/export/geojson" class="btn btn-primary">Ekspor GeoJSON</a>
    </div>
  </div>
  <div id="dashSqlPanel" class="card" style="display:none;">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:12px;">
      <h3 style="color:var(--color-deep-teal);margin:0;">Query PostGIS Dashboard Persebaran Layanan</h3>
      <div style="display:flex;align-items:center;gap:8px;">
        <span class="badge badge-safe">{{ db_status }} &bull; {{ total_kecamatan }} kecamatan</span>
        <button class="btn btn-outline" style="padding:4px 10px;font-size:11px;" onclick="document.getElementById('dashSqlPanel').style.display='none';">Tutup</button>
      </div>
    </div>
    <pre class="mono" style="background:#163336;color:#E3F6F5;padding:12px 14px;border-radius:8px;font-size:12px;overflow:auto;margin:0 0 10px 0;white-space:pre-wrap;">SELECT kode_kecamatan, nama_kecamatan, luas_ha, jumlah_faskes, status_zona, zone_color
FROM fn_disparity_kecamatan();</pre>
    <div style="font-size:12px;color:var(--color-text-muted);">
      Fungsi <code>fn_disparity_kecamatan()</code> menggabungkan <code>wilayah_kecamatan</code> dan <code>rumah_sakit</code> memakai <code>ST_Intersects(k.geom, r.geom)</code> serta menghitung luas <code>ST_Area(k.geom) / 10000.0</code>.
    </div>
  </div>
  <div class="grid-4">
    <div class="card kpi-card"><div class="kpi-label">TOTAL RS KEMENKES</div><div class="kpi-value mono">{{ total_rs }}</div></div>
    <div class="card kpi-card" style="border-top-color:#16A34A;"><div class="kpi-label">KECAMATAN AMAN (&ge;2 RS)</div><div class="kpi-value mono" style="color:#16A34A;">{{ safe_count }}</div></div>
    <div class="card kpi-card" style="border-top-color:#EAB308;"><div class="kpi-label">RISIKO SEDANG (1 RS)</div><div class="kpi-value mono" style="color:#EAB308;">{{ warn_count }}</div></div>
    <div class="card kpi-card" style="border-top-color:#DC2626;"><div class="kpi-label">RISIKO TINGGI (0 RS)</div><div class="kpi-value mono" style="color:#DC2626;">{{ fatal_count }}</div></div>
  </div>
  {% set tot_k = total_kecamatan if total_kecamatan > 0 else 1 %}
  {% set p_safe = (safe_count * 100.0 / tot_k) %}
  {% set p_warn = (warn_count * 100.0 / tot_k) %}
  {% set p_fatal = (fatal_count * 100.0 / tot_k) %}
  <div class="card">
    <h3 style="color:var(--color-deep-teal);margin-bottom:14px;">Statistik Persentase Zonasi Kecamatan</h3>
    <div style="display:flex;align-items:center;gap:28px;flex-wrap:wrap;">
      <div style="position:relative;width:168px;height:168px;border-radius:50%;flex-shrink:0;background:conic-gradient(#16A34A 0% {{ '%.2f'|format(p_safe) }}%, #EAB308 {{ '%.2f'|format(p_safe) }}% {{ '%.2f'|format(p_safe + p_warn) }}%, #DC2626 {{ '%.2f'|format(p_safe + p_warn) }}% 100%);display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(25,90,95,0.12);">
        <div style="width:104px;height:104px;border-radius:50%;background:#FFFFFF;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;">
          <div class="mono" style="font-size:22px;font-weight:700;color:var(--color-deep-teal);line-height:1;">{{ total_kecamatan }}</div>
          <div style="font-size:11px;color:var(--color-text-muted);margin-top:2px;">Kecamatan</div>
        </div>
      </div>
      <div style="flex:1;min-width:230px;display:flex;flex-direction:column;gap:12px;">
        <div>
          <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:4px;">
            <span style="display:inline-flex;align-items:center;gap:7px;font-weight:600;"><span style="width:10px;height:10px;border-radius:50%;background:#16A34A;display:inline-block;"></span> Aman (&ge;2 RS)</span>
            <span class="mono" style="font-weight:700;color:#16A34A;">{{ safe_count }} kec ({{ '%.1f'|format(p_safe) }}%)</span>
          </div>
          <div style="height:8px;background:var(--color-surface-low);border-radius:999px;overflow:hidden;"><div style="height:100%;width:{{ '%.2f'|format(p_safe) }}%;background:#16A34A;border-radius:999px;"></div></div>
        </div>
        <div>
          <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:4px;">
            <span style="display:inline-flex;align-items:center;gap:7px;font-weight:600;"><span style="width:10px;height:10px;border-radius:50%;background:#EAB308;display:inline-block;"></span> Risiko Sedang (1 RS)</span>
            <span class="mono" style="font-weight:700;color:#CA8A04;">{{ warn_count }} kec ({{ '%.1f'|format(p_warn) }}%)</span>
          </div>
          <div style="height:8px;background:var(--color-surface-low);border-radius:999px;overflow:hidden;"><div style="height:100%;width:{{ '%.2f'|format(p_warn) }}%;background:#EAB308;border-radius:999px;"></div></div>
        </div>
        <div>
          <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:4px;">
            <span style="display:inline-flex;align-items:center;gap:7px;font-weight:600;"><span style="width:10px;height:10px;border-radius:50%;background:#DC2626;display:inline-block;"></span> Risiko Tinggi (0 RS)</span>
            <span class="mono" style="font-weight:700;color:#DC2626;">{{ fatal_count }} kec ({{ '%.1f'|format(p_fatal) }}%)</span>
          </div>
          <div style="height:8px;background:var(--color-surface-low);border-radius:999px;overflow:hidden;"><div style="height:100%;width:{{ '%.2f'|format(p_fatal) }}%;background:#DC2626;border-radius:999px;"></div></div>
        </div>
      </div>
    </div>
  </div>
  <div class="card">
    <h3 style="color:var(--color-deep-teal);margin-bottom:12px;">Sebaran Rumah Sakit per Kecamatan</h3>
    <div class="table-wrap">
      <table>
        <thead><tr><th>KODE KECAMATAN</th><th>KECAMATAN</th><th>LUAS (HA)</th><th>JUMLAH RS</th><th>STATUS</th></tr></thead>
        <tbody>
          {% for row in disparity_rows %}
          <tr>
            <td class="mono">{{ row.kode_kecamatan }}</td><td><strong>{{ row.nama_kecamatan }}</strong></td>
            <td class="mono">{{ row.luas_ha }}</td><td class="mono">{{ row.jumlah_faskes }}</td>
            <td><span class="badge" style="background:{{ row.zone_color }};color:#fff;min-width:112px;text-align:center;display:inline-block;">{{ row.status_zona }}</span></td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </div>
</div>
{% endblock %}""",

    "katalog.html": """{% extends "base.html" %}
{% block content %}
<div class="content">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
    <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
      <span id="katalogCountBadge" class="badge badge-safe">{{ rs_features | length }} Rumah Sakit (Data Kemenkes RI)</span>
      <select id="kelasFilter" onchange="filterKatalogKelas()" style="padding:7px 12px;border-radius:8px;border:1px solid var(--color-border-strong);font-size:12px;font-weight:600;color:var(--color-deep-teal);background:#FFFFFF;cursor:pointer;">
        <option value="ALL">Semua Kelas (All)</option>
        <option value="Kelas A">Kelas A</option>
        <option value="Kelas B">Kelas B</option>
        <option value="Kelas C">Kelas C</option>
        <option value="Kelas D">Kelas D</option>
        <option value="Kelas Non Kelas">Non Kelas</option>
      </select>
    </div>
    <a href="/api/export/rs-csv" class="btn btn-inst">Unduh CSV</a>
  </div>
  <div class="card">
    <div class="table-wrap">
      <table>
        <thead><tr><th>KODE</th><th>NAMA RUMAH SAKIT</th><th>KELAS / JENIS</th><th>ALAMAT</th><th>TELEPON</th><th>KOORDINAT</th></tr></thead>
        <tbody id="katalogTableBody">
          {% for f in rs_features %}
          <tr data-kelas="{{ f.properties.tipe_rs }}">
            <td class="mono" style="white-space:nowrap;">{{ f.properties.kode_rs }}</td><td><strong>{{ f.properties.nama_rs }}</strong></td>
            <td>{{ f.properties.tipe_rs }}</td><td>{{ f.properties.alamat }}</td>
            <td class="mono">{{ f.properties.telepon }}</td><td class="mono">{{ f.geometry.coordinates[1] }}, {{ f.geometry.coordinates[0] }}</td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </div>
</div>
{% endblock %}
{% block scripts %}
<script>
  function filterKatalogKelas() {
    const val = document.getElementById('kelasFilter').value;
    const rows = document.querySelectorAll('#katalogTableBody tr');
    let shown = 0;
    rows.forEach(tr => {
      const k = tr.getAttribute('data-kelas') || '';
      const ok = (val === 'ALL') || k.startsWith(val);
      tr.style.display = ok ? '' : 'none';
      if (ok) shown++;
    });
    document.getElementById('katalogCountBadge').innerText = `${shown} Rumah Sakit (Data Kemenkes RI)`;
  }
</script>
{% endblock %}""",

    "wms_wfs.html": """{% extends "base.html" %}
{% block content %}
<div class="content">
  <div class="grid-2" style="align-items:start;">
    <div class="card" style="align-self:start;">
      <h3 style="color:var(--color-deep-teal);margin-bottom:12px;">Endpoint GeoServer WMS / WFS Terpublikasi</h3>
      <div style="display:flex;flex-direction:column;gap:12px;">
        <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;display:flex;justify-content:space-between;align-items:center;gap:10px;">
          <div style="min-width:0;">
            <div class="mono" style="font-size:11px;font-weight:700;color:var(--color-deep-teal);">Layanan WMS (Web Map Service)</div>
            <div id="wmsUrlText" class="mono" style="font-size:13px;word-break:break-all;margin-top:4px;color:var(--color-deep-teal);">{{ geoserver_url }}/wms</div>
          </div>
          <button class="btn btn-inst" style="padding:6px 12px;font-size:11px;flex-shrink:0;" onclick="copyEndpoint('wmsUrlText', this)">Copy</button>
        </div>
        <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;display:flex;justify-content:space-between;align-items:center;gap:10px;">
          <div style="min-width:0;">
            <div class="mono" style="font-size:11px;font-weight:700;color:var(--color-deep-teal);">Layanan WFS (Web Feature Service)</div>
            <div id="wfsUrlText" class="mono" style="font-size:13px;word-break:break-all;margin-top:4px;color:var(--color-deep-teal);">{{ geoserver_url }}/wfs</div>
          </div>
          <button class="btn btn-inst" style="padding:6px 12px;font-size:11px;flex-shrink:0;" onclick="copyEndpoint('wfsUrlText', this)">Copy</button>
        </div>
      </div>
    </div>
    <div class="card" style="background:#163336;color:#E3F6F5;">
      <h3 style="color:#94CFD5;margin-bottom:10px;">Preview Payload GeoJSON (Sampel 2 Fitur RS)</h3>
      <pre class="mono" style="font-size:12px;overflow:auto;max-height:420px;">{{ sample_geojson }}</pre>
    </div>
  </div>
</div>
{% endblock %}
{% block scripts %}
<script>
  function copyEndpoint(elId, btn) {
    const txt = document.getElementById(elId).innerText.trim();
    navigator.clipboard.writeText(txt).then(() => {
      const old = btn.innerText;
      btn.innerText = 'Tersalin!';
      setTimeout(() => { btn.innerText = old; }, 1500);
    });
  }
</script>
{% endblock %}""",

    "tentang.html": """{% extends "base.html" %}
{% block content %}
<div class="content">
  <div class="card" style="background:var(--color-deep-teal);color:#FFFFFF;">
    <div class="mono" style="font-size:11px;color:#94CFD5;font-weight:700;">TUGAS BESAR INFRASTRUKTUR INFORMASI GEOSPASIAL (IIG)</div>
    <h2 style="font-size:24px;margin:6px 0 8px;">GeoMedis Surabaya</h2>
    <p style="font-size:14px;color:#D7ECEE;text-align:justify;">
      GeoMedis Surabaya adalah sistem informasi geografis berbasis web (WebGIS) yang mengintegrasikan PostgreSQL/PostGIS, layanan OGC GeoServer (WMS/WFS), dan analisis rute jaringan jalan untuk memetakan aksesibilitas rumah sakit, titik hambatan perlintasan rel sebidang, serta ketimpangan fasilitas kesehatan di Kota Surabaya.
    </p>
  </div>
  <div class="grid-3">
    <div class="card"><span class="badge badge-safe">SDG 3</span><h3 style="color:var(--color-deep-teal);margin:10px 0 6px;">Good Health &amp; Well-Being</h3><p style="font-size:13px;color:var(--color-text-muted);">Mempercepat waktu tanggap darurat medis menuju RS Rujukan.</p></div>
    <div class="card"><span class="badge badge-warn">SDG 9</span><h3 style="color:var(--color-deep-teal);margin:10px 0 6px;">Industry, Innovation &amp; Infrastructure</h3><p style="font-size:13px;color:var(--color-text-muted);">Interoperabilitas OGC WMS/WFS dan rute jaringan jalan riil.</p></div>
    <div class="card"><span class="badge badge-fatal">SDG 11</span><h3 style="color:var(--color-deep-teal);margin:10px 0 6px;">Sustainable Cities &amp; Communities</h3><p style="font-size:13px;color:var(--color-text-muted);">Mengurangi ketimpangan akses fasilitas kesehatan antar-kecamatan.</p></div>
  </div>
  <div class="card">
    <h3 style="color:var(--color-deep-teal);margin-bottom:10px;">Kontributor</h3>
    <div class="grid-2">
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;">
        <div style="font-weight:700;color:var(--color-deep-teal);">Yurizka Salsabillah</div>
        <div class="mono" style="font-size:12px;color:var(--color-text-muted);margin-top:2px;">NRP 5016241034</div>
      </div>
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;">
        <div style="font-weight:700;color:var(--color-deep-teal);">Aisha Clarissa Suwono</div>
        <div class="mono" style="font-size:12px;color:var(--color-text-muted);margin-top:2px;">NRP 5016241053</div>
      </div>
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;">
        <div style="font-weight:700;color:var(--color-deep-teal);">Devya Laksmi Wardhani</div>
        <div class="mono" style="font-size:12px;color:var(--color-text-muted);margin-top:2px;">NRP 5016241075</div>
      </div>
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;">
        <div style="font-weight:700;color:var(--color-deep-teal);">Avisa Azalia</div>
        <div class="mono" style="font-size:12px;color:var(--color-text-muted);margin-top:2px;">NRP 5016241098</div>
      </div>
    </div>
  </div>
  <div class="card">
    <h3 style="color:var(--color-deep-teal);margin-bottom:10px;">Metadata Dataset Spasial yang Digunakan</h3>
    <div style="overflow:auto;">
      <table>
        <thead>
          <tr><th>Nama Layer / Tabel</th><th>Tipe Geometri</th><th>Jumlah Fitur</th><th>CRS (Simpan &rarr; Peta)</th><th>Sumber Instansi</th><th>Fungsi dalam Analisis</th><th style="text-align:center;">Unduh Data</th></tr>
        </thead>
        <tbody>
          {% for d in dataset_metadata %}
          <tr>
            <td class="mono"><strong>{{ d.layer }}</strong></td>
            <td>{{ d.tipe }}</td>
            <td class="mono">{{ d.jumlah }}</td>
            <td class="mono">{{ d.crs }}</td>
            <td>{{ d.sumber }}</td>
            <td style="text-align:justify;">{{ d.fungsi }}</td>
            <td style="text-align:center;"><a href="{{ d.download_url }}" class="btn btn-inst" style="padding:5px 10px;font-size:11px;white-space:nowrap;">Unduh GeoJSON</a></td>
          </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </div>
  <div class="card">
    <h3 style="color:var(--color-deep-teal);margin-bottom:10px;">3 Query Analisis Spasial PostGIS di Aplikasi</h3>
    <div class="grid-3">
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;display:flex;flex-direction:column;justify-content:space-between;gap:8px;">
        <div>
          <div class="mono" style="font-size:12px;font-weight:700;color:var(--color-deep-teal);">1. fn_disparity_kecamatan()</div>
          <p style="font-size:13px;color:var(--color-text-muted);margin-top:4px;text-align:justify;">Menggunakan <code>ST_Area</code> &amp; <code>ST_Intersects</code> untuk menghitung luas kecamatan (Ha), jumlah RS, dan klasifikasi zona ketimpangan.</p>
        </div>
        <button class="btn btn-inst" style="padding:5px 10px;font-size:11px;align-self:flex-start;" onclick="toggleTentangSql('sqlQ1', this)">Lihat SQL</button>
        <pre id="sqlQ1" class="mono" style="display:none;background:#163336;color:#E3F6F5;padding:10px;border-radius:6px;font-size:11px;overflow:auto;margin:0;white-space:pre-wrap;">SELECT k.kode_kecamatan, k.nama_kecamatan,
  ROUND((ST_Area(k.geom)/10000.0)::numeric, 2) AS luas_ha,
  COUNT(r.id) AS jumlah_faskes,
  CASE WHEN COUNT(r.id)>=2 THEN 'Aman'
       WHEN COUNT(r.id)=1 THEN 'Risiko Sedang'
       ELSE 'Risiko Tinggi' END AS status_zona
FROM wilayah_kecamatan k
LEFT JOIN rumah_sakit r ON ST_Intersects(k.geom, r.geom)
GROUP BY k.id, k.kode_kecamatan, k.nama_kecamatan;</pre>
      </div>
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;display:flex;flex-direction:column;justify-content:space-between;gap:8px;">
        <div>
          <div class="mono" style="font-size:12px;font-weight:700;color:var(--color-deep-teal);">2. fn_rs_dalam_radius()</div>
          <p style="font-size:13px;color:var(--color-text-muted);margin-top:4px;text-align:justify;">Menggunakan <code>ST_DWithin</code>, <code>ST_Distance</code>, &amp; <code>ST_Transform</code> untuk mencari RS dalam radius 5 km dari titik klik insiden.</p>
        </div>
        <button class="btn btn-inst" style="padding:5px 10px;font-size:11px;align-self:flex-start;" onclick="toggleTentangSql('sqlQ2', this)">Lihat SQL</button>
        <pre id="sqlQ2" class="mono" style="display:none;background:#163336;color:#E3F6F5;padding:10px;border-radius:6px;font-size:11px;overflow:auto;margin:0;white-space:pre-wrap;">SELECT r.kode_rs, r.nama_rs, r.tipe_rs,
  ROUND(ST_Distance(r.geom,
    ST_Transform(ST_SetSRID(ST_MakePoint(p_lon, p_lat), 4326), 32749)
  )::numeric, 1) AS jarak_m
FROM rumah_sakit r
WHERE ST_DWithin(r.geom,
  ST_Transform(ST_SetSRID(ST_MakePoint(p_lon, p_lat), 4326), 32749),
  p_radius_m)
ORDER BY jarak_m ASC;</pre>
      </div>
      <div style="background:var(--color-surface-low);padding:12px;border-radius:8px;display:flex;flex-direction:column;justify-content:space-between;gap:8px;">
        <div>
          <div class="mono" style="font-size:12px;font-weight:700;color:var(--color-deep-teal);">3. fn_bottleneck_sekitar_titik()</div>
          <p style="font-size:13px;color:var(--color-text-muted);margin-top:4px;text-align:justify;">Menggunakan <code>ST_DWithin</code> &amp; <code>ST_Distance</code> untuk mendeteksi perlintasan rel KA rawan macet dalam radius 3 km.</p>
        </div>
        <button class="btn btn-inst" style="padding:5px 10px;font-size:11px;align-self:flex-start;" onclick="toggleTentangSql('sqlQ3', this)">Lihat SQL</button>
        <pre id="sqlQ3" class="mono" style="display:none;background:#163336;color:#E3F6F5;padding:10px;border-radius:6px;font-size:11px;overflow:auto;margin:0;white-space:pre-wrap;">SELECT b.kode_bottleneck, b.nama_lokasi, b.delay_menit,
  ROUND(ST_Distance(b.geom,
    ST_Transform(ST_SetSRID(ST_MakePoint(p_lon, p_lat), 4326), 32749)
  )::numeric, 1) AS jarak_m
FROM titik_bottleneck b
WHERE ST_DWithin(b.geom,
  ST_Transform(ST_SetSRID(ST_MakePoint(p_lon, p_lat), 4326), 32749),
  p_radius_m)
ORDER BY jarak_m ASC;</pre>
      </div>
    </div>
  </div>
</div>
{% endblock %}
{% block scripts %}
<script>
  function toggleTentangSql(id, btn) {
    const el = document.getElementById(id);
    const open = (el.style.display === 'none');
    el.style.display = open ? 'block' : 'none';
    btn.innerText = open ? 'Tutup SQL' : 'Lihat SQL';
  }
</script>
{% endblock %}""",
}

_JINJA_ENV = Environment(loader=DictLoader(TEMPLATES), autoescape=True)


def render_page(template_name: str, context: dict) -> str:
    return _JINJA_ENV.get_template(template_name).render(**context)
