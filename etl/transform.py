import pandas as pd

df = pd.read_csv('data/sales_data.csv')
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)
df['total_price'] = df['price'] * df['quantity']
df['date'] = pd.to_datetime(df['date'])
df.to_csv('data/cleaned_sales_data.csv', index=False)
