<div align="center">

# 🔎 ChurnLens

### Explainable Customer Churn Intelligence Platform

**Customer data → Churn probability → Risk → SHAP explanation → Retention action → Report / API / Batch**

<p>
  <a href="https://github.com/kaustubh18work/Churnlens">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub Repository">
  </a>
  <a href="https://ch-5cf114d4435440dab2c9f3eaa294c6e7.ecs.ap-south-1.on.aws/ui">
    <img src="https://img.shields.io/badge/Live%20Demo-AWS%20ECS%20%2F%20Fargate-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white" alt="Live Demo">
  </a>
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/XGBoost-Model-EC4C3C?style=for-the-badge" alt="XGBoost">
  <img src="https://img.shields.io/badge/SHAP-Explainability-7A52B3?style=for-the-badge" alt="SHAP">
  <img src="https://img.shields.io/badge/FastAPI-API-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Gradio-UI-FF7C00?style=for-the-badge" alt="Gradio">
  <img src="https://img.shields.io/badge/MLflow-Tracking-0194E2?style=for-the-badge" alt="MLflow">
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License">
</p>

</div>

---

## 🎯 What is ChurnLens?

**ChurnLens** is an end-to-end machine learning application that predicts customer churn and turns the prediction into an actionable retention decision.

A conventional churn project often stops at:

> **Predict churn = Yes / No**

ChurnLens goes further:

```text
Customer profile
      ↓
Input validation
      ↓
Feature transformation
      ↓
XGBoost
      ↓
Churn probability
      ↓
Risk tier
      ↓
SHAP explanation
      ↓
Retention priority + action
      ↓
Customer report / API / Batch scoring
```

---

## ⭐ Why this project stands out

ChurnLens is designed as a small production ML product rather than a model-training notebook.

It combines:

- customer-level churn prediction
- probability-based risk classification
- explainable AI with SHAP
- business-oriented retention recommendations
- batch portfolio scoring
- downloadable customer reports
- REST API serving
- Dockerized deployment
- AWS ECS/Fargate deployment
- MLflow model tracking
- system-aware light/dark UI
- regression testing

**Data Science · Machine Learning · Explainable AI · MLOps · Backend Engineering · Product Engineering · Cloud Deployment**

---

# 🚀 Product capabilities

| Capability | Implementation |
|---|---|
| Single-customer prediction | XGBoost |
| Probability scoring | Production threshold = **0.35** |
| Risk classification | Watch / Medium / High / Critical |
| Local explanations | SHAP |
| Retention intelligence | Risk drivers + protective factors + action |
| Batch scoring | CSV upload |
| Customer reports | ReportLab PDF |
| Interactive UI | Gradio |
| REST API | FastAPI |
| Experiment tracking | MLflow |
| Containerization | Docker |
| Cloud deployment | AWS ECS / Fargate |
| CI | GitHub Actions |

---

# 📸 Product walkthrough

The screenshots below are enhanced Ultra-HD exports from the live ChurnLens application. Visible demonstration values are preserved from the original application screenshots.

## 1. Customer Risk — Input

![Customer Risk Input](docs/screenshots/01-customer-risk-input-uhd.png)

## 2. Customer Risk — Prediction

![Customer Risk Result](docs/screenshots/02-customer-risk-result-uhd.png)

## 3. Customer Retention Report

![Customer Report](docs/screenshots/03-customer-report-pdf-uhd.png)

## 4. Batch Intelligence

![Batch Intelligence](docs/screenshots/04-batch-intelligence-uhd.png)

## 5. Batch Intelligence — Scored Portfolio

![Batch Intelligence Scored](docs/screenshots/05-batch-intelligence-scored-uhd.png)

## 6. Model Intelligence

![Model Intelligence](docs/screenshots/06-model-intelligence-uhd.png)

## 7. System Overview

![System Overview](docs/screenshots/07-system-overview-uhd.png)

---

# 🧠 How ChurnLens makes a decision

### Step 1 — Customer input

The UI collects **19 customer-facing features**.

### Step 2 — Feature transformation

Those inputs are transformed into **30 engineered model features**.

### Step 3 — Model inference

The production model is **XGBoost**.

### Step 4 — Risk decision

The production threshold is:

```text
0.35
```

Customers with:

```text
churn_probability >= 0.35
```

are classified as likely to churn.

### Step 5 — Explainability

SHAP identifies the strongest local factors that move the prediction toward or away from churn.

### Step 6 — Business action

The explanation layer converts model output into:

- risk level
- retention priority
- risk drivers
- protective factors
- recommended action

---

# 📊 Model performance

Production model:

```text
Algorithm:          XGBoost
MLflow Run:          3b1a41221fc44548aed629fa42b762e0
Run Name:            wise-smelt-612
Training Date:       19 Aug 2025
Application Release: 12 Aug 2026
Decision Threshold:  0.35
Customer Inputs:     19
Engineered Features: 30
```

