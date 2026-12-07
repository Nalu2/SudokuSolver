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


st.title("Sudoku SAT")

with st.form("sudoku"):
    values = []
    for row in range(9):
        with st.container(key=f"row{row}"):
            columns = st.columns(9)
            values.append([columns[col].text_input(f"{row + 1},{col + 1}", max_chars=1, key=f"{row}_{col}", label_visibility="collapsed") for col in range(9)])
    submitted = st.form_submit_button("Resolver", type="primary")

if submitted:
    if any(value and value not in "123456789" for line in values for value in line):
        st.warning("Use apenas números de 1 a 9.")
    else:
        board = [[int(value) if value else 0 for value in line] for line in values]
        solution = solve_sudoku(board)
        if solution is None:
            st.error("Este sudoku não tem solução.")
        else:
            st.markdown(board_to_html(solution, board), unsafe_allow_html=True)