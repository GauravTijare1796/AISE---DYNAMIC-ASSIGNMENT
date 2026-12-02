# Assignment 4: Greedy Best-First Search and A* Search
# With Input Validation

import heapq
import math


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


def get_number(prompt):
    while True:
        try:
            value = float(input(prompt))

            if not math.isfinite(value) or value < 0:
                print("Enter a finite, non-negative number.")
                continue

            return value

        except ValueError:
            print("Invalid input! Enter a numeric value.")


def create_graph():
    graph = {}
    heuristic = {}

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

    # Enter heuristic values
    print("\nEnter heuristic values:")

    for vertex in graph:
        heuristic[vertex] = get_number(f"h({vertex}): ")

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
                print("Duplicate edge! Connection already exists.")
                continue

            try:
                cost = float(cost_input)

                if not math.isfinite(cost) or cost < 0:
                    print("Cost must be finite and non-negative!")
                    continue

            except ValueError:
                print("Invalid cost! Enter a numeric value.")
                continue

            break

        graph[u].append((v, cost))
        graph[v].append((u, cost))

    return graph, heuristic


def informed_search(graph, heuristic, start, goal, algorithm):
    # Priority queue: (priority, cost, node, path)
    pq = [(heuristic[start], 0, start, [start])]

    best_cost = {start: 0}

    while pq:
        priority, cost, node, path = heapq.heappop(pq)

        if cost > best_cost.get(node, float("inf")):
            continue

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node]:
            new_cost = cost + edge_cost

            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost

                if algorithm == "1":
                    new_priority = heuristic[neighbor]
                else:
                    new_priority = new_cost + heuristic[neighbor]

                heapq.heappush(
                    pq,
                    (
                        new_priority,
                        new_cost,
                        neighbor,
                        path + [neighbor]
                    )
                )

    return None, None


def main():
    print("\n--- Greedy Best-First Search and A* Search ---")

    graph, heuristic = create_graph()

    print("\nGraph:", graph)
    print("Heuristic Values:", heuristic)

    while True:
        start = input("\nEnter starting vertex: ").strip().upper()

        if start in graph:
            break

        print("Invalid starting vertex!")

    while True:
        goal = input("Enter goal vertex: ").strip().upper()

        if goal in graph:
            break

        print("Invalid goal vertex!")

    print("\nSelect Algorithm:")
    print("1. Greedy Best-First Search")
    print("2. A* Search")

    while True:
        choice = input("Enter choice (1 or 2): ").strip()

        if choice in ["1", "2"]:
            break

        print("Invalid choice! Enter 1 or 2.")

    if start == goal:
        print("\nPath:", start)
        print("Path Cost: 0")
        return

    path, cost = informed_search(
        graph, heuristic, start, goal, choice
    )

    if path is not None:
        name = (
            "Greedy Best-First Search"
            if choice == "1"
            else "A* Search"
        )

        print(f"\n--- {name} Result ---")
        print("Path:", " -> ".join(path))
        print("Path Cost:", cost)
    else:
        print("\nNo path exists between the given vertices.")


if __name__ == "__main__":
    main()
