from itertools import product

class BruteForceDum:
    
    def is_completely_valid(self, board):
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] != 0:
                    if board[i][j] in seen:
                        return False
                    seen.add(board[i][j])
        
        for j in range(9):
            seen = set()
            for i in range(9):
                if board[i][j] != 0:
                    if board[i][j] in seen:
                        return False
                    seen.add(board[i][j])
        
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
    

        
    def brute_force(self, board):
        zeros = 0
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    zeros += 1

        for comb in product('123456789',repeat=zeros):
            t = 0
            board_copy = [row[:] for row in board]
            for row in board_copy:
                for n,i in enumerate(row):
                    if i == 0:
                        row[n] = int(comb[t])
                        t += 1


            if self.is_completely_valid(board_copy):
                return board_copy

def brute_force_sudoku(board):
        board_copy = [row[:] for row in board]
        
        solver = BruteForceDum()
        return solver.brute_force(board_copy)