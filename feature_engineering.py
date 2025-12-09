import pandas as pd
import numpy as np

df = pd.read_csv('final_dataset.csv')

print(df.shape)
print(df.dtypes)
print(df.isna().sum())
print(df[df.isna().any(axis = 1)])

df = df.dropna(subset = ['Position'], how = 'any')
print(df.isna().sum())
print(df.shape)

df['QualifierPosition'] = df['QualifierPosition'].fillna(df['GridPosition'])
print(df.isna().sum())

df = df.drop(columns = ['EventName', 'Year'])
print(df.shape)

df['TeamAvgFinish'] = df.groupby('TeamName')['Position'].transform(lambda x: x.shift().rolling(3).mean())

df['Driver'] = df['DriverID'].str.split('_', n = 2, expand = True)[2]
print(df.shape)
print(df.head)

df['DriverAvgFinish'] = df.groupby('Driver')['Position'].transform(lambda x: x.shift().rolling(3).mean())
df['TeamAvgFinish'] = df.groupby('TeamName')['Position'].transform(lambda x: x.shift().rolling(3).mean())

df = pd.get_dummies(df, columns = ['TeamName'], prefix = 'Team', drop_first = False)

df.to_csv('processed.csv')
print('file saved')