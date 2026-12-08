import random

# input graph and heuristics
graph = {
    'S': [('A', 1), ('B', 4)],
    'A': [('C', 2), ('D', 5)],
    'B': [('D', 1)],
    'C': [('G', 7)],
    'D': [('G', 3)],
    'G': []
}

heuristic = {
    'S': 7,
    'A': 6,
    'B': 2,
    'C': 4,
    'D': 1,
    'G': 0
}

def bestFirstSearch(adj_graph, start, goal, h_values):
    """
    best first search uses a heuristic to explore the most
    promising node first. it keeps track of visited nodes
    to avoid infinite loops in the graph.
    """
    # open_list stores nodes to be visited: (node_name, h_value)
    open_list = [(start, h_values[start])]
    visited = []

    # keep track of the path taken
    path = []

    print("starting search from:", start)

    while open_list:
        # sort by heuristic value so the smallest is at the start
        # no fancy priority queue, just basic list sorting
        open_list.sort(key=lambda x: x[1])

        # pick the node with the lowest heuristic
        current_node, current_h = open_list.pop(0)

        if current_node in visited:
            continue

        path.append(current_node)
        visited.append(current_node)

        print("visiting:", current_node, "(h=" + str(current_h) + ")")

        # check if we reached the goal
        if current_node == goal:
            print("goal reached!")
            return path

        # add neighbors to the open list
        neighbors = adj_graph.get(current_node, [])
        for neighbor in neighbors:
            name = neighbor[0]
            if name not in visited:
                h = h_values[name]
                open_list.append((name, h))

    return None

if __name__ == "__main__":
    result_path = bestFirstSearch(graph, 'S', 'G', heuristic)

    if result_path:
        # format the path with arrows
        print("\nfinal path found:")
        for i in range(len(result_path)):
            if i == len(result_path) - 1:
                print(result_path[i])
            else:
                print(result_path[i], "->", end=" ")
    else:
        print("no path found to goal.")
