import random
from BFS import bfs

class NPC:
    def __init__(self, startstation, endstation):
        self.startstation = startstation
        self.endstation = endstation

    def goto(self):
        path = bfs(self.startstation, self.endstation)
        print(path)