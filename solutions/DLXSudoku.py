class BruteForceDum:
    def __init__(self, board):
        self.board = board

    
    def is_completely_valid(self, board):
        # Проверка строк
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] != 0:
                    if board[i][j] in seen:
                        return False
                    seen.add(board[i][j])
        
        # Проверка столбцов
        for j in range(9):
            seen = set()
            for i in range(9):
                if board[i][j] != 0:
                    if board[i][j] in seen:
                        return False
                    seen.add(board[i][j])
        
        # Проверка блоков 3x3
        for block_row in range(0, 9, 3):
            for block_col in range(0, 9, 3):
                seen = set()
                for i in range(block_row, block_row + 3):
                    for j in range(block_col, block_col + 3):
                        if board[i][j] != 0:
                            if board[i][j] in seen:
                                return False
                            seen.add(board[i][j])
        return True
    
    def is_partial_valid(self, board, row, col):
        num = board[row][col]
        
        # Проверка строки
        for j in range(9):
            if j != col and board[row][j] == num:
                return False
        
        # Проверка столбца
        for i in range(9):
            if i != row and board[i][col] == num:
                return False
        
        # Проверка блока 3x3
        block_row = (row // 3) * 3
        block_col = (col // 3) * 3
        for i in range(block_row, block_row + 3):
            for j in range(block_col, block_col + 3):
                if i != row and j != col and board[i][j] == num:
                    return False
        
        return True
    
    def solve_recursive(self, board, pos):
        if pos >= 81:
            return self.is_completely_valid(board)
        
        row = pos // 9
        col = pos % 9
        
        if board[row][col] != 0:
            return self.solve_recursive(board, pos + 1)
        
        for num in range(1, 10):
            board[row][col] = num
            if self.is_partial_valid(board, row, col):
                if self.solve_recursive(board, pos + 1):
                    return True
        
        board[row][col] = 0
        return False
    
    def solve(self):
        board_copy = [row[:] for row in self.board]
        
        if self.solve_recursive(board_copy, 0):
            return board_copy
        else:
            return None
        
def brute_force_sudoku_but_smarter(board):
        solver = BruteForceDum(board)
        return solver.solve()