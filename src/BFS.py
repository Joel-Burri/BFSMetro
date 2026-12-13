import random
from collections import defaultdict
from crategraph import graph

def bfs(a,b):
    
    queue = []
    visited = []
    before = defaultdict()

    visited.append(a)
    queue.append(a)
    endstation = b
    startstation = a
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
    path = []                   

    path.append(endstation)
    while path[-1] != startstation:
        p = before.get(path[-1])
        path.append(p)

    path.reverse()
    return path