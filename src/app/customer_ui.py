
"""Customer Risk page — production UX."""

from __future__ import annotations

import html
import os
import tempfile
from pathlib import Path
from typing import Any, Callable

import gradio as gr


CUSTOMER_KEYS = [
    "gender", "SeniorCitizen", "Partner", "Dependents",
    "PhoneService", "MultipleLines", "InternetService",
    "OnlineSecurity", "OnlineBackup", "DeviceProtection",
    "TechSupport", "StreamingTV", "StreamingMovies",
    "Contract", "PaperlessBilling", "PaymentMethod",
    "tenure", "MonthlyCharges", "TotalCharges",
]

CSS = r"""
.tc-report-download {
  border:0 !important;
  border-radius:14px !important;
  min-height:54px !important;
  width:100% !important;
  margin-top:10px !important;
  background:linear-gradient(135deg,var(--tc-primary),var(--tc-primary-2)) !important;
  color:#FFFFFF !important;
  font-weight:900 !important;
  box-shadow:0 12px 26px rgba(79,70,229,.22) !important;
}
.tc-report-download:hover { transform:translateY(-1px) !important; }

.gradio-container .cr-page label,
.gradio-container .cr-page label span,
.gradio-container .cr-page .label,
.gradio-container .cr-page .block-title {
  color:var(--tc-text-2) !important;
}

.gradio-container .cr-page .wrap, .gradio-container .cr-page input, .gradio-container .cr-page select { color:var(--tc-text) !important; background:var(--tc-input) !important; border-color:var(--tc-border) !important; }

.cr-page { color:var(--tc-text) !important; }

.cr-panel,
.cr-result,
.cr-mini,
.cr-profile-block,
.cr-ready {
  background:var(--tc-surface) !important;
  border:1px solid var(--tc-border) !important;
  border-radius:18px !important;
  box-shadow:var(--tc-shadow);
  color:var(--tc-text) !important;
}

.cr-profile-block { padding:16px; margin-bottom:10px; }
.cr-panel { padding:16px; }

.cr-heading {
  display:flex;
  justify-content:space-between;
  align-items:flex-start;
  gap:12px;
  margin-bottom:12px;
}

.cr-eyebrow {
  color:var(--tc-faint);
  font-size:9px;
  font-weight:900;
  letter-spacing:.15em;
}

.cr-heading h3 {
  margin:4px 0 0;
  color:var(--tc-text);
  font-size:18px;
  font-weight:900;
}

.cr-copy {
  color:var(--tc-muted);
  font-size:11px;
  line-height:1.55;
}

.cr-section-label {
  display:flex;
  align-items:center;
  gap:8px;
  margin:12px 0 8px;
  color:var(--tc-text-2);
  font-size:10px;
  font-weight:900;
  letter-spacing:.08em;
  text-transform:uppercase;
}

.cr-section-label:before {
  content:"";
  width:7px;height:7px;border-radius:50%;
  background:linear-gradient(135deg,var(--tc-primary),var(--tc-primary-2));
  box-shadow:0 0 0 5px var(--tc-primary-soft);
}

.cr-ready { padding:22px; min-height:190px; display:flex; flex-direction:column; justify-content:center; }
.cr-ready h2 { margin:5px 0 8px; color:var(--tc-text); font-size:24px; letter-spacing:-.035em; }
.cr-ready p { margin:0; max-width:520px; color:var(--tc-muted); font-size:11px; line-height:1.6; }

.cr-result { padding:18px; }

.cr-assessment {
  display:grid;
  grid-template-columns:1.1fr .9fr;
  gap:22px;
  align-items:center;
}

.cr-gauge {
  --p:0%;
  --risk:#4f46e5;
  position:relative;
  width:190px;
  height:190px;
  margin:0 auto;
  border-radius:50%;
  display:grid;
  place-items:center;
  background:conic-gradient(from 215deg,var(--risk) var(--p),#273246 0);
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.04);
}

.cr-gauge:after {
  content:"";
  position:absolute;
  inset:16px;
  background:var(--tc-surface);
  border-radius:50%;
  box-shadow:0 8px 18px rgba(0,0,0,.12);
}

.cr-gauge-inner { position:relative; z-index:2; text-align:center; }
.cr-gauge-value { font-size:35px; font-weight:950; letter-spacing:-.055em; }
.cr-gauge-label { color:var(--tc-muted); font-size:9px; font-weight:800; }
.cr-gauge-threshold { margin-top:7px; color:var(--tc-faint); font-size:8px; }

.cr-result-title { font-size:22px; font-weight:900; letter-spacing:-.035em; }
.cr-risk-badge {
  display:inline-flex;
  padding:7px 9px;
  margin:9px 0 13px;
  border-radius:999px;
  border:1px solid currentColor;
  font-size:9px;
  font-weight:900;
  letter-spacing:.1em;
}

.cr-info-row {
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:8px;
}

.cr-mini {
  padding:12px;
  background:var(--tc-surface-2) !important;
  box-shadow:none !important;
}

.cr-mini span {
  display:block;
  color:var(--tc-faint);
  font-size:8px;
  font-weight:900;
  letter-spacing:.10em;
}

.cr-mini b {
  display:block;
  margin-top:5px;
  color:var(--tc-text);
  font-size:12px;
}

.cr-driver-grid {
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:10px;
  margin-top:10px;
}

.cr-driver-card { padding:15px; }

.cr-driver-card h4 {
  margin:4px 0 10px;
  color:var(--tc-text);
  font-size:14px;
}

.cr-driver {
  margin:10px 0;
}

.cr-driver-top {
  display:flex;
  justify-content:space-between;
  gap:10px;
  color:var(--tc-text-2);
  font-size:9px;
}

.cr-driver-top b { color:var(--tc-muted); font-size:8px; }

.cr-track {
  height:6px;
  margin-top:5px;
  border-radius:99px;
  background:var(--tc-surface-3);
  overflow:hidden;
}

.cr-bar { height:100%; border-radius:99px; }
.cr-bar-risk { background:linear-gradient(90deg,#fb7185,#ef4444); }
.cr-bar-safe { background:linear-gradient(90deg,#34d399,#10b981); }

.cr-summary-action {
  display:grid;
  grid-template-columns:1.25fr .75fr;
  gap:10px;
  margin-top:10px;
}

.cr-summary, .cr-action {
  padding:15px;
}

.cr-summary {
  border:1px solid #6366f144;
  background:linear-gradient(135deg,var(--tc-primary-soft),var(--tc-surface)) !important;
}

.cr-action {
  border:1px solid var(--tc-border);
  background:var(--tc-surface-2) !important;
}


/* Dark theme readability for every Customer Risk label and explanation. */
body.tc-dark .cr-page,
body.tc-dark .cr-page p,
body.tc-dark .cr-page span,
body.tc-dark .cr-page b,
body.tc-dark .cr-page strong,
body.tc-dark .cr-page h2,
body.tc-dark .cr-page h3,
body.tc-dark .cr-page h4 {
  color:#FFFFFF !important;
}

body.tc-dark .cr-copy,
body.tc-dark .cr-summary p,
body.tc-dark .cr-action p,
body.tc-dark .cr-gauge-label,
body.tc-dark .cr-driver-top b {
  color:#E2E8F0 !important;
}

body.tc-dark .cr-eyebrow,
body.tc-dark .cr-section-label {
  color:#C7D2E1 !important;
}

body.tc-dark .cr-mini span {
  color:#D5DEEA !important;
}

body.tc-dark .cr-driver-top {
  color:#FFFFFF !important;
}

body.tc-dark .cr-gauge-threshold {
  color:#D5DEEA !important;
}

body.tc-dark .cr-result-title,
body.tc-dark .cr-mini b {
  color:#FFFFFF !important;
}

.cr-summary h4, .cr-action h4 {
  margin:3px 0 7px;
  color:var(--tc-text);
  font-size:13px;
}

.cr-summary p, .cr-action p {
  margin:0;
  color:var(--tc-muted);
  font-size:10px;
  line-height:1.6;
}

.cr-action strong { color:#f59e0b; font-size:13px; }

@media(max-width:950px){
  .cr-assessment{grid-template-columns:1fr;}
  .cr-driver-grid,.cr-summary-action{grid-template-columns:1fr;}
}
"""

