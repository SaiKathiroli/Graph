class Graph:
    def __init__(self,n,edges):
        self.n=n
        self.edges=edges
        self.adjacency_list = None

    def prepare(self):
        dict_keys = {x:[] for x in range(self.n)}
        for x in self.edges:
            if (x[0] != x[1]) and x[0] not in dict_keys[x[1]] and x[1] not in dict_keys[x[0]]:
                dict_keys[x[0]].append(x[1])
                dict_keys[x[1]].append(x[0])
        self.adjacency_list = dict_keys

    def display(self):
        for key,value in self.adjacency_list.items():
            print(f"{key}: {value}")

a = Graph(4,[(0, 1),(0,1), (0, 2), (1, 3), (2, 3)])
a.prepare()
a.display()

b = Graph(5,[(1,1), (2,2)])
b.prepare()
b.display()
