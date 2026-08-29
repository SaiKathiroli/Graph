class EdgeListGraph:
    def __init__(self, graph_list=None):
        self.dict_representation = {}
        for index,value in enumerate(graph_list):
            node_1 = value[0]
            node_2 = value[1]
            if node_1 not in self.dict_representation and (node_1 != node_2):
                self.dict_representation[node_1] = [node_2]
            elif node_1 != node_2:
                self.dict_representation[node_1].append(node_2)
            if node_2 not in self.dict_representation and (node_1 != node_2):
                self.dict_representation[node_2] = [node_1]
            elif node_1 != node_2:
                self.dict_representation[node_2].append(node_1)
        for key,value in self.dict_representation.items():
            self.dict_representation[key] = list(set(value))
        self.dict_representation = dict(sorted(self.dict_representation.items()))
        print(self.dict_representation)



a = EdgeListGraph([(0, 1),(0,1), (0, 2), (1, 3), (2, 3)])
b = EdgeListGraph([(0, 3), (1, 2), (2, 3), (3,3)])
