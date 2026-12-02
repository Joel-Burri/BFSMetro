import json
from asyncio import graph
from collections import defaultdict
from neo4j import GraphDatabase
import random

URI = "neo4j://127.0.0.1:7687"
AUTH = ("neo4j", "12345678")

with open("munich_metro.json", "r") as jsonfile:
    data = json.load(jsonfile)

graph = defaultdict(list)

for name, stations in data.items():
    for a, b in zip(stations, stations[1:]):
        graph[a].append(b)
        graph[b].append(a)

startstation = random.choice(list(graph.keys()))
endstation = random.choice(list(graph.keys()))
print(f"Von {startstation} zu {endstation}")



'''with GraphDatabase.driver(URI, auth=AUTH) as driver:
    driver.verify_connectivity()
    print("Connection established.")
    for station, main in graph.items():
        for neighbour in main:
            summary = driver.execute_query("""
                MERGE (main:Station {name: $stationname})
                MERGE (neighbour:Station {name: $neighbourname})
                MERGE (main) - [:CONNECTED_TO]->(neighbour)""",
                stationname = station,
                neighbourname= neighbour,
                database_="metro").summary'''
