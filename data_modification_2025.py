import fastf1
import pandas as pd

session = fastf1.get_session(2025, 'Spanish Grand Prix', 'R')
session.load()
df_session = session.results

df_session.to_csv('2025_verification_dataset.csv', index = False)

