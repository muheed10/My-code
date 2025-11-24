from collections import deque 

def is_safe(state): 
    M_left, C_left, M_right, C_right, _ = state 
    if M_left < 0 or C_left < 0 or M_right < 0 or C_right < 0: 
        return False
    
    if (M_left > 0 and M_left < C_left) or (M_right > 0 and M_right < C_right): 
        return False  
    return True 

def get_possible_states(state): 
    M_left, C_left, M_right, C_right, boat_position = state 
    next_states = [] 
    
     
    moves = [ 
        (1, 0), (0, 1),  
        (2, 0), (0, 2),  
        (1, 1)           
    ] 
    
    for m, c in moves: 
        if boat_position == 0:  
            new_state = (M_left - m, C_left - c, M_right + m, C_right + c, 1) 
        else:   
            new_state = (M_left + m, C_left + c, M_right - m, C_right - c, 0) 
         
        if is_safe(new_state): 
            next_states.append(new_state) 
     
    return next_states 
 
 
def solve_missionaries_and_cannibals(): 
    initial_state = (3, 3, 0, 0, 0)  
    goal_state = (0, 0, 3, 3, 1)      
     

    queue = deque([(initial_state, [])])   
    visited = set()  
    visited.add(initial_state) 
     
    while queue: 
        current_state, path = queue.popleft() 
         
       
        if current_state == goal_state: 
            return path + [current_state] 
         
         
        for next_state in get_possible_states(current_state): 
            if next_state not in visited: 
                visited.add(next_state) 
                queue.append((next_state, path + [current_state])) 
     
    return None  
 

def display_solution(solution): 
    if solution: 
        print("Solution steps:") 
        for i, step in enumerate(solution): 
            M_left, C_left, M_right, C_right, boat_position = step 
            
            print(f"Step {i}: "
                  f"Left Bank: {M_left}M, {C_left}C | Boat on {'Left' if boat_position == 0 else 'Right'} | " 
                  f"Right Bank: {M_right}M, {C_right}C") 
    else: 
        print("No solution found.") 
 
if __name__ == "__main__": 
    solution = solve_missionaries_and_cannibals() 
    display_solution(solution)