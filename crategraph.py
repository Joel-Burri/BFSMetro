import json
from collections import defaultdict


with open("munich_metro.json", "r") as jsonfile:
    data = json.load(jsonfile)

graph = defaultdict(list)

for name, stations in data.items():
    for a, b in zip(stations, stations[1:]):
        graph[a].append(b)
        graph[b].append(a)