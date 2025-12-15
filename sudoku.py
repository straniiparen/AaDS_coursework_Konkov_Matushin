from solutions.OptimizedBruteForce import brute_force_sudoku_but_smarter
from solutions.BruteForceSudoku import brute_force_sudoku
from solutions.DLXSudoku import solve_sudoku_dlx

def read_sudoku(file):
    try:
        with open(file, "r") as f:
            sudoku = []
            for line in f:
                line = line.strip()
                if not line:
                    continue
                digits = [ch for ch in line if ch.isdigit()]
                if digits:
                    row_digits = digits[:9]
                    row = []
                    for digit in row_digits:
                        row.append(int(digit))
                    while len(row) < 9:
                        row.append(0)
                    sudoku.append(row)
                    if len(sudoku) == 9:
                        break
            while len(sudoku) < 9:
                sudoku.append([0] * 9)
            return sudoku
    except FileNotFoundError:
        print("Файл sudoku.txt не найден")
        return None


def print_sudoku(sudoku):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("| ", end="")
            value = sudoku[i][j]
            print(f"{value if value != 0 else '.'} ", end="")
        print()
def print_sudoku_file(sudoku):
    with open(f"solution.txt", "w") as f:
        for i in range(9):
            for j in range(9):
                value = sudoku[i][j]
                print(f"{value}", end="", file=f)
            print(file=f)

def main():
    print("Чтение судоку из файла sudoku.txt...")
    sudoku = read_sudoku("sudoku.txt")
    if sudoku is None:
        print("Ошибка")
        return
    empty_cells = sum(row.count(0) for row in sudoku)
    if empty_cells == 0:
        print("Судоку ужу решено")
        return
    print("\n")
    print(f"Количество пустых клеток: {empty_cells}")
    print("\n")
    print("Исходное судоку:")
    print_sudoku(sudoku)

    print("\n")
    print("Решение с использованием Dancing Links:")
    solution = solve_sudoku_dlx(sudoku)
    if solution:
        print_sudoku(solution)
        print_sudoku_file(solution)
    else:
        print("Решение не найдено!")

    print("\n")
    print("Решение с использованием оптимизированного перебора:")
    solution = brute_force_sudoku_but_smarter(sudoku)
    if solution:
        print_sudoku(solution)
    else:
        print("Решение не найдено!")

    print("\n")
    print("Решение с использованием перебора:")
    if empty_cells > 6:
        print("Обычный перебор будет работать долго")
        print("Хотите продолжить?")
        answer = input()
        if answer == "да":
            solution = brute_force_sudoku(sudoku)
            if solution:
                print_sudoku(solution)
            else:
                print("Решение не найдено!")
        elif answer == "нет":
            print("Завершение работы.")

    else:
        solution = brute_force_sudoku(sudoku)
        if solution:
            print_sudoku(solution)
        else:
            print("Решение не найдено!")

if __name__ == "__main__":
    main()

