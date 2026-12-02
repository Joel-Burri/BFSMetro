from main import graph
import random
from collections import defaultdict

startstation = random.choice(list(graph.keys()))
endstation = random.choice(list(graph.keys()))
print(f"Von {startstation} zu {endstation}")

queue = [startstation]
visited = []

visited[0].append(startstation)

print(visited)