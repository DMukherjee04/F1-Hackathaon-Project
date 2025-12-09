import numpy as np
import pandas as pd

df=pd.read_csv("final_dataset.csv")

df=df.dropna(subset=['Position'],how='any')

df['QualifierPosition']=df['QualifierPosition'].fillna(df['GridPosition'])

df=df.drop(columns=['EventName','Year'])


df['TeamAvgFinish']=df.groupby('TeamName')['Position'].transform(lambda x:x.shift().rolling(3).mean())


df['Driver']=df['DriverID'].str.split('_',n=2,expand=True)[2]


df['DriverAvgFinish']=df.groupby('Driver')['Position'].transform(lambda x:x.shift().rolling(3).mean())


df['DriverGridGain']=df['GridPosition']-df['Position']
df['DriverGridGainAvg']=df.groupby('Driver')['DriverGridGain'].transform(lambda x:x.shift().rolling(3).mean())


df['DriverAvgRaceFinished']=df.groupby('Driver')['Finished'].transform(lambda x:x.shift().rolling(3).mean())
df['TeamAvgRaceFinished']=df.groupby('TeamName')['Finished'].transform(lambda x:x.shift().rolling(3).mean())
df['DriverAvgRaceLapped']=df.groupby('Driver')['Lapped'].transform(lambda x:x.shift().rolling(3).mean())
df['TeamAvgRaceLapped']=df.groupby('TeamName')['Lapped'].transform(lambda x:x.shift().rolling(3).mean())

df.to_csv('verify.csv',index=False)

df=df.drop(columns=['DriverID','Driver','DriverGridGain'])


df=pd.get_dummies(df,columns=['TeamName'],prefix='Team',drop_first=False)

print(df.shape)
df.to_csv('processed.csv',index=False)