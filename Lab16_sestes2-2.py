"""
    Global Fire Map
    Sarah Estes
    Reading a CSV file and plotting the data on an interactive map
    11/30/26
"""

from pathlib import Path
import plotly.express as ex
import csv

path = Path("world_fires_1_day.csv")
lines = path.read_text(encoding="utf-8").splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# for index, column_header in enumerate(header_row):
#     print(index, column_header)


lons, lats, mags, date = [], [], [], []
for row in reader:
    if len(lons) >= 1000:
        break
    try:
        lon = float(row[1])
        lat = float(row[0])
        bright = float(row[2])
        fire_date = row[5]
    except ValueError:
        print(f"Missing data for row: {row}")
    else:
        lons.append(lon)
        lats.append(lat)
        mags.append(bright)
        date.append(fire_date)

# print(min(lons), max(lons))
# print(min(lats), max(lats))

title = "Global Fires"
fig = ex.scatter_geo(lon=lons, lat=lats, color=mags, hover_name=date, title=title)
fig.write_html("global_fires.html")
