from collections import deque,defaultdict
def BFS(graph,start):
    visited_nodes=set()
    queue=deque([start])

    while queue:
        node=queue.popleft()

        if node not in visited_nodes:
            print(node,end='->')
            visited_nodes.add(node)
            queue.extend(graph[node])
graph=defaultdict(list)

graph["A"] = ["B", "C", "D"]
graph["B"] = ["E", "F", "G", "H"]
graph["C"] = ["E", "F", "G", "H"]
graph["D"] = ["E", "F", "G", "H"]
graph["E"] = ["I"]
graph["F"] = ["I"]
graph["G"] = ["I"]
graph["H"] = ["I"]
graph["I"] = [] 


BFS(graph,"A")
