from pathlib import Path
import pandas as pd
import numpy as np

source = Path('/mnt/data/files/credit_card_fraud_detection_2026.csv')
out_dir = Path('/mnt/data')
out_dir.mkdir(exist_ok=True)

# Load original data without changing the source file.
df = pd.read_csv(source)

# 1) Convert transaction timestamp safely.
df['transaction_datetime'] = pd.to_datetime(df['transaction_datetime'], errors='coerce')

# 2) Create reliable calendar fields from the timestamp.
# Keep the original weekday/weekend fields for comparison and audit purposes.
df['transaction_date'] = df['transaction_datetime'].dt.date
df['transaction_year'] = df['transaction_datetime'].dt.year
df['transaction_month_number'] = df['transaction_datetime'].dt.month
df['transaction_month'] = df['transaction_datetime'].dt.strftime('%B')
df['day_of_week_clean'] = df['transaction_datetime'].dt.day_name()
df['is_weekend_clean'] = df['transaction_datetime'].dt.dayofweek.ge(5).astype('Int64')

# 3) Add a readable fraud label while preserving the original is_fraud column.
df['fraud_status'] = df['is_fraud'].map({0: 'Legitimate', 1: 'Fraud'}).fillna('Unknown')

# 4) Add a browser completeness label; do not replace the original missing browser values.
channel = df['transaction_channel'].astype('string').str.strip().str.lower()
browser_missing = df['browser'].isna()
df['browser_data_status'] = np.select(
    [browser_missing & channel.isin(['atm', 'in-store', 'instore']), browser_missing],
    ['Not applicable for this channel', 'Missing - review'],
    default='Available'
)

# 5) Flag potential transaction-amount outliers. Keep all rows and values.
q1 = df['transaction_amount'].quantile(0.25)
q3 = df['transaction_amount'].quantile(0.75)
iqr = q3 - q1
upper_limit = q3 + 1.5 * iqr
lower_limit = q1 - 1.5 * iqr
df['transaction_amount_outlier'] = (
    (df['transaction_amount'] < lower_limit) |
    (df['transaction_amount'] > upper_limit)
).astype('int8')

# 6) Add a data quality review flag for unparseable timestamps.
df['date_parse_issue'] = df['transaction_datetime'].isna().astype('int8')

# Export a separate Power BI-ready file. Original dataset remains untouched.
cleaned_path = out_dir / 'credit_card_fraud_detection_POWERBI_ready.csv'
df.to_csv(cleaned_path, index=False, date_format='%Y-%m-%d %H:%M:%S')

# Print a concise validation summary.
print('POWER BI-READY FILE CREATED')
print('Rows and columns:', df.shape)
print('Duplicate rows:', int(df.duplicated().sum()))
print('Missing browser values retained:', int(df['browser'].isna().sum()))
print('Unparseable timestamps:', int(df['date_parse_issue'].sum()))
print('Potential transaction amount outliers flagged:', int(df['transaction_amount_outlier'].sum()))
print('Fraud records:', int((df['is_fraud'] == 1).sum()))
print('Legitimate records:', int((df['is_fraud'] == 0).sum()))
print('Saved to:', cleaned_path)
