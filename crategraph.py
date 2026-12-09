import json
from collections import defaultdict
from Station import station

with open("munich_metro.json", "r") as jsonfile:
    data = json.load(jsonfile)



graph: defaultdict[station, list[any]] = defaultdict(list)

for key, stops in data.items():
    i = 0
    for stat in stops:
        
   

for line, stations in data.items():
    for a, b in zip(stations, stations[1:]):
        graph[a].append(b)
        graph[b].append(a)

print(graph)

'''for stations in list(graph.keys()):
    s = graph.pop(stations)
    for key, stops in data.items():
        if s == stops:
            s.in_line(key)
            graph[stations] = modify(s)


print (graph)'''