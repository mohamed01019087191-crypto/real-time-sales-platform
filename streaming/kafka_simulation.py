import time
import pandas as pd

df = pd.read_csv('data/cleaned_sales_data.csv')

for i in range(len(df)):
    print(df.iloc[i].to_dict())
    time.sleep(1)
