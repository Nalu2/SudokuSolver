from itertools import combinations
from pysat.solvers import Glucose4


#Símbolos proposicionais aqui
mapping_to_int = {}
mapping_from_int = {}
counter_mapping = 1

for quadrant_i in range(1, 4):
    for quadrant_j in range(1, 4):
        for matrix_i in range(1, 4):
            for matrix_j in range(1, 4):
                for value in range(1, 10):
                    proposition = f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    mapping_to_int[proposition] = counter_mapping
                    mapping_from_int[counter_mapping] = proposition
                    counter_mapping += 1


def get_literal(value, row, col): #Número do literal proposicional que representa a célula (row, col) com o valor 'value'
    quadrant_i = (row - 1) // 3 + 1
    matrix_i = (row - 1) % 3 + 1
    quadrant_j = (col - 1) // 3 + 1
    matrix_j = (col - 1) % 3 + 1
    return mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]


#Regras/Restrições do Sudoku
def exactly_one_of(literals):
    clauses = [literals]
    for x, y in combinations(literals, 2):
        clauses.append([-x, -y])
    return clauses


def cells_constraint():
    clauses = []
    for row in range(1, 10):
        for col in range(1, 10):
            literals = [get_literal(value, row, col) for value in range(1, 10)]
            clauses += exactly_one_of(literals)
    return clauses


def rows_constraint():
    clauses = []
    for value in range(1, 10):
        for row in range(1, 10):
            literals = [get_literal(value, row, col) for col in range(1, 10)]
            clauses += exactly_one_of(literals)
    return clauses


def columns_constraint():
    clauses = []
    for value in range(1, 10):
        for col in range(1, 10):
            literals = [get_literal(value, row, col) for row in range(1, 10)]
            clauses += exactly_one_of(literals)
    return clauses


def quadrants_constraint():
    clauses = []
    for quadrant_i in range(1, 4):
        for quadrant_j in range(1, 4):
            for value in range(1, 10):
                literals = [
                    mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
                    for matrix_i in range(1, 4)
                    for matrix_j in range(1, 4)
                ]
                clauses += exactly_one_of(literals)
    return clauses


formula = (
    cells_constraint()
    + rows_constraint()
    + columns_constraint()
    + quadrants_constraint()
)

#Resolver
def get_hints(board):
    hints = []
    for row in range(1, 10):
        for col in range(1, 10):
            value = board[row - 1][col - 1]
            if value != 0:
                hints.append([get_literal(value, row, col)])
    return hints


def solve_sudoku(board):
    solver = Glucose4()
    for clause in formula + get_hints(board):
        solver.add_clause(clause)

    if not solver.solve():
        return None

    solution = [[0] * 9 for _ in range(9)]
    for literal in solver.get_model():
        if literal > 0:
            value, matrix_i, matrix_j, quadrant_i, quadrant_j = map(
                int, mapping_from_int[literal].split("_")
            )
            row = (quadrant_i - 1) * 3 + matrix_i
            col = (quadrant_j - 1) * 3 + matrix_j
            solution[row - 1][col - 1] = value
    return solution