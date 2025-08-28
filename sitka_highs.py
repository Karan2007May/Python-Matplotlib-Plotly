from pathlib import Path
import csv

path = Path('C:\\Users\\jivik\\OneDrive\\Desktop\\Code\\Coding\\Python\\KDD\\Weather_data\\sitka_weather_07-2021_simple.csv')
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

#Extract Maximum Temperature from the file
highs = []
for row in reader:
    high = int(row[4])
    highs.append(high)

print(highs)