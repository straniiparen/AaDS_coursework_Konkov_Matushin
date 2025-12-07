
class DLXNode:
    """Узел для структуры данных Dancing Links"""
    def __init__(self, row=0):
        self.left = self.right = self.up = self.down = self
        self.column = self
        self.row = row
        self.size = 0  # используется только для заголовков столбцов


class SudokuDLX:
    """Решатель судоку с использованием Dancing Links (Algorithm X)"""
    
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.N = 9  # стандартный размер судоку
        self.box_size = 3
        self.header = None
        self.solution = []
        self.rows_info = []  # хранит информацию о строках матрицы
        
    def create_dlx_matrix(self):
        """Создает матрицу точного покрытия для судоку"""
        # 4 типа ограничений для судоку:
        # 1. Cell constraint: каждая ячейка должна содержать одну цифру (81 ограничений)
        # 2. Row constraint: каждая цифра должна быть в каждой строке (81 ограничений)
        # 3. Column constraint: каждая цифра должна быть в каждом столбце (81 ограничений)
        # 4. Box constraint: каждая цифра должна быть в каждом квадрате 3x3 (81 ограничений)
        # Итого: 324 ограничения
        
        # Каждая возможная позиция (ячейка) с цифрой - это строка в матрице
        # Всего строк: 9x9x9 = 729
        total_constraints = 4 * self.N * self.N
        total_rows = self.N * self.N * self.N
        
        # Создаем заголовочный узел
        self.header = DLXNode()
        
        # Создаем узлы-заголовки столбцов для каждого ограничения
        col_nodes = []
        for i in range(total_constraints):
            col_node = DLXNode()
            col_node.left = self.header.left
            col_node.right = self.header
            col_node.left.right = col_node
            self.header.left = col_node
            col_nodes.append(col_node)
        
        # Создаем матрицу точного покрытия
        self.rows_info = []  # (row, col, num) для каждой строки
        
        for row in range(self.N):
            for col in range(self.N):
                # Если в ячейке уже есть число, берем только его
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
                    
                    # Создаем узлы для этой строки
                    row_nodes = []
                    for constraint in constraints:
                        node = DLXNode(row=len(self.rows_info))
                        node.column = col_nodes[constraint]
                        
                        # Добавляем в конец столбца
                        node.up = node.column.up
                        node.down = node.column
                        node.up.down = node
                        node.column.up = node
                        
                        node.column.size += 1
                        row_nodes.append(node)
                    
                    # Связываем узлы строки по горизонтали
                    for i in range(len(row_nodes)):
                        row_nodes[i].left = row_nodes[(i - 1) % len(row_nodes)]
                        row_nodes[i].right = row_nodes[(i + 1) % len(row_nodes)]
                    
                    # Сохраняем информацию о строке
                    self.rows_info.append((row, col, num))
        
        return col_nodes
    
    def cover(self, column):
        """Удаляет столбец и все связанные с ним строки"""
        # Удаляем столбец из списка заголовков
        column.right.left = column.left
        column.left.right = column.right
        
        # Удаляем все строки в этом столбце
        row = column.down
        while row != column:
            # Удаляем все узлы в строке из их столбцов
            node = row.right
            while node != row:
                node.down.up = node.up
                node.up.down = node.down
                node.column.size -= 1
                node = node.right
            row = row.down
    
    def uncover(self, column):
        """Восстанавливает столбец и все связанные с ним строки"""
        # Восстанавливаем строки в обратном порядке
        row = column.up
        while row != column:
            node = row.left
            while node != row:
                node.column.size += 1
                node.down.up = node
                node.up.down = node
                node = node.left
            row = row.up
        
        # Восстанавливаем столбец в список заголовков
        column.right.left = column
        column.left.right = column
    
    def search(self, solution):
        """Рекурсивный поиск решения с возвратом"""
        # Если больше нет столбцов, решение найдено
        if self.header.right == self.header:
            return True
        
        # Выбираем столбец с минимальным размером (эвристика)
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
        
        # Покрываем выбранный столбец
        self.cover(selected_col)
        
        # Перебираем все строки в выбранном столбце
        row = selected_col.down
        while row != selected_col:
            # Добавляем строку в решение
            solution.append(row)
            
            # Покрываем все столбцы, которые пересекаются с этой строкой
            node = row.right
            while node != row:
                self.cover(node.column)
                node = node.right
            
            # Рекурсивно ищем дальше
            if self.search(solution):
                return True
            
            # Если не получилось, удаляем строку из решения
            solution.pop()
            
            # Восстанавливаем столбцы
            node = row.left
            while node != row:
                self.uncover(node.column)
                node = node.left
            
            row = row.down
        
        # Восстанавливаем выбранный столбец
        self.uncover(selected_col)
        return False
    
    def solve(self):
        """Основной метод решения судоку"""
        # Создаем матрицу DLX
        self.create_dlx_matrix()
        
        # Ищем решение
        solution_nodes = []
        if self.search(solution_nodes):
            # Создаем решенное судоку
            solved = [[0] * self.N for _ in range(self.N)]
            
            for node in solution_nodes:
                # Находим информацию о строке
                row_info = self.rows_info[node.row]
                solved[row_info[0]][row_info[1]] = row_info[2]
            
            return solved
        return None


def solve_sudoku_dlx(puzzle):
    """
    Решает судоку с использованием алгоритма Dancing Links
    
    Args:
        puzzle: список списков 9x9, где 0 обозначает пустую клетку
    
    Returns:
        Решенное судоку или None, если решения нет
    """
    solver = SudokuDLX(puzzle)
    return solver.solve()
