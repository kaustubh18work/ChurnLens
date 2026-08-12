
"""ChurnLens — production FastAPI + Gradio app."""

from __future__ import annotations

import html
import io
import json
from pathlib import Path
from typing import Any

import gradio as gr
import pandas as pd
from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel, Field

from src.app.customer_ui import build_customer_page
from src.app.theme import BASE_CSS, get_risk_color
from src.serving.intelligence import batch_score, model_info, score_customer


app = FastAPI(
    title="ChurnLens API",
    description="Explainable customer churn scoring and retention decision support.",
    version="6.0.0",
)


class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int = Field(ge=0, le=1)
    Partner: str
    Dependents: str
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    tenure: int = Field(ge=0, le=120)
    MonthlyCharges: float = Field(ge=0, le=200)
    TotalCharges: float = Field(ge=0)


@app.get("/")
def root():
    return {"status": "ok", "service": "churnlens", "ui": "/ui", "docs": "/docs"}


@app.get("/health")
def health():
    info = model_info()
    return {"status": "healthy", "model": info.get("model", "XGBoost"), "threshold": info.get("threshold", 0.35)}


@app.get("/model-info")
def get_model_info():
    return model_info()


@app.post("/predict")
def predict(data: CustomerData):
    return score_customer(data.model_dump())


@app.post("/explain")
def explain(data: CustomerData):
    return score_customer(data.model_dump())


