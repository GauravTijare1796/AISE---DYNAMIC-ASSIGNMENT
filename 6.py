
def get_integer(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input! Enter an integer.")


def get_unique_names(prompt, count):
    while True:
        names = input(prompt).strip().split()

        if len(names) != count:
            print(f"Enter exactly {count} names.")
            continue

        if len(set(names)) != len(names):
            print("Duplicate names are not allowed.")
            continue

        return names


def backtracking(regions, colors, graph, assignment):
    # All regions have been assigned a color
    if len(assignment) == len(regions):
        return True

    # Select the next unassigned region
    unassigned = [r for r in regions if r not in assignment]
    region = max(unassigned, key=lambda r: len(graph[r]))

    # Try each available color
    for color in colors:
        valid = True

        # Check neighboring regions
        for neighbor in graph[region]:
            if assignment.get(neighbor) == color:
                valid = False
                break

        if valid:
            assignment[region] = color

            if backtracking(regions, colors, graph, assignment):
                return True

            # Backtrack if this color does not lead to a solution
            del assignment[region]

    return False


def main():
    print("===== MAP COLORING USING CSP BACKTRACKING =====")

    # Input regions
    n = get_integer("Enter number of regions: ", 1)

    regions = get_unique_names(
        f"Enter {n} unique region names separated by spaces: ",
        n
    )

    # Input colors
    color_count = get_integer("Enter number of colors: ", 1)

    colors = get_unique_names(
        f"Enter {color_count} unique color names separated by spaces: ",
        color_count
    )

    # Initialize graph
    graph = {region: set() for region in regions}

    # Input neighboring relationships
    max_edges = n * (n - 1) // 2

    while True:
        edge_count = get_integer("Enter number of neighboring pairs: ", 0)

        if edge_count > max_edges:
            print(f"Maximum possible neighboring pairs: {max_edges}")
        else:
            break

    print("\nEnter neighboring pairs (example: A B):")

    edges = set()

    for i in range(edge_count):
        while True:
            edge = input(f"Pair {i + 1}: ").strip().split()

            if len(edge) != 2:
                print("Invalid format! Enter exactly two region names.")
                continue

            a, b = edge

            if a not in graph or b not in graph:
                print("Error! Both regions must exist.")
                continue

            if a == b:
                print("A region cannot be its own neighbor.")
                continue

            key = frozenset((a, b))

            if key in edges:
                print("Duplicate neighboring pair!")
                continue

            edges.add(key)
            graph[a].add(b)
            graph[b].add(a)
            break

    # Solve CSP
    assignment = {}

    print("\n===== RESULT =====")

    if backtracking(regions, colors, graph, assignment):
        print("Valid coloring found!\n")

        for region in regions:
            print(f"{region} -> {assignment[region]}")

    else:
        print("No valid coloring exists with the given colors.")


if __name__ == "__main__":
    main()
