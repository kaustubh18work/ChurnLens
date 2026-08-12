"""Single-tree production design system with system-aware Light/Dark theme.

The UI has ONE component tree. Theme changes only semantic CSS variables.
Default mode is System, following the OS/browser preference.
A single compact button cycles: System -> Light -> Dark -> System.
"""

LIGHT_VARS = r"""
:root {
  --tc-bg:#F5F7FB;
  --tc-surface:#FFFFFF;
  --tc-surface-2:#F8FAFC;
  --tc-surface-3:#EEF2F7;
  --tc-border:#D9E2EC;
  --tc-border-strong:#C7D2DE;
  --tc-text:#111827;
  --tc-text-2:#334155;
  --tc-muted:#64748B;
  --tc-faint:#94A3B8;
  --tc-primary:#4F46E5;
  --tc-primary-2:#7C3AED;
  --tc-primary-soft:#EEF2FF;
  --tc-input:#FFFFFF;
}
"""

DARK_VARS = r"""
:root {
  --tc-bg:#060A14;
  --tc-surface:#0C1322;
  --tc-surface-2:#111A2D;
  --tc-surface-3:#18243A;
  --tc-border:#2B3A54;
  --tc-border-strong:#40516D;
  --tc-text:#FFFFFF;
  --tc-text-2:#F1F5F9;
  --tc-muted:#CBD5E1;
  --tc-faint:#A8B5C7;
  --tc-primary:#7658FF;
  --tc-primary-2:#9B5CFF;
  --tc-primary-soft:#211A48;
  --tc-input:#0A1221;
}
"""

SYSTEM_VARS = r"""
:root {
  --tc-bg:#F5F7FB;
  --tc-surface:#FFFFFF;
  --tc-surface-2:#F8FAFC;
  --tc-surface-3:#EEF2F7;
  --tc-border:#D9E2EC;
  --tc-border-strong:#C7D2DE;
  --tc-text:#111827;
  --tc-text-2:#334155;
  --tc-muted:#64748B;
  --tc-faint:#94A3B8;
  --tc-primary:#4F46E5;
  --tc-primary-2:#7C3AED;
  --tc-primary-soft:#EEF2FF;
  --tc-input:#FFFFFF;
}
@media (prefers-color-scheme: dark) {
  :root {
    --tc-bg:#060A14;
    --tc-surface:#0C1322;
    --tc-surface-2:#111A2D;
    --tc-surface-3:#18243A;
    --tc-border:#2B3A54;
    --tc-border-strong:#40516D;
    --tc-text:#FFFFFF;
    --tc-text-2:#F1F5F9;
    --tc-muted:#CBD5E1;
    --tc-faint:#A8B5C7;
    --tc-primary:#7658FF;
    --tc-primary-2:#9B5CFF;
    --tc-primary-soft:#211A48;
    --tc-input:#0A1221;
  }
}
"""

