
# Assignment 1: Simple Reflex Vacuum Cleaner Agent

def vacuum_cleaner():
    print("\n--- Vacuum Cleaner Agent ---")

    rooms = {}
    n = int(input("Enter number of rooms: "))

    for i in range(n):
        name = input(f"Enter room {i + 1} name: ").strip()
        status = input(f"Enter status of {name} (Dirty/Clean): ").strip().lower()

        while status not in ["dirty", "clean"]:
            status = input("Enter only Dirty or Clean: ").strip().lower()

        rooms[name] = status

    current = input("\nEnter starting room: ").strip()

    if current not in rooms:
        print("Invalid starting room!")
        return

    room_names = list(rooms.keys())

    print("\n--- Agent Execution ---")

    while True:
        if rooms[current] == "dirty":
            print(f"{current} is Dirty -> Suck")
            rooms[current] = "clean"
        else:
            print(f"{current} is Clean -> No action")

        if all(status == "clean" for status in rooms.values()):
            break

        index = room_names.index(current)
        current = room_names[(index + 1) % len(room_names)]
        print(f"Moving to {current}")

    print("\n--- Final Room Status ---")

    for room, status in rooms.items():
        print(f"{room}: {status.capitalize()}")

    print("\nAll rooms are clean!")


if __name__ == "__main__":
    vacuum_cleaner()
