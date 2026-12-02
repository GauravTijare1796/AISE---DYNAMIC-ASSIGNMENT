
# Assignment 2: BFS and DFS Graph Traversal
# With Input Validation

from collections import deque


def get_integer(prompt, minimum=0, maximum=None):
    while True:
        try:
            value = int(input(prompt))

            if value < minimum:
                print(f"Value must be at least {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Maximum allowed value is {maximum}.")
                continue

            return value

        except ValueError:
            print("Invalid input! Enter a whole number.")


def create_graph():
    graph = {}

    # Number of vertices
    n = get_integer("Enter number of vertices: ", minimum=1)

    # Enter unique vertices
    for i in range(n):
        while True:
            vertex = input(f"Enter vertex {i + 1}: ").strip().upper()

            if not vertex:
                print("Vertex name cannot be empty!")
            elif vertex in graph:
                print("Duplicate vertex! Enter a different name.")
            else:
                graph[vertex] = []
                break

    # Maximum possible edges in an undirected simple graph
    max_edges = n * (n - 1) // 2

    print(f"\nMaximum possible edges: {max_edges}")

    e = get_integer(
        "Enter number of edges: ",
        minimum=0,
        maximum=max_edges
    )

    # Enter edges
    for i in range(e):
        while True:
            edge = input(
                f"Enter edge {i + 1} (A B): "
            ).strip().upper().split()

            if len(edge) != 2:
                print("Invalid input! Example: A B")
                continue

            u, v = edge

            if u not in graph or v not in graph:
                print("Invalid vertices! Enter existing vertices.")
                continue

            if u == v:
                print("Self-loops are not allowed!")
                continue

            if v in graph[u]:
                print("Duplicate edge! This connection already exists.")
                continue

            break

        graph[u].append(v)
        graph[v].append(u)

    return graph


def bfs(graph, start):
    visited = set()
    queue = deque([start])
    result = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            result.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return result


def dfs(graph, start):
    visited = set()
    stack = [start]
    result = []

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            result.append(node)

            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return result


def main():
    print("\n--- BFS and DFS Graph Traversal ---")

    graph = create_graph()

    print("\nGraph:", graph)

    while True:
        start = input("\nEnter starting vertex: ").strip().upper()

        if start in graph:
            break

        print("Invalid starting vertex! Enter an existing vertex.")

    print("\nBFS Traversal:", " -> ".join(bfs(graph, start)))
    print("DFS Traversal:", " -> ".join(dfs(graph, start)))


if __name__ == "__main__":
    main()
