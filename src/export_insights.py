import pandas as pd

def export_top_products(df, file_path='top_products.csv'):
    top_products = df.groupby('ProductID').agg({'Quantity': 'sum'}).reset_index()
    top_products = top_products.sort_values(by='Quantity', ascending=False)
    top_products.to_csv(file_path, index=False)

def export_top_customers(df, file_path='top_customers.csv'):
    top_customers = df.groupby('CustomerID').agg({'TotalAmount': 'sum'}).reset_index()
    top_customers = top_customers.sort_values(by='TotalAmount', ascending=False)
    top_customers.to_csv(file_path, index=False)

def export_category_revenue(df, file_path='category_revenue.csv'):
    category_revenue = df.groupby('ProductCategory').agg({'TotalAmount': 'sum'}).reset_index()
    category_revenue.to_csv(file_path, index=False)

def export_summary_stats(df, file_path='summary_stats.csv'):
    summary_stats = {
        'Total Transactions': df['TransactionID'].nunique(),
        'Total Revenue': df['TotalAmount'].sum(),
        'Total Customers': df['CustomerID'].nunique(),
        'Average Transaction Value': df['TotalAmount'].mean()
    }
    pd.DataFrame([summary_stats]).to_csv(file_path, index=False)