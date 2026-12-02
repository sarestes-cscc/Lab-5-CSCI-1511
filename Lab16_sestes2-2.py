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

lons, lats, brightness, date = [], [], [], []
for row in reader:
    if len(lons) >= 1000:
        break
    try:
        lon = float(row[0])
        lat = float(row[1])
        bright = float(row[2])
        fire_date = row[5]
    except ValueError:
        print(f"Missing data for row: {row}")
    else:
        lons.append(lon)
        lats.append(lat)
        brightness.append(bright)
        date.append(fire_date)

print(lons[:10])
print(lats[:5])
print(brightness[:5])
print(date[:5])