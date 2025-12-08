
class DLXNode:
    """Узел для структуры данных Dancing Links"""
    def __init__(self, row=0):
        self.left = self.right = self.up = self.down = self
        self.column = self
        self.row = row
        self.size = 0  


class SudokuDLX:
    """Решатель судоку с использованием Dancing Links (Algorithm X)"""
    
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.N = 9  
        self.box_size = 3
        self.header = None
        self.solution = []
        self.rows_info = []  
        
    def create_dlx_matrix(self):
        total_constraints = 4 * self.N * self.N
        total_rows = self.N * self.N * self.N
        
        self.header = DLXNode()
        
        col_nodes = []
        for i in range(total_constraints):
            col_node = DLXNode()
            col_node.left = self.header.left
            col_node.right = self.header
            col_node.left.right = col_node
            self.header.left = col_node
            col_nodes.append(col_node)

        self.rows_info = []  
        
        for row in range(self.N):
            for col in range(self.N):
                numbers = [self.puzzle[row][col]] if self.puzzle[row][col] != 0 else range(1, 10)
                
                for num in numbers:
                    # Индексы ограничений
                    cell_constraint = row * self.N + col
                    row_constraint = self.N * self.N + row * self.N + (num - 1)
                    col_constraint = 2 * self.N * self.N + col * self.N + (num - 1)
                    box_constraint = 3 * self.N * self.N + (
                        (row // self.box_size) * self.box_size + (col // self.box_size)
                    ) * self.N + (num - 1)
                    
                    constraints = [cell_constraint, row_constraint, col_constraint, box_constraint]
                    
                    row_nodes = []
                    for constraint in constraints:
                        node = DLXNode(row=len(self.rows_info))
                        node.column = col_nodes[constraint]
                        
                        node.up = node.column.up
                        node.down = node.column
                        node.up.down = node
                        node.column.up = node
                        
                        node.column.size += 1
                        row_nodes.append(node)
                    
                    for i in range(len(row_nodes)):
                        row_nodes[i].left = row_nodes[(i - 1) % len(row_nodes)]
                        row_nodes[i].right = row_nodes[(i + 1) % len(row_nodes)]

                    self.rows_info.append((row, col, num))
        
        return col_nodes
    
    def cover(self, column):
        """Удаляет столбец и все связанные с ним строки"""
        column.right.left = column.left
        column.left.right = column.right
        
        row = column.down
        while row != column:
            node = row.right
            while node != row:
                node.down.up = node.up
                node.up.down = node.down
                node.column.size -= 1
                node = node.right
            row = row.down
    
    def uncover(self, column):
        """Восстанавливает столбец и все связанные с ним строки"""
        row = column.up
        while row != column:
            node = row.left
            while node != row:
                node.column.size += 1
                node.down.up = node
                node.up.down = node
                node = node.left
            row = row.up
        
        column.right.left = column
        column.left.right = column
    
    def search(self, solution):
        if self.header.right == self.header:
            return True
        
        # Выбираем столбец с минимальным размером 
        min_size = float('inf')
        selected_col = None
        col = self.header.right
        
        while col != self.header:
            if col.size < min_size:
                min_size = col.size
                selected_col = col
            col = col.right
        
        if min_size == 0:
            return False

        self.cover(selected_col)
        

        row = selected_col.down
        while row != selected_col:
            solution.append(row)
            
            node = row.right
            while node != row:
                self.cover(node.column)
                node = node.right
            
            if self.search(solution):
                return True
            
            solution.pop()
            
            node = row.left
            while node != row:
                self.uncover(node.column)
                node = node.left
            
            row = row.down
        
        self.uncover(selected_col)
        return False
    
    def solve(self):
        self.create_dlx_matrix()
        
        solution_nodes = []
        if self.search(solution_nodes):
            solved = [[0] * self.N for _ in range(self.N)]
            
            for node in solution_nodes:
                row_info = self.rows_info[node.row]
                solved[row_info[0]][row_info[1]] = row_info[2]
            
            return solved
        return None


def solve_sudoku_dlx(puzzle):
    solver = SudokuDLX(puzzle)
    return solver.solve()