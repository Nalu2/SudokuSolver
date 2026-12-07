import streamlit as st

from solver import solve_sudoku

st.set_page_config(page_title="Sudoku SAT (MUITO FODA)")

st.markdown( #Perdi mais tempo do que devia mexendo só aqui
    """
    <style>
    .block-container, [data-testid="stMainBlockContainer"], [data-testid="stAppViewBlockContainer"] { max-width: 520px !important; }
    [data-testid="stForm"] [data-testid="stVerticalBlock"], [data-testid="stForm"] [data-testid="stHorizontalBlock"] { gap: 0 !important; }
    [data-baseweb="input"], [data-baseweb="base-input"], [data-testid="stTextInputRootElement"] { border-radius: 0 !important; height: 2.8rem !important; }
    [data-testid="stForm"] input { text-align: center !important; font-size: 1.4rem !important; font-weight: 600; padding: 0 !important; height: 2.8rem !important; }
    [data-testid="stForm"] { max-width: 520px; margin: auto; }
    [data-testid="stForm"] [data-testid="stHorizontalBlock"] > div:nth-child(3n):not(:last-child) { border-right: 3px solid #FF7628; }
    .st-key-row2, .st-key-row5 { border-bottom: 3px solid #FF7628; }
    [data-testid="stFormSubmitButton"] { margin-top: 1rem; }
    [data-testid="stFormSubmitButton"] button { background: #FF7628; border-color: #FF7628; color: #FFFFFF; font-weight: 700; }
    table.sudoku { border-collapse: collapse; margin: 1rem auto; }
    table.sudoku td { width: 2.8rem; height: 2.8rem; text-align: center; font-size: 1.4rem; border: 1px solid #5a5a5a; }
    table.sudoku td.right { border-right: 3px solid #FF7628; }
    table.sudoku td.bottom { border-bottom: 3px solid #FF7628; }
    table.sudoku b { color: #FDDC2E; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Grade oficial da atividade 
EXAMPLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def board_to_html(solution, board):
    rows = ""
    for row in range(9):
        cells = ""
        for col in range(9):
            css = ("right " if col in (2, 5) else "") + ("bottom" if row in (2, 5) else "")
            number = solution[row][col] if board[row][col] else f"<b>{solution[row][col]}</b>"
            cells += f'<td class="{css}">{number}</td>'
        rows += f"<tr>{cells}</tr>"
    return f'<table class="sudoku">{rows}</table>'


def load_example():  # preenche as caixas com a grade oficial
    for row in range(9):
        for col in range(9):
            st.session_state[f"{row}_{col}"] = str(EXAMPLE[row][col]) if EXAMPLE[row][col] else ""


def clear_board():  # esvazia todas as caixas
    for row in range(9):
        for col in range(9):
            st.session_state[f"{row}_{col}"] = ""


def has_repeated(board):  # True se algum número se repete numa linha, coluna ou bloco
    groups = []
    for i in range(9):
        groups.append([board[i][j] for j in range(9)])
        groups.append([board[j][i] for j in range(9)])
    for block_row in (0, 3, 6):
        for block_col in (0, 3, 6):
            groups.append([board[block_row + i][block_col + j] for i in range(3) for j in range(3)])
    for group in groups:
        numbers = [number for number in group if number != 0]
        if len(numbers) != len(set(numbers)):
            return True
    return False


st.title("Sudoku SAT")

with st.form("sudoku"):
    values = []
    for row in range(9):
        with st.container(key=f"row{row}"):
            columns = st.columns(9)
            values.append([columns[col].text_input(f"{row + 1},{col + 1}", max_chars=1, key=f"{row}_{col}", label_visibility="collapsed") for col in range(9)])
    submitted = st.form_submit_button("Resolver", type="primary")

left, right = st.columns(2)
left.button("Carregar exemplo", on_click=load_example, use_container_width=True)
right.button("Limpar", on_click=clear_board, use_container_width=True)

if submitted:
    if any(value and value not in "123456789" for line in values for value in line):
        st.warning("Use apenas números de 1 a 9.")
    else:
        board = [[int(value) if value else 0 for value in line] for line in values]
        if has_repeated(board):
            st.warning("A grade tem números repetidos.")
        solution = solve_sudoku(board)
        if solution is None:
            st.error("Este sudoku não tem solução.")
        else:
            st.markdown(board_to_html(solution, board), unsafe_allow_html=True)