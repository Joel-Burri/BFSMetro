from crategraph import graph
import random
from collections import defaultdict
from operator import is_not
from functools import partial

startstation = random.choice(list(graph.keys()))
endstation = random.choice(list(graph.keys()))
print(f"Von {startstation} zu {endstation}")

queue = []
visited = []
before = defaultdict()


def bfs(visited,graph,node):
    visited.append(node)
    queue.append(node)
    print(node) 
    print(type(node)) 
    while queue:
        
        m = queue.pop(0)
        
    
        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)
                before[neighbour] = m
        #print(queue)
        if m == endstation:
            queue.clear()
            

                
        

bfs(visited, graph, startstation)

#print(before)

path = []                   

path.append(endstation)
while path[-1] != startstation:
    p = before.get(path[-1])
    path.append(p)

path.reverse()
#path = list(filter(partial(is_not, None), path))
print(path)    


