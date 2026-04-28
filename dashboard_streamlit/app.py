import streamlit as st
import pandas as pd

st.title('Sales Dashboard')

df = pd.read_csv('data/cleaned_sales_data.csv')

st.metric('Total Sales', df['total_price'].sum())

st.bar_chart(df.groupby('product')['total_price'].sum())
