import fastf1

session = fastf1.get_session(2022,'Abu Dhabi Grand Prix','R')
session.load()
df = session.results.copy()

df['EventName'] = 'Abu Dhabi Grand Prix'
df['Year'] = 2022
df['DriverID'] = (str(2022) + '_' + str(22) + '_' + df['FullName'].str.replace(' ', ''))
df['Finished'] = df['Status'].apply(lambda x: 1 if x == 'Finished' else 0)
df['Lapped'] = df['Status'].apply(lambda x : 1 if 'Lap' in str(x) else 0)

keep_cols = ['DriverID', 'TeamName', 'GridPosition', 'Finished', 'Lapped', 'Laps', 'Position', 'EventName', 'Year']
df = df[keep_cols]
df.to_csv('2022_dataset.csv', mode = 'a', index = False, header = False)
