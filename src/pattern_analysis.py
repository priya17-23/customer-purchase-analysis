def analyze_purchase_patterns(transactions):
    import pandas as pd

    # Group by ProductID to find the most purchased products
    most_purchased_products = transactions.groupby('ProductID').agg(
        total_quantity=('Quantity', 'sum'),
        total_revenue=('TotalAmount', 'sum')
    ).reset_index().sort_values(by='total_quantity', ascending=False)

    # Identify high-spending customers
    high_spending_customers = transactions.groupby('CustomerID').agg(
        total_spent=('TotalAmount', 'sum'),
        transaction_count=('TransactionID', 'nunique')
    ).reset_index().sort_values(by='total_spent', ascending=False)

    # Calculate average transaction values
    average_transaction_value = transactions['TotalAmount'].mean()

    # Analyze product category contributions to revenue
    category_revenue = transactions.groupby('ProductCategory').agg(
        total_revenue=('TotalAmount', 'sum')
    ).reset_index().sort_values(by='total_revenue', ascending=False)

    return {
        'most_purchased_products': most_purchased_products,
        'high_spending_customers': high_spending_customers,
        'average_transaction_value': average_transaction_value,
        'category_revenue': category_revenue
    }