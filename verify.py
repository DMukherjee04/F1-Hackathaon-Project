import fastf1
session=fastf1.get_session(2025,'Spanish Grand Prix', 'Q')
session.load()
print(session.results)