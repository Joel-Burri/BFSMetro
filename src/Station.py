class station:

    def __init__(self, name):
        self.name = name
        '''self.neigbhours = []'''
        self.lines =[]

    '''def add_neighobur(self, neighobour):
        self.neighobours.append(neighobour)'''

    def in_line(self, line):
        self.lines.append(line)

    