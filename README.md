# Credit Card Fraud Detection & Analysis

A portfolio project focused on preparing credit-card transaction data and exploring fraud patterns with Python and Microsoft Power BI.

> **Project status:** Data cleaning and Power BI analysis are included. A trained machine-learning model and a deployed prediction app are not included yet.

## Project overview

The project uses a transaction dataset containing **100,000 records and 53 columns**. In the reviewed dataset, **2,055 transactions are labelled as fraud (2.055%)**. The data includes transaction details, customer and card attributes, behavioural indicators, and the `is_fraud` target.

## Repository structure

```text
Credit-Card-Fraud-Detection-ML/
├── dashboard/
│   └── fraud_analysis.pbix
├── data/
│   └── credit_card_fraud_detection_POWERBI_ready.csv.gz
├── scripts/
│   └── credit_card_fraud_cleaning.py
├── requirements.txt
└── README.md
```

## Tools used

- **Python** — data preparation and quality checks
- **pandas / NumPy** — data manipulation
- **Power BI Desktop** — interactive reporting and visual analysis

## Power BI report

Open `dashboard/fraud_analysis.pbix` in Power BI Desktop. If Power BI asks for the data source, point it to the extracted CSV file from the `data` folder.

The report currently contains these pages:
- Fraud Detection Overview
- Fraud Investigation
- INSIGHT

## Use the prepared dataset

The Power BI-ready dataset is stored as a gzip-compressed CSV to reduce repository size.

Extract `data/credit_card_fraud_detection_POWERBI_ready.csv.gz` with 7-Zip, or use Python:

```python
import gzip
import shutil

with gzip.open(
    "data/credit_card_fraud_detection_POWERBI_ready.csv.gz", "rb"
) as source, open("credit_card_fraud_detection_POWERBI_ready.csv", "wb") as target:
    shutil.copyfileobj(source, target)
```

## Run the cleaning script

1. Install Python 3.9 or later.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Provide the original/raw transaction CSV as the input. The raw source file is not included in this repository.
4. Run:

   ```bash
   python scripts/credit_card_fraud_cleaning.py --input path/to/your_raw_dataset.csv --output data/credit_card_fraud_detection_POWERBI_ready.csv
   ```

The script writes a separate cleaned CSV and prints a validation summary. It does not overwrite the input file.

## Data preparation performed

- Parses transaction timestamps and flags unparseable values.
- Derives date, year, month, weekday, and weekend fields from the timestamp.
- Adds a readable fraud-status label while retaining the original target.
- Labels missing browser information for review and distinguishes channels where browser data may not apply.
- Flags potential transaction-amount outliers using the IQR rule without deleting those records.
- Reports duplicate rows and fraud / legitimate record counts.

## Important notes and limitations

- The prepared dataset is supplied for Power BI analysis; the raw source dataset is not committed.
- The cleaning script requires a compatible raw CSV containing the columns referenced in the script.
- Outlier flags are indicators for investigation, not proof of fraud.
- This is currently a data preparation and BI analysis project, **not yet an end-to-end machine-learning prediction system**.

## Future improvements

- Build and evaluate a classification model with a leakage-aware train/test split.
- Compare suitable approaches for the imbalanced fraud target.
- Report precision, recall, F1-score, PR-AUC, and a confusion matrix.
- Develop a simple application for transaction-risk predictions after model validation.
