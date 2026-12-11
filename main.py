from DB import gengraph, checkgraph
import crategraph
from BFS import bfs
from crategraph import graph
import random


#gengraph()

startstation = random.choice(list(graph.keys()))
endstation = random.choice(list(graph.keys()))


for i in range(1):
    result = checkgraph(startstation, endstation)
    path = bfs(graph,startstation,endstation)
    route = result.records[0]["route"]
    print(route)
    print(path)
    if route == path:
        print("true")
    else: 
        print("shitcode")