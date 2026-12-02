
# Assignment 3: Uniform Cost Search (UCS)
# With Input Validation

import heapq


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

    # Maximum possible edges
    max_edges = n * (n - 1) // 2

    print(f"\nMaximum possible edges: {max_edges}")

    e = get_integer(
        "Enter number of edges: ",
        minimum=0,
        maximum=max_edges
    )

    # Enter weighted edges
    for i in range(e):
        while True:
            edge = input(
                f"Enter edge {i + 1} (A B cost): "
            ).strip().upper().split()

            if len(edge) != 3:
                print("Invalid input! Example: A B 5")
                continue

            u, v, cost_input = edge

            if u not in graph or v not in graph:
                print("Invalid vertices! Enter existing vertices.")
                continue

            if u == v:
                print("Self-loops are not allowed!")
                continue

            if any(neighbor == v for neighbor, _ in graph[u]):
                print("Duplicate edge! This connection already exists.")
                continue

            try:
                cost = float(cost_input)

                if cost < 0:
                    print("Negative edge costs are not allowed in UCS!")
                    continue

                if not float("inf") > cost:
                    print("Cost must be a finite number!")
                    continue

            except ValueError:
                print("Invalid cost! Enter a numeric value.")
                continue

            break

        graph[u].append((v, cost))
        graph[v].append((u, cost))

    return graph


def uniform_cost_search(graph, start, goal):
    priority_queue = [(0, start, [start])]
    best_cost = {start: 0}

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        # Ignore outdated entries
        if cost > best_cost[node]:
            continue

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost

            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor, path + [neighbor])
                )

    return None, None


def main():
    print("\n--- Uniform Cost Search ---")

    graph = create_graph()

    print("\nGraph:", graph)

    while True:
        start = input("\nEnter starting vertex: ").strip().upper()

        if start in graph:
            break

        print("Invalid starting vertex! Enter an existing vertex.")

    while True:
        goal = input("Enter goal vertex: ").strip().upper()

        if goal in graph:
            break

        print("Invalid goal vertex! Enter an existing vertex.")

    if start == goal:
        print("\nStarting and goal vertices are the same.")
        print("Optimal Path:", start)
        print("Minimum Path Cost: 0")
        return

    path, cost = uniform_cost_search(graph, start, goal)

    if path is not None:
        print("\nOptimal Path:", " -> ".join(path))
        print("Minimum Path Cost:", cost)
    else:
        print("\nNo path exists between the given vertices.")


if __name__ == "__main__":
    main()
