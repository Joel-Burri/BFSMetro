from main import graph
import random
from collections import defaultdict

startstation = random.choice(list(graph.keys()))
endstation = random.choice(list(graph.keys()))
print(f"Von {startstation} zu {endstation}")

queue = []
visited = []


def bfs(visited,graph,node):
    visited.append(node)
    queue.append(node)
    print(node) 
    print(type(node)) 
    while queue:
        
        m = queue.pop(0)
        if m is endstation:
            break
        print(f"{m} zu", end=" ")
    

        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

print(startstation)
bfs(visited, graph, startstation)
print(endstation)
                
print(type(startstation))          

