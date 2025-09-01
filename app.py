# filepath: d:\customer-purchae-analysis\customer-purchase-analysis\app.py
import streamlit as st
import pandas as pd

st.title("Customer Purchase Analysis")

uploaded_file = st.file_uploader("Upload transactions.csv", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview:", df.head())

    df['TotalAmount'] = df['Quantity'] * df['Price']
    top_customers = df.groupby('CustomerID')['TotalAmount'].sum().sort_values(ascending=False).head(5)
    st.subheader("Top Customers")
    st.write(top_customers)