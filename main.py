from DB import gengraph, checkgraph
import crategraph
from BFS import bfs
from crategraph import graph
import random


#gengraph()




for i in range(500):
    startstation = random.choice(list(graph.keys()))
    endstation = random.choice(list(graph.keys()))
    print (startstation, endstation)
    result = checkgraph(startstation, endstation)
    path = bfs(graph,startstation,endstation)
    route = result.records[0]["route"]
    print(route)
    print(path)
    if route == path:
        print("true")
    elif len(route) == len(path):
        print("also true but different way")
    else: 
        print("shitcode")