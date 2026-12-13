from DB import gengraph, checkgraph
import crategraph
from BFS import bfs
from crategraph import graph
import random
from NPC import NPC


#gengraph()
startstation = random.choice(list(graph.keys()))
endstation = random.choice(list(graph.keys()))

NPC = NPC(startstation, endstation)

NPC.goto()



'''for i in range(50000):
    startstation = random.choice(list(graph.keys()))
    endstation = random.choice(list(graph.keys()))
    print (f"von {startstation} zu  {endstation}")
    #result = checkgraph(startstation, endstation)
    path = bfs(graph,startstation,endstation)
    #route = result.records[0]["route"]
    #print(route)
    print(path)
    if route == path:
        print("true")
    elif len(route) == len(path):
        print("also true but different way")
    else: 
        print("shitcode")'''