# Dataset & Data Licensing

## Source

This project uses the **Telco Customer Churn** dataset distributed as an **IBM Sample Data Set** and published on Kaggle by `blastchar`. The source dataset contains 7,043 customer rows and 21 columns, including the `Churn` target.

- **Kaggle dataset page:** https://www.kaggle.com/datasets/blastchar/telco-customer-churn
- **IBM reference mentioned by the dataset page:** https://community.ibm.com/community/user/businessanalytics/blogs/steven-macko/2019/07/11/telco-customer-churn-1113
- **Raw CSV mirror used for easy programmatic download:** https://raw.githubusercontent.com/Giskard-AI/examples/main/datasets/WA_Fn-UseC_-Telco-Customer-Churn.csv

The repository includes a copy of the source CSV at:

```text
data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
```

## Dataset facts

- Rows: **7,043**
- Columns: **21**
- Target: **`Churn`**
- Customer identifier: **`customerID`**
- Numerical fields: `tenure`, `MonthlyCharges`, `TotalCharges`
- Categorical/service/account fields cover demographics, services, contract, billing and payment method.

## How this project uses the data

The original dataset has 21 columns. The production serving interface uses **19 customer input features**: the identifier and target are not required at inference time. The application transforms those 19 inputs into **30 engineered model features** before XGBoost inference.

```text
Original dataset
7,043 rows × 21 columns
        ↓
preprocessing / feature selection
        ↓
19 serving inputs
        ↓
30 engineered model features
        ↓
XGBoost
```

## Repository sample for batch scoring

A 100-customer input-only sample is also included at:

```text
data/samples/telco_demo_100_customers.csv
```

This sample is intended for demonstrating the `/batch-predict` workflow and the Batch Intelligence UI.

## Licensing note

The **application source code** in this repository is licensed under the MIT License and attributed to **Kaustubh Suryawanshi**.

The dataset is **not relicensed under MIT**. Kaggle labels the dataset files as `© Original Authors`; users should review the source dataset terms on the Kaggle/IBM source page before redistributing the data outside this repository.

## Reproducibility

To obtain the source dataset independently:

```bash
python - <<'PY'
import pandas as pd
url = "https://raw.githubusercontent.com/Giskard-AI/examples/main/datasets/WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = pd.read_csv(url)
print(df.shape)
print(df.head())
PY
```
