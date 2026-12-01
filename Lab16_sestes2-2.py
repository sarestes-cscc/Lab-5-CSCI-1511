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


for index, column_header in enumerate(header_row):
    print(index, column_header)