def _r(level: str):
    return {
        "Critical": ("#dc2626", "#fff1f2"),
        "High": ("#ef4444", "#fff1f2"),
        "Medium": ("#f59e0b", "#fffbeb"),
        "Watch": ("#6366f1", "#eef2ff"),
        "Low": ("#10b981", "#ecfdf5"),
    }.get(str(level).title(), ("#64748B", "#f8fafc"))


def _pretty_explanation(name: str) -> str:
    raw = str(name)
    phrases = {
        "Contract · Two Year": "Contract profile",
        "Contract · One Year": "Contract profile",
        "Internetservice · Fiber Optic": "Fiber optic service",
        "Internetservice · No": "Internet service",
        "Paymentmethod · Electronic Check": "Electronic check",
        "Multiplelines · Yes": "Multiple lines",
    }
    return phrases.get(raw, raw)


def _summary(result: dict[str, Any], data: dict[str, Any]) -> str:
    p = float(result["churn_probability"]) * 100
    level = result["risk_level"]
    if level in {"High", "Critical"}:
        intro = f"This customer has a {p:.1f}% chance of churning, so proactive attention is recommended."
    elif level == "Medium":
        intro = f"This customer has a {p:.1f}% chance of churning. The risk is meaningful and still actionable."
    else:
        intro = f"This customer has a {p:.1f}% chance of churning and can be monitored normally."

    factors = result.get("top_risk_factors", [])
    risk_words = ", ".join(_pretty_explanation(x["feature"]) for x in factors[:3])
    fallback = "the customer profile"
    return (
        f"{intro} The strongest model signals are {risk_words or fallback}. "
        f"They have {int(data['tenure'])} months of tenure and a {str(data['Contract']).lower()} contract."
    )


