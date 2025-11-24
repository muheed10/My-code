def is_safe(board, row, col, N): 
   
    for i in range(row): 
        if board[i][col] == 1: 
            return False 
    
    for i, j in zip(range(row - 1, -1, -1), range(col - 1, -1, -1)): 
        if board[i][j] == 1: 
            return False 
     
   
    for i, j in zip(range(row - 1, -1, -1), range(col + 1, N)): 
        if board[i][j] == 1: 
            return False 
     
    return True 
 
def solve_nqueens(board, row, N): 
    
    if row >= N: 
        return True 
     
     
    for col in range(N): 
        if is_safe(board, row, col, N): 
            board[row][col] = 1  
            if solve_nqueens(board, row + 1, N): 
                return True 
            board[row][col] = 0 
 
    return False 
 
def print_board(board, N): 
    for i in range(N): 
        for j in range(N): 
            print('Q' if board[i][j] == 1 else '.', end=" ") 
        print() 
 
def nqueens(N): 
    board = [[0] * N for _ in range(N)]
     
    if solve_nqueens(board, 0, N): 
        print_board(board, N) 
    else: 
        
        print("No solution exists") 

if __name__ == "__main__": 
    N = 8 
    nqueens(N)