| Metric | Value |
|---|---:|
| ROC-AUC | **0.8367** |
| Recall | **0.8209** |
| Precision | **0.4904** |
| F1 Score | **0.6140** |
| Decision threshold | **0.35** |
| Prediction time | **0.00445 s** |

---

# 🔍 Explainable AI with SHAP

The application does not stop at:

```text
Likely to churn — 65.65%
```

It also asks:

> **Why did the model reach that decision?**

SHAP is used for local feature attribution.

The UI organizes the result into:

```text
Risk factors
    ↓
Factors increasing churn risk

Protective factors
    ↓
Factors reducing churn risk
```

This creates a more useful business flow:

```text
Prediction
   +
Explanation
   ↓
Retention decision
```

---

# 👤 Customer Risk workflow

A single assessment produces:

```text
Churn prediction
Churn probability
Risk level
Retention priority
Recommendation
Top risk factors
Protective factors
Customer summary
```

The customer report packages these results into a downloadable PDF.

Generated filenames follow the product branding:

```text
ChurnLens_Customer_Retention_Report_High.pdf
ChurnLens_Customer_Retention_Report_Medium.pdf
ChurnLens_Customer_Retention_Report_Critical.pdf
ChurnLens_Customer_Retention_Report_Low.pdf
```

---

# 📦 Batch Intelligence

A compatible CSV can be uploaded and converted into a scored dataset containing:

```text
Customer profile
      ↓
Churn probability
      ↓
Prediction
      ↓
Risk level
      ↓
Retention priority
      ↓
Recommended action
```

This supports both **single-customer investigation** and **portfolio-level retention analysis**.

---

# 📥 Input schema

ChurnLens accepts 19 customer-facing features:

```text
gender
SeniorCitizen
Partner
Dependents
PhoneService
MultipleLines
InternetService
OnlineSecurity
OnlineBackup
DeviceProtection
TechSupport
StreamingTV
StreamingMovies
Contract
PaperlessBilling
PaymentMethod
tenure
MonthlyCharges
TotalCharges
```

These become:

```text
19 customer inputs
        ↓
30 engineered model features
```

---

# 🏗️ Architecture

```text
                         ┌─────────────────────┐
                         │ Customer / CSV Input│
                         └──────────┬──────────┘
                                    │
                                    ▼
                     ┌──────────────────────────┐
                     │     Gradio Customer UI   │
                     │     Batch + Intelligence │
                     └────────────┬─────────────┘
                                  │
                                  ▼
                        ┌───────────────────┐
                        │ Input Validation  │
                        └─────────┬─────────┘
                                  │
                                  ▼
                       ┌────────────────────┐
                       │ Feature Transform  │
                       │ 19 → 30 features   │
                       └──────────┬─────────┘
                                  │
                                  ▼
                           ┌────────────┐
                           │  XGBoost   │
                           └─────┬──────┘
                                 │
                    ┌────────────┴────────────┐
                    ▼                         ▼
             Churn probability              SHAP
                    │                         │
                    ▼                         ▼
              Risk engine             Local explanation
                    │                         │
                    └────────────┬────────────┘
                                 ▼
                    Retention intelligence
                                 │
              ┌──────────────────┼─────────────────┐
              ▼                  ▼                 ▼
          Customer UI         REST API          PDF
              │                  │                 │
              ▼                  ▼                 ▼
           Gradio            FastAPI          ReportLab

          MLflow ── model tracking / metadata
          Docker ── reproducible serving
          AWS ECS/Fargate ── production runtime
```

---

# 🔄 End-to-end ML pipeline

```text
Customer / CSV
      ↓
Validation
      ↓
Preprocessing
      ↓
Feature engineering
      ↓
XGBoost inference
      ↓
Probability
      ↓
Risk classification
      ↓
SHAP explanation
      ↓
Retention intelligence
      ↓
UI / API / Batch / PDF
```

---

# 🌐 API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/model-info` | Production model metadata |
| POST | `/predict` | Single-customer prediction |
| POST | `/explain` | Prediction + SHAP explanation |
| POST | `/batch-predict` | Portfolio scoring |
| GET | `/docs` | Swagger API documentation |

Example:

```bash
curl https://<churnlens-host>/health
```

---

# 🐳 Docker

### Build

```bash
docker build -t churnlens:v1.0.0 .
```

### Run

```bash
docker run --rm --name churnlens-local -p 8000:8000 churnlens:v1.0.0
```

Open:

```text
http://127.0.0.1:8000/ui
```

Amazon ECR:

```text
029006055867.dkr.ecr.ap-south-1.amazonaws.com/churnlens
```

---

# ☁️ Deployment

ChurnLens is deployed in:

```text
AWS Region: ap-south-1 (Mumbai)
Runtime:    ECS / AWS Fargate
Service:    churnlens-production
Registry:   Amazon ECR
```

