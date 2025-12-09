import fastf1
import pandas as pd

session = fastf1.get_session(2024, 'Australian Grand Prix', 'R')
session.load()
df_session = session.results

df_session.to_csv('2024_verification_dataset.csv', index = False)

# dataset = pd.read_csv("2024_dataset.csv")

# row = df_session.iloc[19]

# row_to_insert = {
#     'DriverID': f"2024_3_{row['FullName'].replace(' ', '')}",
#     'TeamName': row['TeamName'],
#     'GridPosition': row['GridPosition'],
#     'Finished': 1 if row['Status'] == 'Finished' else 0,
#     'Lapped': 1 if 'Lap' in str(row['Status']) else 0,
#     'Laps': row['Laps'],
#     'Position': row['Position'],
#     'EventName': 'Australian Grand Prix',
#     'Year': 2024
# }

# index_to_insert = 80
# top = dataset.iloc[:index_to_insert]
# bottom = dataset.iloc[index_to_insert:]
# dataset = pd.concat([top, pd.DataFrame([row_to_insert]), bottom], ignore_index=True)

# dataset.to_csv("2024_dataset.csv", index=False)

