from itertools import combinations
from pysat.solvers import Glucose4


#Símbolos proposicionais aqui
mapping_to_int = {}  # "7_1_2_3_2" -> inteiro (o solver só entende número)
mapping_from_int = {}  # inteiro -> "7_1_2_3_2" (pra ler a resposta depois)
counter_mapping = 1

# 9 quadrantes x 9 casas x 9 valores = 729 proposições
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
    # descobre o quadrante e a posição dentro dele a partir da linha e coluna (1 a 9)
    quadrant_i = (row - 1) // 3 + 1
    matrix_i = (row - 1) % 3 + 1
    quadrant_j = (col - 1) // 3 + 1
    matrix_j = (col - 1) % 3 + 1
    return mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]


#Regras/Restrições do Sudoku
def exactly_one_of(literals):
    clauses = [literals]  # pelo menos um é verdadeiro
    for x, y in combinations(literals, 2):
        clauses.append([-x, -y])  # no máximo um (dois não podem ser verdadeiros juntos)
    return clauses


def cells_constraint():
    # cada casa tem um número só
    clauses = []
    for row in range(1, 10):
        for col in range(1, 10):
            literals = [get_literal(value, row, col) for value in range(1, 10)]
            clauses += exactly_one_of(literals)
    return clauses


def rows_constraint():
    # cada número aparece uma vez por linha
    clauses = []
    for value in range(1, 10):
        for row in range(1, 10):
            literals = [get_literal(value, row, col) for col in range(1, 10)]
            clauses += exactly_one_of(literals)
    return clauses


def columns_constraint():
    # cada número aparece uma vez por coluna
    clauses = []
    for value in range(1, 10):
        for col in range(1, 10):
            literals = [get_literal(value, row, col) for row in range(1, 10)]
            clauses += exactly_one_of(literals)
    return clauses


def quadrants_constraint():
    # cada número aparece uma vez por bloco 3x3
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


# as regras são as mesmas pra qualquer sudoku só as dicas mudam
formula = (
    cells_constraint()
    + rows_constraint()
    + columns_constraint()
    + quadrants_constraint()
)





#Resolver
def get_hints(board):
    # números já preenchidos viram cláusulas de um literal só (0 = vazio)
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
        return None  # sem solução

    # monta o tabuleiro de volta, só olha os literais positivos 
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


#Verificar (sem SAT), confere se uma grade completa é válida
def verifica(grade):
    numbers = list(range(1, 10))
    for i in range(9):
        if sorted(grade[i]) != numbers:  # linha
            return False
        if sorted(grade[j][i] for j in range(9)) != numbers:  # coluna
            return False
    for block_row in (0, 3, 6):
        for block_col in (0, 3, 6):
            block = [grade[block_row + i][block_col + j] for i in range(3) for j in range(3)]
            if sorted(block) != numbers:  # bloco 3x3
                return False
    return True