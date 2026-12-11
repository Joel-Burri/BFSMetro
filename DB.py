from neo4j import GraphDatabase
import random
from crategraph import graph



def gengraph():
    URI = "neo4j://127.0.0.1:7687"
    AUTH = ("neo4j", "12345678")
    with GraphDatabase.driver(URI, auth=AUTH) as driver:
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
                    database_="metro").summary


def checkgraph(startstation, endstation):
    URI = "neo4j://127.0.0.1:7687"
    AUTH = ("neo4j", "12345678")
    with GraphDatabase.driver(URI, auth=AUTH) as driver:
        driver.verify_connectivity()
        print("Connection established.")
        result = driver.execute_query(f"""MATCH (a:Station {{name: "{startstation}"}}), (b:Station {{name: "{endstation}"}})
        MATCH p = shortestPath((a)-[*]-(b))
        RETURN [n IN nodes(p) | n.name] AS route, length(p) AS hops""",
        database_="metro")
    print(result)
    return result   