def _bars(items: list[dict[str, Any]], risk: bool):
    if not items:
        return '<div class="cr-copy">No strong local drivers returned.</div>'

    max_v = max(abs(float(x["impact"])) for x in items) or 1
    out = []
    for item in items[:5]:
        v = abs(float(item["impact"]))
        pct = max(8, min(100, v / max_v * 100))
        name = html.escape(_pretty_explanation(item["feature"]))
        label = f"+{v:.3f}" if risk else f"-{v:.3f}"
        out.append(
            f'<div class="cr-driver">'
            f'<div class="cr-driver-top"><span>{name}</span><b>{label}</b></div>'
            f'<div class="cr-track"><div class="cr-bar {"cr-bar-risk" if risk else "cr-bar-safe"}" style="width:{pct:.1f}%"></div></div>'
            f'</div>'
        )
    return "".join(out)


def _result(result: dict[str, Any], data: dict[str, Any]) -> str:
    p = float(result["churn_probability"])
    level = result["risk_level"]
    color, bg = _r(level)

    decision = html.escape(result["prediction"])
    priority = html.escape(result.get("retention_priority", "Review customer"))
    recommendation = html.escape(result.get("recommendation", "Review the customer profile."))

    risk_html = _bars(result.get("top_risk_factors", []), True)
    safe_html = _bars(result.get("protective_factors", []), False)

    return f"""
    <div class="cr-page">
      <div class="cr-result">
        <div class="cr-heading">
          <div>
            <div class="cr-eyebrow">LIVE MODEL ASSESSMENT</div>
            <h3>Churn Risk Assessment</h3>
            <div class="cr-copy">Prediction, explanation and next-best action.</div>
          </div>
          <div class="cr-risk-badge" style="color:{color};background:{bg};">
            {html.escape(level.upper())} RISK
          </div>
        </div>

        <div class="cr-assessment">
          <div>
            <div class="cr-gauge" style="--p:{p*100:.1f}%;--risk:{color};">
              <div class="cr-gauge-inner">
                <div class="cr-gauge-value">{p*100:.1f}%</div>
                <div class="cr-gauge-label">Churn Probability</div>
                <div class="cr-gauge-threshold">Decision threshold {float(result["threshold"]):.2f}</div>
              </div>
            </div>
          </div>

          <div>
            <div class="cr-eyebrow">MODEL DECISION</div>
            <div class="cr-result-title" style="margin-top:4px;">{decision}</div>
            <div class="cr-copy" style="margin-top:4px;">Explainable XGBoost assessment for this customer.</div>

            <div class="cr-info-row" style="margin-top:15px;">
              <div class="cr-mini"><span>RETENTION PRIORITY</span><b style="color:{color};">{priority}</b></div>
              <div class="cr-mini"><span>THRESHOLD</span><b>{float(result["threshold"]):.2f}</b></div>
            </div>
          </div>
        </div>
      </div>

      <div class="cr-driver-grid">
        <div class="cr-panel cr-driver-card">
          <div class="cr-eyebrow">EXPLAINABLE AI</div>
          <h4>Top Risk Drivers</h4>
          {risk_html}
        </div>

        <div class="cr-panel cr-driver-card">
          <div class="cr-eyebrow">PROTECTIVE SIGNALS</div>
          <h4>Protective Factors</h4>
          {safe_html}
        </div>
      </div>

      <div class="cr-summary-action">
        <div class="cr-panel cr-summary">
          <div class="cr-eyebrow">AI CUSTOMER SUMMARY</div>
          <h4>What this means</h4>
          <p>{html.escape(_summary(result, data))}</p>
        </div>

        <div class="cr-panel cr-action">
          <div class="cr-eyebrow">NEXT BEST ACTION</div>
          <h4>Retention playbook</h4>
          <strong>{priority}</strong>
          <p>{recommendation}</p>
        </div>
      </div>
    </div>
    """


