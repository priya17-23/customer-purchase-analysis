import pandas as pd
from export_insights import (
    export_top_products,
    export_top_customers,
    export_category_revenue,
    export_summary_stats,
)

# 1. Load data
df = pd.read_csv('../data/raw/transactions.csv')

# 2. Clean data
df = df.drop_duplicates()
df = df.dropna()
df['Quantity'] = df['Quantity'].astype(int)
df['Price'] = df['Price'].astype(float)
df['TotalAmount'] = df['Quantity'] * df['Price']

# 3. Export insights
export_top_products(df, '../top_products.csv')
export_top_customers(df, '../top_customers.csv')
export_category_revenue(df, '../category_revenue.csv')
export_summary_stats(df, '../summary_stats.csv')