from collections import deque

def bfs(start, goal):
    moves = [(-1,0),(1,0),(0,-1),(0,1)]
    queue = deque([(start, [])])
    visited = {tuple(start)}

    while queue:
        state, path = queue.popleft()
        if state == goal: return path + [state]
        i = state.index(0)
        x, y = divmod(i, 3)

        for dx, dy in moves:
            nx, ny = x+dx, y+dy
            if 0<=nx<3 and 0<=ny<3:
                ni = nx*3 + ny
                new = state[:]
                new[i], new[ni] = new[ni], new[i]
                if tuple(new) not in visited:
                    visited.add(tuple(new))
                    queue.append((new, path+[state]))

def show(state):
    for i in range(0,9,3): print(state[i:i+3])
    print()

start = [1,2,3,4,0,6,7,5,8]
goal  = [1,2,3,4,5,6,7,8,0]

print("Initial State:")
show(start)
print("Solving...\n")

solution = bfs(start, goal)
for step, s in enumerate(solution):
    print(f"Step {step}:")
    show(s)