def _build_customer_report(data: dict[str, Any], result: dict[str, Any]) -> str:
    """Create a compact professional one-page customer churn PDF."""
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT, TA_CENTER
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        BaseDocTemplate, Frame, KeepTogether, PageTemplate, Paragraph,
        Spacer, Table, TableStyle, HRFlowable
    )

    probability = float(result["churn_probability"]) * 100
    level = str(result["risk_level"])
    threshold = float(result["threshold"])
    risk_color, risk_bg = _r(level)

    out_dir = Path(tempfile.mkdtemp(prefix="churnlens_report_"))
    safe_level = "".join(ch if ch.isalnum() else "_" for ch in level.lower())
    pdf_path = out_dir / f"churnlens_customer_report_{safe_level}.pdf"

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=21,
        leading=24,
        textColor=colors.HexColor("#111827"),
        spaceAfter=3,
    ))
    styles.add(ParagraphStyle(
        name="Subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#64748B"),
    ))
    styles.add(ParagraphStyle(
        name="Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=13,
        textColor=colors.HexColor("#4F46E5"),
        spaceBefore=6,
        spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="BodySmall",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.2,
        leading=11.5,
        textColor=colors.HexColor("#334155"),
    ))
    styles.add(ParagraphStyle(
        name="MetricBig",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=26,
        textColor=colors.HexColor("#111827"),
        alignment=TA_CENTER,
    ))
    styles.add(ParagraphStyle(
        name="MetricLabel",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9,
        textColor=colors.HexColor("#64748B"),
        alignment=TA_CENTER,
    ))
    styles.add(ParagraphStyle(
        name="WhiteTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=12,
        textColor=colors.white,
    ))
    styles.add(ParagraphStyle(
        name="WhiteBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=colors.white,
    ))

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(colors.HexColor("#94A3B8"))
        canvas.drawString(16 * mm, 8 * mm, "ChurnLens • Explainable XGBoost • SHAP")
        canvas.drawRightString(194 * mm, 8 * mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = BaseDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=13 * mm,
        rightMargin=13 * mm,
        topMargin=12 * mm,
        bottomMargin=14 * mm,
        title="ChurnLens Customer Report",
        author="ChurnLens",
    )
    frame = Frame(
        doc.leftMargin, doc.bottomMargin,
        doc.width, doc.height,
        id="normal"
    )
    doc.addPageTemplates([PageTemplate(id="report", frames=frame, onPage=footer)])

    story = []

    # Header
    header = Table([[
        Paragraph("CHURNLENS", styles["WhiteTitle"]),
        Paragraph("CUSTOMER RETENTION REPORT", styles["WhiteBody"]),
    ]], colWidths=[doc.width * 0.56, doc.width * 0.44])
    header.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0B1024")),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.white),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROUNDEDCORNERS", [8, 8, 8, 8]),
    ]))
    story.append(header)
    story.append(Spacer(1, 7))

    story.append(Paragraph(
        f"{html.escape(result['prediction'])}",
        styles["ReportTitle"]
    ))
    story.append(Paragraph(
        f"Customer churn probability: <b>{probability:.1f}%</b> • "
        f"Business risk: <b>{html.escape(level)}</b> • "
        f"Decision threshold: <b>{threshold:.2f}</b>",
        styles["Subtitle"]
    ))
    story.append(Spacer(1, 7))

    # Key metrics
    metrics = [
        [Paragraph(f"{probability:.1f}%", styles["MetricBig"]),
         Paragraph(level.upper(), ParagraphStyle(
             "RiskMetric", parent=styles["MetricBig"], fontSize=17,
             textColor=colors.HexColor(risk_color), alignment=TA_CENTER
         )),
         Paragraph("HIGH-PRIORITY" if level in {"High", "Critical"} else "TARGETED",
                   ParagraphStyle(
                       "PriorityMetric", parent=styles["MetricBig"], fontSize=14,
                       textColor=colors.HexColor("#7C3AED"), alignment=TA_CENTER
                   ))],
        [Paragraph("Churn probability", styles["MetricLabel"]),
         Paragraph("Risk tier", styles["MetricLabel"]),
         Paragraph("Retention priority", styles["MetricLabel"])]
    ]
    metric_table = Table(metrics, colWidths=[doc.width / 3] * 3)
    metric_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#E2E8F0")),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#E2E8F0")),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(metric_table)
    story.append(Spacer(1, 7))

    # Visual probability bar
    filled = max(1, min(100, probability))
    threshold_left = max(0, min(100, threshold * 100))
    bar_data = [[
        "", Paragraph(f"Threshold {threshold:.2f}", styles["BodySmall"])
    ]]
    bar = Table(
        bar_data,
        colWidths=[doc.width * filled / 100.0, doc.width * (100 - filled) / 100.0]
    )
    bar.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), colors.HexColor(risk_color)),
        ("BACKGROUND", (1, 0), (1, 0), colors.HexColor("#E2E8F0")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), 0, colors.white),
    ]))
    story.append(bar)
    story.append(Paragraph(
        f"0% {' ' * 8} Decision threshold {threshold_left:.0f}% {' ' * 8} 100%",
        styles["Subtitle"]
    ))

    # Profile summary
    story.append(Paragraph("Customer snapshot", styles["Section"]))
    snapshot = [
        ["Gender", str(data["gender"]), "Tenure", f"{int(data['tenure'])} months"],
        ["Contract", str(data["Contract"]), "Monthly charges", f"${float(data['MonthlyCharges']):,.2f}"],
        ["Internet", str(data["InternetService"]), "Total charges", f"${float(data['TotalCharges']):,.2f}"],
        ["Payment", str(data["PaymentMethod"]), "Senior citizen", str(data["SeniorCitizen"])],
    ]
    snap = Table(snapshot, colWidths=[doc.width*0.17, doc.width*0.33, doc.width*0.17, doc.width*0.33])
    snap.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#E2E8F0")),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#334155")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(snap)
    story.append(Spacer(1, 5))

    # Drivers
    risk_items = result.get("top_risk_factors", [])[:5]
    protective_items = result.get("protective_factors", [])[:5]

    story.append(Paragraph("Why the score looks this way", styles["Section"]))
    left_rows = [["Risk drivers", "Impact"]]
    for item in risk_items:
        left_rows.append([_pretty_explanation(item["feature"]), f"+{abs(float(item['impact'])):.3f}"])
    right_rows = [["Protective factors", "Impact"]]
    for item in protective_items:
        right_rows.append([_pretty_explanation(item["feature"]), f"-{abs(float(item['impact'])):.3f}"])

    left = Table(left_rows, colWidths=[doc.width*0.40, doc.width*0.08])
    right = Table(right_rows, colWidths=[doc.width*0.40, doc.width*0.08])

    for t, accent in [(left, "#EF4444"), (right, "#10B981")]:
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F8FAFC")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor(accent)),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 0), (-1, -1), 7.7),
            ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#334155")),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#E2E8F0")),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))

    driver_grid = Table([[left, right]], colWidths=[doc.width/2, doc.width/2])
    driver_grid.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(driver_grid)
    story.append(Spacer(1, 6))

    # Action plan
    recommendation = str(result.get("recommendation", "Review the customer profile."))
    priority = str(result.get("retention_priority", "Review customer"))
    summary = _summary(result, data)

    action = Table([[
        Paragraph("NEXT BEST ACTION", styles["WhiteTitle"]),
        Paragraph(priority, styles["WhiteTitle"]),
        Paragraph(recommendation, styles["WhiteBody"])
    ]], colWidths=[doc.width*0.20, doc.width*0.26, doc.width*0.54])
    action.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#4F46E5")),
        ("BOX", (0, 0), (-1, -1), 0, colors.HexColor("#4F46E5")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(action)
    story.append(Spacer(1, 5))

    story.append(Paragraph("AI customer summary", styles["Section"]))
    story.append(Paragraph(summary, styles["BodySmall"]))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(
        width="100%", thickness=0.5, color=colors.HexColor("#E2E8F0")
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "This report is a model-assisted decision-support artifact. "
        "Use it alongside customer context, service history and retention policy.",
        styles["Subtitle"]
    ))

    doc.build(story)
    return str(pdf_path)


