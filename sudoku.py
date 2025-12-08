from solutions.OptimizedBruteForce import brute_force_sudoku_but_smarter
from solutions.BruteForceSudoku import brute_force_sudoku
from solutions.DLXSudoku import solve_sudoku_dlx


print("Введите судоку построчно, 0 это пустая клетка")

sudoku = []
for i in range(9):
    ins = input(f"Введите строку {i+1}\n")
    row = []
    for j in range(9):
        row.append(int(ins[j]))
    sudoku.append(row)

print("Исходное судоку:")
for row in sudoku:
    print(row)

print("\nРешение с использованием Dancing Links:")
solution = solve_sudoku_dlx(sudoku)

if solution:
    for row in solution:
        for i in row:
            print(i,end="")
        print()
else:
    print("Решение не найдено!")

print("\nРешение с использованием оптимизированного перебора")
solution = brute_force_sudoku_but_smarter(sudoku)

if solution:
    for row in solution:
        print(row)
else:
    print("Решение не найдено!")

print("\nРешение с использованием перебора")
#solution = brute_force_sudoku(sudoku)
solution = brute_force_sudoku(sudoku)

if solution:
    for row in solution:
        print(row)
else:
    print("Решение не найдено!")