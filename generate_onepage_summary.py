import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Paths
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, 'AusApparalSales4thQrt2020.csv')
reports_dir = os.path.join(base_dir, 'reports')
os.makedirs(reports_dir, exist_ok=True)
output_pdf = os.path.join(reports_dir, 'Sales_Summary_OnePage.pdf')

# Read data
df = pd.read_csv(csv_path, parse_dates=['Date'])
if not pd.api.types.is_datetime64_any_dtype(df['Date']):
    df['Date'] = pd.to_datetime(df['Date'], infer_datetime_format=True)

# Ensure time components
df['Week'] = df['Date'].dt.isocalendar().week.astype(int)
df['Month'] = df['Date'].dt.month
df['Quarter'] = df['Date'].dt.quarter

# Aggregates
top_states = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(5)
top_groups = df.groupby('Group')['Sales'].sum().sort_values(ascending=False)
time_summary = df.groupby('Time')['Sales'].sum().sort_values(ascending=False)

top_states_idx = top_states.index.tolist()

# Build one-page figure
sns.set_style('whitegrid')
fig = plt.figure(figsize=(11, 8.5))
import matplotlib.gridspec as gridspec
gs = gridspec.GridSpec(3, 2, width_ratios=[2, 1], height_ratios=[1,1,1], hspace=0.4, wspace=0.3)

ax1 = fig.add_subplot(gs[0,0])  # Top states
sns.barplot(x=top_states.values, y=top_states.index, palette='Blues_d', ax=ax1)
ax1.set_title('Top 5 States by Total Sales (Q4 2020)')
ax1.set_xlabel('Total Sales ($)')
for i, v in enumerate(top_states.values):
    ax1.text(v + max(top_states.values)*0.01, i, f'${v:,.0f}', va='center')

ax2 = fig.add_subplot(gs[1,0])  # Group sales
sns.barplot(x=top_groups.values, y=top_groups.index, palette='Set2', ax=ax2)
ax2.set_title('Sales by Demographic Group (Q4 2020)')
ax2.set_xlabel('Total Sales ($)')
for i, v in enumerate(top_groups.values):
    ax2.text(v + max(top_groups.values)*0.01, i, f'${v:,.0f}', va='center')

ax3 = fig.add_subplot(gs[2,0])  # Time of day (top 6)
top_times = time_summary.head(6)
sns.barplot(x=top_times.values, y=top_times.index, palette='magma', ax=ax3)
ax3.set_title('Top Time Periods by Sales')
ax3.set_xlabel('Total Sales ($)')
for i, v in enumerate(top_times.values):
    ax3.text(v + max(top_times.values)*0.01, i, f'${v:,.0f}', va='center')

# Right side: text summary + key metrics
ax_text = fig.add_subplot(gs[:,1])
ax_text.axis('off')

# Key numbers
total_sales = df['Sales'].sum()
total_units = df['Unit'].sum()
avg_order = df['Sales'].mean()

highest_group = top_groups.idxmax()
highest_group_val = top_groups.max()
lowest_group = top_groups.idxmin()
lowest_group_val = top_groups.min()

highest_state = top_states.idxmax()
highest_state_val = top_states.max()

peak_time = time_summary.idxmax()

text_lines = [
    'Sales Summary — Q4 2020',
    '',
    f'Total Sales: ${total_sales:,.0f}',
    f'Total Units Sold: {int(total_units):,}',
    f'Average Transaction (mean sales): ${avg_order:,.2f}',
    '',
    f'Highest-performing Group: {highest_group} (${highest_group_val:,.0f})',
    f'Lowest-performing Group: {lowest_group} (${lowest_group_val:,.0f})',
    f'Highest-performing State: {highest_state} (${highest_state_val:,.0f})',
    f'Peak Time Period: {peak_time}',
    '',
    'Top Recommendations:',
    '- Prioritize marketing and inventory for the top group and state.',
    '- Run targeted promotions during the identified peak times.',
    '- Test localized promotions for bottom groups/states to improve conversion.',
    '- Investigate outliers shown in box plots (large single-day spikes).',
    '',
    'Prepared for: Head of Sales & Marketing (S&M)'
]

# Render text with simple bullets
y = 0.98
for line in text_lines:
    ax_text.text(0, y, line, fontsize=10, va='top')
    y -= 0.035

# Save to PDF
plt.tight_layout()
fig.savefig(output_pdf, dpi=300)
print('Saved PDF:', output_pdf)

if __name__ == '__main__':
    pass
