import csv 
from collections import defaultdict
from Station import station

dicstat = defaultdict(list)


with open('Data/Munich_U-Bahn_stations.csv', newline='', encoding="utf-8") as csvfile:
    stationread = csv.DictReader(csvfile)
    i = 0
    for row in stationread:

        f"s{i}" = station(row["name"], )
        
        name, latitude, longitude, lines

        i += 1