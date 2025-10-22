import pandas as pd

df = pd.read_csv('data.csv')
print('Average age:', df['age'].mean())
print('Countries:', df['country'].unique())
