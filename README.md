# Credit Card Fraud Detection and Analysis

A data preparation and Power BI analysis project using credit-card transaction data to explore fraudulent activity.

## Project contents

- `data/credit_card_fraud_detection_POWERBI_ready.csv.gz` — compressed cleaned transaction dataset. Extract it with 7-Zip or Python before loading it into another tool.
- `scripts/credit_card_fraud_cleaning.py` — Python script used for data cleaning and preparation.
- `dashboard/fraud_analysis.pbix` — Power BI report. Open it with Microsoft Power BI Desktop.

## Dataset overview

The supplied dataset contains 100,000 transaction records and 53 columns. It includes transaction details, customer and card attributes, transaction behaviour, and the `is_fraud` target field. In the reviewed file, 2,055 records are marked as fraud (2.055%).

## How to use

1. Download the repository.
2. Extract `data/credit_card_fraud_detection_POWERBI_ready.csv.gz` using 7-Zip, or Python's `gzip` module.
3. Open `dashboard/fraud_analysis.pbix` in Power BI Desktop. If prompted, update the dataset source path to the extracted CSV on your computer.
4. Review the Python cleaning script in the `scripts` folder.

## Python requirements

The cleaning script uses Python data-analysis libraries. Install the commonly required packages with:

```bash
pip install pandas numpy
```

## Project scope

This repository currently contains data preparation and Power BI reporting assets. It does not claim to include a trained machine-learning model or a deployed prediction application.
