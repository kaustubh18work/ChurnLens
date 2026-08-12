# Project Metadata

## Ownership

- Author: Kaustubh Suryawanshi
- Application source license: MIT
- Documentation release: 12 Aug 2026

## Dataset

- Dataset: Telco Customer Churn
- Source: IBM Sample Data Set / Kaggle `blastchar`
- Rows: 7,043
- Original columns: 21
- Target: `Churn`
- Included file: `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`
- Dataset rights: retained by original dataset authors; not covered by the project's MIT license

## Production model

- Algorithm: XGBoost
- MLflow run: 3b1a41221fc44548aed629fa42b762e0
- Run name: wise-smelt-612
- Model trained: 19 Aug 2025
- Application release: 12 Aug 2026
- Decision threshold: 0.35
- Customer input features: 19
- Engineered model features: 30

## Verified metrics

- ROC-AUC: 0.8367317678059365
- Precision: 0.4904153354632588
- Recall: 0.820855614973262
- F1: 0.614

## Serving stack

- Python 3.11
- MLflow 2.14.1
- Gradio 3.36.1
- SHAP 0.46.0
- ReportLab 5.0.0
- FastAPI
- Uvicorn
- Docker

## Cloud deployment

- AWS region: ap-south-1 (Mumbai)
- Registry: Amazon ECR
- Runtime: ECS Express Mode / AWS Fargate
- Container port: 8000
- Health endpoint: /health
- Minimum tasks: 1
- Maximum tasks: 2
- Autoscaling target: 60% average CPU

## Input fields

gender, SeniorCitizen, Partner, Dependents, PhoneService, MultipleLines,
InternetService, OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport,
StreamingTV, StreamingMovies, Contract, PaperlessBilling, PaymentMethod,
tenure, MonthlyCharges, TotalCharges
