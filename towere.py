def tower_of_hanoi(n, source, destination, auxiliary):
    if n == 1:
        print(f"Move disc 1 from {source} to {destination}")
        return
    tower_of_hanoi(n-1, source, auxiliary, destination)
    print(f"Move disc {n} from {source} to {destination}")
    tower_of_hanoi(n-1, auxiliary, destination, source)

def start_tower_of_hanoi(n):
    print(f"Solving Tower of Hanoi for {n} discs:")
    tower_of_hanoi(n, 'A', 'C', 'B')

start_tower_of_hanoi(3)
