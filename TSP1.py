import itertools

def calculate_total_distance(path, distance_matrix):
    total_distance = 0
    for i in range(len(path) - 1):
        total_distance += distance_matrix[path[i]][path[i+1]]
    total_distance += distance_matrix[path[-1]][path[0]]
    return total_distance

def travelling_salesman_bruteforce(distance_matrix):
    n = len(distance_matrix)
    cities = list(range(1, n))
    permutations = itertools.permutations(cities)
    min_distance = float('inf')
    best_path = None
    for perm in permutations:
        current_path = [0] + list(perm)
        current_distance = calculate_total_distance(current_path, distance_matrix)
        if current_distance < min_distance:
            min_distance = current_distance
            best_path = current_path
    return best_path, min_distance

def display_solution(path, distance):
    print(f"The best path is: {' -> '.join(map(str, path))}")
    print(f"The minimum distance is: {distance}")

if __name__ == "__main__":
    distance_matrix = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    best_path, min_distance = travelling_salesman_bruteforce(distance_matrix)
    display_solution(best_path, min_distance)