def _ready():
    return """
    <div class="cr-ready">
      <div class="cr-eyebrow">READY FOR ANALYSIS</div>
      <h2>Enter customer data</h2>
      <p>
        Complete the customer profile and run the model to see a visual risk
        assessment, the main factors behind it, and a practical retention action.
      </p>
    </div>
    """


def high():
    return (
        "Female",0,"Yes","No","Yes","No","Fiber optic","No","No","No","No",
        "Yes","Yes","Month-to-month","Yes","Electronic check",5,95.5,477.5
    )


def low():
    return (
        "Male",0,"Yes","Yes","Yes","No","DSL","Yes","Yes","Yes","Yes",
        "No","No","Two year","No","Credit card (automatic)",48,55.0,2640.0
    )


def reset():
    return (
        "Male",0,"No","No","Yes","No","Fiber optic","No","No","No","No",
        "No","No","Month-to-month","Yes","Electronic check",1,85.0,85.0
    )


def build_customer_page(score_customer_fn: Callable[[dict[str, Any]], dict[str, Any]]):
    gr.HTML(f"<style>{CSS}</style>")

    with gr.Row(equal_height=False):
        with gr.Column(scale=7):
            gr.HTML("""
              <div class="tc-card" style="padding:18px;">
                <div class="cr-heading">
                  <div>
                    <div class="cr-eyebrow">CUSTOMER PROFILE</div>
                    <h3>Customer Profile</h3>
                    <div class="cr-copy">Enter the customer attributes used by the production model.</div>
                  </div>
                  <div style="color:var(--tc-primary);font-size:22px;">◎</div>
                </div>
              </div>
            """)

            with gr.Row():
                gender = gr.Dropdown( ["Male", "Female"],label="Gender",value="Male",)
                senior = gr.Dropdown([0, 1,2],label="Senior Citizen",value=0,)
            with gr.Row():
                partner = gr.Dropdown(["Yes","No"], label="Partner", value="Yes")
                dependents = gr.Dropdown(["Yes","No"], label="Dependents", value="No")

            gr.HTML('<div class="cr-section-label">Services & Connectivity</div>')
            with gr.Row():
                phone = gr.Dropdown(["Yes","No"], label="Phone Service", value="Yes")
                lines = gr.Dropdown(["Yes","No","No phone service"], label="Multiple Lines", value="No")
                internet = gr.Dropdown(["DSL","Fiber optic","No"], label="Internet Service", value="Fiber optic")
            with gr.Row():
                security = gr.Dropdown(["Yes","No","No internet service"], label="Online Security", value="No")
                backup = gr.Dropdown(["Yes","No","No internet service"], label="Online Backup", value="No")
                protection = gr.Dropdown(["Yes","No","No internet service"], label="Device Protection", value="No")
            with gr.Row():
                support = gr.Dropdown(["Yes","No","No internet service"], label="Tech Support", value="No")
                tv = gr.Dropdown(["Yes","No","No internet service"], label="Streaming TV", value="Yes")
                movies = gr.Dropdown(["Yes","No","No internet service"], label="Streaming Movies", value="Yes")

            gr.HTML('<div class="cr-section-label">Account & Billing</div>')
            with gr.Row():
                contract = gr.Dropdown(["Month-to-month","One year","Two year"], label="Contract", value="Month-to-month")
                paperless = gr.Dropdown(["Yes","No"], label="Paperless Billing", value="Yes")
                payment = gr.Dropdown([
                    "Electronic check","Mailed check",
                    "Bank transfer (automatic)","Credit card (automatic)"
                ], label="Payment Method", value="Electronic check")

            with gr.Row():
                tenure = gr.Number(label="Tenure (months)", value=5, minimum=0, maximum=120, precision=0)
                monthly = gr.Number(label="Monthly Charges ($)", value=95.5, minimum=0, maximum=200)
                total = gr.Number(label="Total Charges ($)", value=477.5, minimum=0)

            with gr.Row():
                analyze = gr.Button("⚡ Analyze Churn Risk", variant="primary", elem_classes=["tc-primary-btn"])
                reset_btn = gr.Button("↻ Reset", variant="secondary", elem_classes=["tc-secondary-btn"])

            with gr.Row():
                high_btn = gr.Button("◉ Load high-risk example", elem_classes=["tc-secondary-btn"])
                low_btn = gr.Button("◇ Load low-risk example", elem_classes=["tc-secondary-btn"])

        with gr.Column(scale=6):
            result = gr.HTML(_ready())
            report_file = gr.File(
                label="⇩ Download Customer Report (PDF)",
                interactive=False,
                visible=False,
            )

    fields = [
        gender,senior,partner,dependents,phone,lines,internet,security,
        backup,protection,support,tv,movies,contract,paperless,payment,
        tenure,monthly,total
    ]

    def analyze_fn(*args):
        try:
            data = dict(zip(CUSTOMER_KEYS,args))
            data["SeniorCitizen"] = int(data["SeniorCitizen"])
            data["tenure"] = int(data["tenure"])
            data["MonthlyCharges"] = float(data["MonthlyCharges"])
            data["TotalCharges"] = float(data["TotalCharges"])
            result_data = score_customer_fn(data)
            pdf_file = _build_customer_report(data, result_data)
            return (
                _result(result_data, data),
                gr.update(value=pdf_file, visible=True),
            )
        except Exception as exc:
            return (
                f'<div class="cr-panel"><div class="cr-eyebrow">ASSESSMENT ERROR</div><h3>Could not complete the assessment.</h3><div class="cr-copy">{html.escape(str(exc))}</div></div>',
                gr.update(visible=False),
            )

    analyze.click(analyze_fn, inputs=fields, outputs=[result, report_file])
    high_btn.click(high, inputs=[], outputs=fields)
    low_btn.click(low, inputs=[], outputs=fields)
    reset_btn.click(reset, inputs=[], outputs=fields)

    return {"fields": fields, "result": result}