COMMON_CSS = r"""
html, body {
  background:var(--tc-bg) !important;
  color:var(--tc-text) !important;
  color-scheme: light dark;
}

body {
  margin:0 !important;
  font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif !important;
}

.gradio-container {
  max-width:1500px !important;
  margin:0 auto !important;
  padding:16px 26px 36px !important;
  background:transparent !important;
  color:var(--tc-text) !important;
}

/* Only semantic text selectors; never blanket-style all div/span elements. */
.gradio-container label,
.gradio-container label span,
.gradio-container .label,
.gradio-container .block-title,
.gradio-container legend,
.gradio-container .info {
  color:var(--tc-text-2) !important;
}

.gradio-container input,
.gradio-container textarea,
.gradio-container select,
.gradio-container button,
.gradio-container [role="button"] {
  color:var(--tc-text) !important;
}

.gradio-container .tc-primary-btn,
.gradio-container .tc-primary-btn button,
.gradio-container .tc-primary-btn > button,
.gradio-container .tc-report-download {
  color:#FFFFFF !important;
}

.gradio-container p {
  color:var(--tc-text-2) !important;
}

.gradio-container input,
.gradio-container textarea,
.gradio-container select {
  color:var(--tc-text) !important;
  background:var(--tc-input) !important;
  border-color:var(--tc-border) !important;
}

.gradio-container input::placeholder,
.gradio-container textarea::placeholder {
  color:var(--tc-faint) !important;
}

.gradio-container .wrap,
.gradio-container .input-container {
  background:var(--tc-input) !important;
  color:var(--tc-text) !important;
  border-color:var(--tc-border) !important;
}

.gradio-container [role="listbox"],
.gradio-container [role="option"],
.gradio-container .options,
.gradio-container .dropdown-menu,
.gradio-container .dropdown-options {
  background:var(--tc-surface) !important;
  color:var(--tc-text) !important;
  border-color:var(--tc-border) !important;
}

.gradio-container [role="option"]:hover,
.gradio-container [role="option"][aria-selected="true"] {
  background:var(--tc-primary-soft) !important;
  color:var(--tc-text) !important;
}

.gradio-container .tabs > .tab-nav button {
  color:var(--tc-muted) !important;
  background:transparent !important;
  border:0 !important;
}

.gradio-container .tabs > .tab-nav button.selected {
  color:var(--tc-text) !important;
  background:var(--tc-primary-soft) !important;
}

/* Shared cards */
.tc-card,
.tc-system-panel,
.cr-panel,
.cr-result,
.cr-ready,
.cr-mini,
.cr-profile-block,
.cr-summary,
.cr-action {
  background:var(--tc-surface) !important;
  border-color:var(--tc-border) !important;
  color:var(--tc-text) !important;
}

.tc-card .tc-section-title,
.tc-card .tc-section-copy,
.tc-system-panel,
.tc-system-panel *,
.cr-heading h3,
.cr-ready h2,
.cr-result-title,
.cr-driver-card h4,
.cr-summary h4,
.cr-action h4,
.cr-mini b {
  color:var(--tc-text) !important;
}

.tc-section-copy,
.cr-copy,
.tc-kpi-label,
.cr-driver-top b {
  color:var(--tc-muted) !important;
}

.tc-kpi {
  background:var(--tc-surface-2) !important;
  border-color:var(--tc-border) !important;
}

.tc-kpi-value {
  color:var(--tc-text) !important;
}

/* Hero is intentionally identical in both themes and always uses white text. */
.tc-hero {
  position:relative;
  overflow:hidden;
  padding:32px 38px 30px;
  min-height:252px;
  border-radius:28px;
  color:#FFFFFF !important;
  background:
    radial-gradient(circle at 88% 15%,rgba(139,92,246,.60),transparent 27%),
    radial-gradient(circle at 63% 108%,rgba(79,70,229,.26),transparent 34%),
    linear-gradient(135deg,#07101F 0%,#111733 54%,#4F46E5 100%);
  box-shadow:0 24px 60px rgba(15,23,42,.23);
}

.tc-hero:before {
  content:"";
  position:absolute;
  width:430px;height:430px;
  right:-155px;top:-235px;
  border:1px solid rgba(255,255,255,.15);
  border-radius:50%;
  box-shadow:0 0 0 54px rgba(255,255,255,.035),0 0 0 108px rgba(255,255,255,.020);
  pointer-events:none;
}

.tc-hero-content { position:relative;z-index:3;max-width:820px; }

.tc-kicker {
  display:inline-flex;
  padding:7px 11px;
  border-radius:999px;
  border:1px solid rgba(255,255,255,.20);
  background:rgba(255,255,255,.10);
  color:#FFFFFF !important;
  font-size:10px;
  font-weight:900;
  letter-spacing:.15em;
}

.tc-title {
  margin:16px 0 8px;
  color:#FFFFFF !important;
  font-size:clamp(38px,5vw,62px);
  line-height:.98;
  letter-spacing:-.055em;
  font-weight:900;
}

.tc-title-accent { color:#BEA1FF !important; }

.tc-subtitle { max-width:770px;color:#FFFFFF !important;font-size:14px;line-height:1.62; }
.tc-pills { display:flex;flex-wrap:wrap;gap:8px;margin-top:19px; }
.tc-pill {
  padding:7px 11px;
  border-radius:999px;
  border:1px solid rgba(255,255,255,.16);
  background:rgba(255,255,255,.08);
  color:#FFFFFF !important;
  font-size:10px;
  font-weight:850;
}

/* Theme is controlled only by the operating-system/browser appearance. */

.tc-primary-btn {
  border:0 !important;
  border-radius:13px !important;
  min-height:50px !important;
  background:linear-gradient(135deg,var(--tc-primary),var(--tc-primary-2)) !important;
  color:#FFFFFF !important;
  font-weight:900 !important;
  box-shadow:0 12px 28px rgba(79,70,229,.24) !important;
}

.tc-secondary-btn {
  border:1px solid var(--tc-border) !important;
  border-radius:13px !important;
  min-height:50px !important;
  background:var(--tc-surface) !important;
  color:var(--tc-text) !important;
  font-weight:850 !important;
}

.tc-report-download {
  border:0 !important;
  border-radius:14px !important;
  min-height:54px !important;
  background:linear-gradient(135deg,var(--tc-primary),var(--tc-primary-2)) !important;
  color:#FFFFFF !important;
  font-weight:900 !important;
  box-shadow:0 12px 26px rgba(79,70,229,.22) !important;
}

.tc-report-download:hover { transform:translateY(-1px) !important; }

.tc-footer { text-align:center;color:var(--tc-faint) !important;font-size:10px;padding-top:24px; }

@media(max-width:950px){
  .gradio-container{padding:14px !important;}
  .tc-hero{padding:28px 22px 26px;}
  .tc-theme-row{top:14px !important;right:14px !important;}
}

@media(max-width:600px){
  .tc-title{font-size:38px;}
}
"""

BASE_CSS = SYSTEM_VARS + COMMON_CSS

SYSTEM_OVERRIDE = f"<style id='telco-theme-override'>{SYSTEM_VARS}{COMMON_CSS}</style>"
LIGHT_OVERRIDE = f"<style id='telco-theme-override'>{LIGHT_VARS}{COMMON_CSS}</style>"
DARK_OVERRIDE = f"<style id='telco-theme-override'>{DARK_VARS}{COMMON_CSS}</style>"

def get_risk_color(level: str) -> str:
    return {
        "Low":"#10B981","Watch":"#6366F1","Medium":"#F59E0B",
        "High":"#EF4444","Critical":"#DC2626"
    }.get(str(level).title(),"#64748B")

def theme_payload(mode: str):
    mode = str(mode).lower()
    if mode == "light":
        return LIGHT_OVERRIDE, "☀"
    if mode == "dark":
        return DARK_OVERRIDE, "☾"
    return SYSTEM_OVERRIDE, "◐"
