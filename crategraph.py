import json
from collections import defaultdict
from Station import station

with open("munich_metro.json", "r") as jsonfile:
    data = json.load(jsonfile)



graph: defaultdict[station, list[any]] = defaultdict(list)
   

for line, stations in data.items():
    for a, b in zip(stations, stations[1:]):
        graph[a].append(b)
        graph[b].append(a)

for stations in graph.keys():
    i = 0
    s = pop.stations(i)
    