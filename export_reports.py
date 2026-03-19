import os
import pandas as pd

# Paths
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, 'AusApparalSales4thQrt2020.csv')

# Read source CSV
print(f'Reading: {csv_path}')
df = pd.read_csv(csv_path, parse_dates=['Date'])

# Ensure datetime
if not pd.api.types.is_datetime64_any_dtype(df['Date']):
    df['Date'] = pd.to_datetime(df['Date'], infer_datetime_format=True)

# Extract time components
df['Week'] = df['Date'].dt.isocalendar().week.astype(int)
df['Month'] = df['Date'].dt.month
df['Quarter'] = df['Date'].dt.quarter

# Aggregate
weekly = df.groupby('Week')[['Unit', 'Sales']].sum()
monthly = df.groupby('Month')[['Unit', 'Sales']].sum()
quarterly = df.groupby('Quarter')[['Unit', 'Sales']].sum()

# Output files (saved into reports/)
reports_dir = os.path.join(base_dir, 'reports')
os.makedirs(reports_dir, exist_ok=True)
weekly_fp = os.path.join(reports_dir, 'weekly_report.csv')
monthly_fp = os.path.join(reports_dir, 'monthly_report.csv')
quarterly_fp = os.path.join(reports_dir, 'quarterly_report.csv')

weekly.to_csv(weekly_fp)
monthly.to_csv(monthly_fp)
quarterly.to_csv(quarterly_fp)

print('Wrote:')
print(' -', weekly_fp)
print(' -', monthly_fp)
print(' -', quarterly_fp)
