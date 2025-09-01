import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

def clean_data(df):
    # Handle missing values
    df.fillna({'Quantity': 0, 'Price': 0}, inplace=True)
    
    # Remove duplicates
    df.drop_duplicates(inplace=True)
    
    # Convert data types
    df['TransactionDate'] = pd.to_datetime(df['TransactionDate'])
    df['TotalAmount'] = df['Quantity'] * df['Price']
    
    return df

def save_cleaned_data(df, output_path):
    df.to_csv(output_path, index=False)