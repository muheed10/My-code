from collections import deque

def print_path(parent, state):
    path = []
    while state is not None:
        path.append(state)
        state = parent[state]
    
    path.reverse()
    
    print("-" * 30)
    print("Solution Steps:")
    print("-" * 30)
    
    for i, step in enumerate(path):
        
        print(f"Step {i}: Jug1={step[0]}  Jug2={step[1]}")

def water_jug_problem(jug1_capacity, jug2_capacity, target):
    visited = set()
    parent = {}

    start = (0, 0)
    queue = deque([start])
    parent[start] = None
    visited.add(start)

    while queue:
      
        x, y = queue.popleft()

        if x == target or y == target:
            print(f"\nTarget of {target} liters found!")
            print_path(parent, (x, y))
            return True

       
        possible_states = [
            (jug1_capacity, y),  
            (x, jug2_capacity),  
            (0, y),              
            (x, 0),              
            
           
            (x - min(x, jug2_capacity - y), y + min(x, jug2_capacity - y)),
            
            
            (x + min(y, jug1_capacity - x), y - min(y, jug1_capacity - x)),
        ]

        for state in possible_states:
            if state not in visited:
                visited.add(state)
                parent[state] = (x, y)
                queue.append(state)

    print("No solution found.")
    return False


if __name__ == "__main__":
    jug1_capacity = 4
    jug2_capacity = 3
    target = 2
    
    water_jug_problem(jug1_capacity, jug2_capacity, target)