@app.post("/batch-predict")
async def batch_predict(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        return {"error": "Please upload a CSV file."}
    raw = await file.read()
    df = pd.read_csv(io.BytesIO(raw))
    if df.empty:
        return {"error": "CSV contains no rows."}
    scored = batch_score(df)
    return {"rows": len(scored), "columns": list(scored.columns), "data": scored.to_dict(orient="records")}


def _load_metadata() -> dict[str, Any]:
    p = Path(__file__).resolve().parents[1] / "serving" / "model_metadata.json"
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _batch_html(scored: pd.DataFrame | None = None) -> str:
    if scored is None or scored.empty:
        return """
        <div class="tc-card" style="padding:20px;">
          <div class="tc-section-title">Portfolio overview</div>
          <div class="tc-section-copy">
            Upload a real customer CSV to analyze the portfolio.
          </div>
        </div>
        """

    counts = scored["risk_level"].value_counts().to_dict()
    high = int(scored["risk_level"].isin(["High","Critical"]).sum())
    avg = float(scored["churn_probability"].mean()) * 100

    def card(label, value, color="var(--tc-text)"):
        return f"""
        <div class="tc-kpi">
          <div class="tc-kpi-label">{label}</div>
          <div class="tc-kpi-value" style="color:{color};">{value}</div>
        </div>
        """

    dist = ""
    for level, color in [
        ("Critical","#DC2626"),("High","#EF4444"),
        ("Medium","#F59E0B"),("Watch","#6366F1"),("Low","#10B981")
    ]:
        n = int(counts.get(level,0))
        dist += f"""
        <div style="display:flex;align-items:center;gap:10px;margin:10px 0;">
          <div style="width:72px;font-size:9px;font-weight:900;color:var(--tc-text-2);">{level}</div>
          <div style="height:8px;flex:1;background:var(--tc-surface-3);border-radius:99px;overflow:hidden;">
            <div style="width:{(n/max(len(scored),1))*100:.1f}%;height:100%;background:{color};border-radius:99px;"></div>
          </div>
          <div style="width:54px;text-align:right;font-size:9px;color:var(--tc-muted);">{n:,}</div>
        </div>
        """

    return f"""
    <div style="display:flex;flex-direction:column;gap:10px;">
      <div class="tc-kpi-grid">
        {card("CUSTOMERS",f"{len(scored):,}")}
        {card("HIGH / CRITICAL",f"{high:,}","#EF4444")}
        {card("AVG PROBABILITY",f"{avg:.1f}%")}
        {card("THRESHOLD","0.35")}
      </div>
      <div class="tc-card" style="padding:18px;">
        <div class="tc-section-title">Risk distribution</div>
        <div class="tc-section-copy">Portfolio risk at a glance.</div>
        <div style="margin-top:12px;">{dist}</div>
      </div>
    </div>
    """


def _run_batch(file_bytes):
    if not file_bytes:
        return None, _batch_html(), "Upload a CSV to begin."

    try:
        df = pd.read_csv(io.BytesIO(file_bytes))
        if df.empty:
            return None, _batch_html(), "CSV contains no rows."
        scored = batch_score(df)
        high = int(scored["risk_level"].isin(["High","Critical"]).sum())
        return scored, _batch_html(scored), f"Scored {len(scored):,} customers · {high:,} high/critical risk"
    except Exception as exc:
        return None, _batch_html(), f"Batch scoring failed: {exc}"


def _model_html():
    info = _load_metadata()
    m = info.get("metrics", {})
    return f"""
    <div style="display:flex;flex-direction:column;gap:10px;">
      <div class="tc-kpi-grid">
        <div class="tc-kpi"><div class="tc-kpi-label">ROC-AUC</div><div class="tc-kpi-value">{float(m.get("roc_auc",0)):.3f}</div></div>
        <div class="tc-kpi"><div class="tc-kpi-label">RECALL</div><div class="tc-kpi-value">{float(m.get("recall",0))*100:.1f}%</div></div>
        <div class="tc-kpi"><div class="tc-kpi-label">PRECISION</div><div class="tc-kpi-value">{float(m.get("precision",0))*100:.1f}%</div></div>
        <div class="tc-kpi"><div class="tc-kpi-label">F1</div><div class="tc-kpi-value">{float(m.get("f1",0)):.3f}</div></div>
      </div>
      <div class="tc-card" style="padding:18px;">
        <div class="tc-section-title">Production model</div>
        <div class="tc-section-copy">Verified artifact and application information.</div>
        <div class="tc-kpi-grid" style="margin-top:12px;">
          <div class="tc-kpi"><div class="tc-kpi-label">MODEL</div><div class="tc-kpi-value" style="font-size:17px;">XGBoost</div></div>
          <div class="tc-kpi"><div class="tc-kpi-label">TRAINED</div><div class="tc-kpi-value" style="font-size:14px;">19 Aug 2025</div></div>
          <div class="tc-kpi"><div class="tc-kpi-label">RELEASE</div><div class="tc-kpi-value" style="font-size:14px;">12 Aug 2026</div></div>
          <div class="tc-kpi"><div class="tc-kpi-label">THRESHOLD</div><div class="tc-kpi-value">0.35</div></div>
        </div>
        <div style="margin-top:12px;padding:13px;border:1px solid var(--tc-border);border-radius:13px;background:var(--tc-surface-2);color:var(--tc-muted);font-size:10px;line-height:1.7;">
          <b style="color:var(--tc-text);">19</b> customer input features → <b style="color:var(--tc-text);">30</b> engineered model features → XGBoost → probability → SHAP → retention action.
        </div>
      </div>
    </div>
    """


APP_CSS = BASE_CSS + """
.tc-system-panel {
  background:var(--tc-surface) !important;
  border:1px solid var(--tc-border) !important;
  color:var(--tc-text) !important;
  border-radius:18px;
  padding:18px;
  box-shadow:var(--tc-shadow);
}
"""


with gr.Blocks(title="ChurnLens", css=APP_CSS, analytics_enabled=False) as demo:

    gr.HTML("""
      <div class="tc-hero">
        <div class="tc-hero-content">
          <div class="tc-kicker">✦ CHURNLENS</div>
          <div class="tc-title">Predict churn.<br><span class="tc-title-accent">Protect customers.</span></div>
          <div class="tc-subtitle">
            Explainable AI for customer retention — score risk, understand the drivers,
            and turn model predictions into practical actions.
          </div>
          <div class="tc-pills">
            <span class="tc-pill">XGBoost</span>
            <span class="tc-pill">SHAP</span>
            <span class="tc-pill">MLflow</span>
            <span class="tc-pill">FastAPI</span>
            <span class="tc-pill">Docker</span>
          </div>
        </div>
      </div>
    """)

    with gr.Tabs(elem_classes=["tc-nav"]):

        with gr.Tab("👤 Customer Risk"):
            build_customer_page(score_customer)

        with gr.Tab("📊 Batch Intelligence"):
            gr.HTML("""
              <div class="tc-card" style="padding:18px;">
                <div class="tc-eyebrow">PORTFOLIO INTELLIGENCE</div>
                <div class="tc-section-title" style="margin-top:5px;">Batch Intelligence</div>
                <div class="tc-section-copy">
                  Score a customer portfolio using the production model and identify where retention attention should go first.
                </div>
              </div>
            """)
            batch_file = gr.File(label="Customer portfolio CSV", file_types=[".csv"], type="binary")
            with gr.Row():
                batch_btn = gr.Button("⚡ Run portfolio scoring", variant="primary", elem_classes=["tc-primary-btn"])
                batch_status = gr.Markdown("Upload a CSV to begin.")
            batch_summary = gr.HTML(_batch_html())
            batch_table = gr.Dataframe(interactive=False, wrap=True, label="Scored portfolio")
            batch_btn.click(_run_batch, inputs=batch_file, outputs=[batch_table,batch_summary,batch_status])

        with gr.Tab("🧠 Model Intelligence"):
            gr.HTML("""
              <div class="tc-card" style="padding:18px;">
                <div class="tc-eyebrow">MODEL INTELLIGENCE</div>
                <div class="tc-section-title" style="margin-top:5px;">Model performance & production health</div>
                <div class="tc-section-copy">
                  Technical information is separated from the customer decision workflow.
                </div>
              </div>
            """)
            gr.HTML(_model_html())

        with gr.Tab("⚙ System"):
            info = _load_metadata()
            gr.HTML(f"""
              <div class="tc-system-panel">
                <div class="tc-eyebrow">SYSTEM</div>
                <div class="tc-section-title" style="margin-top:5px;">Deployment & runtime</div>
                <div class="tc-kpi-grid" style="margin-top:12px;">
                  <div class="tc-kpi"><div class="tc-kpi-label">API</div><div class="tc-kpi-value" style="font-size:17px;">FastAPI</div></div>
                  <div class="tc-kpi"><div class="tc-kpi-label">UI</div><div class="tc-kpi-value" style="font-size:17px;">Gradio</div></div>
                  <div class="tc-kpi"><div class="tc-kpi-label">TRACKING</div><div class="tc-kpi-value" style="font-size:17px;">MLflow</div></div>
                  <div class="tc-kpi"><div class="tc-kpi-label">CONTAINER</div><div class="tc-kpi-value" style="font-size:17px;">Docker</div></div>
                </div>
                <div style="margin-top:12px;padding:13px;border:1px solid var(--tc-border);border-radius:13px;background:var(--tc-surface-2);color:var(--tc-muted);font-size:10px;line-height:1.7;">
                  <b style="color:var(--tc-text);">Model trained:</b> {html.escape(str(info.get("model_trained_utc","2025-08-19")))}
                  <br><b style="color:var(--tc-text);">Application release:</b> {html.escape(str(info.get("application_release","2026-08-12")))}
                  <br><b style="color:var(--tc-text);">MLflow run:</b> {html.escape(str(info.get("model_run","3b1a41221fc44548aed629fa42b762e0")))}
                  <br><b style="color:var(--tc-text);">Customer inputs:</b> {int(info.get("customer_input_features",19))}
                  <br><b style="color:var(--tc-text);">Engineered features:</b> {int(info.get("engineered_model_features",30))}
                </div>
              </div>
            """)

    gr.HTML('<div class="tc-footer">ChurnLens · Explainable XGBoost · SHAP · MLflow · FastAPI · Docker</div>')

app = gr.mount_gradio_app(app, demo, path="/ui")