### Production flow

```text
ChurnLens source
      ↓
Docker image
      ↓
Amazon ECR
      ↓
ECS Express Mode
      ↓
AWS Fargate
      ↓
HTTPS endpoint
      ↓
Live ChurnLens application
```

### Production configuration

```text
CPU:              1 vCPU
Memory:           2 GB
Minimum tasks:    1
Maximum tasks:    2
Auto scaling:     Average CPU
Target CPU:       60%
Container port:   8000
Health endpoint:  /health
```

### 🚀 Live Demo

**[Open ChurnLens on AWS →](https://ch-5cf114d4435440dab2c9f3eaa294c6e7.ecs.ap-south-1.on.aws/ui)**

---

# 🧪 Testing

Run:

```bash
./.venv/bin/python -m pytest -q
```

Current verified result:

```text
1 passed
```

Compile checks cover:

```text
src/app/main.py
src/app/customer_ui.py
src/app/batch_ui.py
src/app/model_ui.py
src/app/theme.py
```

GitHub Actions builds the Docker image during CI without requiring Docker Hub credentials.

---

# 📚 Dataset

The project uses the IBM Telco Customer Churn sample dataset.

**Kaggle:**  
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

The repository keeps the public raw dataset under:

```text
data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
```

A small demonstration dataset is provided under:

```text
data/samples/telco_demo_100_customers.csv
```

See [`DATASET.md`](DATASET.md) for attribution and preparation notes.

---

# 📁 Repository structure

```text
churnlens/
│
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
│   ├── raw/
│   └── samples/
├── docs/
│   └── screenshots/
├── scripts/
├── src/
│   ├── app/
│   ├── data/
│   ├── features/
│   ├── models/
│   ├── serving/
│   └── utils/
├── tests/
│   └── test_inference.py
├── Dockerfile
├── requirements.txt
├── DATASET.md
├── LICENSE
├── CITATION.cff
├── PROJECT_METADATA.md
└── README.md
```

---

# 🧰 Technology stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| ML model | XGBoost |
| Explainability | SHAP 0.46.0 |
| Data processing | Pandas / NumPy |
| API | FastAPI |
| UI | Gradio 3.36.1 |
| Tracking | MLflow 2.14.1 |
| PDF | ReportLab 5.0.0 |
| Server | Uvicorn |
| Container | Docker |
| Cloud registry | Amazon ECR |
| Cloud runtime | AWS ECS / Fargate |
| CI | GitHub Actions |

---

# 🧩 Engineering skills demonstrated

**Data Science**
- binary classification
- threshold selection
- model evaluation
- feature transformation

**Explainable AI**
- local SHAP explanations
- risk and protective factors
- business-readable model context

**ML Engineering**
- packaged model artifact
- inference abstraction
- production metadata

**Backend Engineering**
- REST API
- health checks
- batch inference
- Swagger

**MLOps / Cloud**
- MLflow
- Docker
- Amazon ECR
- ECS / Fargate
- GitHub Actions

**Product Engineering**
- customer-facing UI
- system-aware appearance
- portfolio scoring
- customer report generation

---

# 🔐 Production considerations

Before using churn predictions in a real business environment, teams should validate:

- authentication and authorization
- secure secret management
- API rate limiting
- structured logging
- monitoring and alerting
- model drift monitoring
- model version governance
- input validation and size limits
- privacy and data-retention policies
- human review of retention actions

ChurnLens is a **model-assisted decision-support system**, not an autonomous customer action engine.

---

# 🗺️ Roadmap

- [ ] automated model retraining
- [ ] model registry promotion workflow
- [ ] drift monitoring
- [ ] retention campaign analytics
- [ ] authentication / RBAC
- [ ] custom domain
- [ ] automated ECR/ECS deployment from GitHub Actions
- [ ] production monitoring and alerting

---

# 👨‍💻 Author

## Kaustubh Suryawanshi

Data Science / Machine Learning Engineering portfolio project focused on:

**Machine Learning · Explainable AI · MLOps · Backend Systems · Cloud Deployment**

GitHub: [[github.com/Kauatubh-Suryawanshi](https://github.com/Kauatubh-Suryawanshi](https://github.com/Kaustubh-Suryawanshi19))

LinkedIn :
http://linkedin.com/in/kaustubh-suryawanshi18

Email :
kaustubh18.work@gmail.com

---

# 📄 License

This application source code is licensed under the **MIT License**.

See [`LICENSE`](LICENSE) for the complete license text.

**Copyright © 2026 Kaustubh Suryawanshi**

The included third-party dataset remains subject to its original source and attribution terms.

---

<div align="center">

## ⭐ ChurnLens

**Explain churn. Act smarter. Retain customers.**

Built with **XGBoost · SHAP · FastAPI · Gradio · MLflow · Docker · AWS**

</div>
