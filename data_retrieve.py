# 2021 last row has no position # done
# 2022 last event no data # done
# 2024 dataset 80th row # done, 19 drivers were there. no missing row.
# 2025 dataset 200th row # done, 19 drivers in this race as well. no missing row.

import fastf1
from fastf1.core import DataNotLoadedError

fastf1.Cache.enable_cache('cache')  

year = 2020 # 2020 - 2025

event_schedule = fastf1.get_event_schedule(year)  
first_write = True

for _, row in event_schedule.iterrows():
    try:
        session_R = fastf1.get_session(year, row['EventName'],'R')
        session_Q = fastf1.get_session(year, row['EventName'],'Q')
        session_R.load()
        session_Q.load()        

        df_R = session_R.results.copy()
        df_Q = session_Q.results.copy()

        df_Q = df_Q[['DriverNumber', 'Position']]
        df_Q.rename(columns = {'Position': 'QualifierPosition'}, inplace = True)

        df_R = df_R.merge(df_Q, on = 'DriverNumber', how = 'left')

        df_R['EventName'] = row['EventName']
        df_R['Year'] = year
        df_R['DriverID'] = (str(year) + '_' + str(row['RoundNumber']) + '_' + df_R['FullName'].str.replace(' ', ''))
        df_R['Finished'] = df_R['Status'].apply(lambda x: 1 if x == 'Finished' else 0)
        df_R['Lapped'] = df_R['Status'].apply(lambda x: 1 if 'Lap' in str(x) else 0)

        keep_cols = [
            'DriverID', 'TeamName', 'GridPosition', 'Finished', 'Lapped',
            'QualifierPosition', 'Laps', 'Position', 'EventName', 'Year'
        ]
        df_R = df_R[keep_cols]

        df_R.to_csv(f"{year}_dataset.csv", mode = 'a', index = False, header = first_write)
        first_write = False

        print(f"Processed: {year} - {row['EventName']}")

    except (DataNotLoadedError, ValueError):
        print(f"No data for {row['EventName']}")

    except Exception as e:
        print(f"Error with {row['EventName']} : {e}")
