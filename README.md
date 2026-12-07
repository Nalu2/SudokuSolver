# Sudoku SAT Solver

Resolvedor de Sudoku 9×9 feito em Python usando Lógica Proposicional e o solver Glucose4 (`python-sat`), com interface interativa em Streamlit.

Trabalho desenvolvido para a disciplina de **Lógica para Computação**, ministrada pelo Prof. Alexandre Arruda na UFC — Campus Quixadá.

---

## O que o projeto faz

Em vez de tentar preencher o tabuleiro por força bruta ou tentativa e erro, o programa converte todas as regras do Sudoku em uma fórmula booleana na Forma Normal Conjuntiva e entrega esse problema para um resolvedor SAT encontrar uma resposta válida.

Na prática, o projeto permite:
- Resolver qualquer Sudoku 9×9 válido a partir dos números iniciais;
- Identificar quando um tabuleiro é impossível e não possui solução;
- Acompanhar toda a construção lógica passo a passo pelo notebook;
- Preencher e resolver tabuleiros direto no navegador usando a interface em Streamlit.

---

## Como a modelagem funciona

Para representar o tabuleiro em lógica proposicional, cada possibilidade de número em uma casa vira uma variável no formato:

```text
{valor}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}
```

- **`quadrant_i` e `quadrant_j` (1 a 3):** indicam qual dos 9 blocos 3×3 está sendo olhado;
- **`matrix_i` e `matrix_j` (1 a 3):** indicam a linha e a coluna dentro daquele bloco;
- **`valor` (1 a 9):** representa o número colocado naquela posição.

Como são 81 casas e 9 números possíveis para cada uma, o modelo trabalha com **729 variáveis proposicionais** mapeadas para inteiros de `1` a `729`.

A partir disso, montamos **11.988 cláusulas** base para garantir as regras do jogo:
1. **Cada casa tem um único número:** nenhuma célula fica vazia nem recebe dois valores ao mesmo tempo.
2. **Sem repetição nas linhas:** cada número de 1 a 9 aparece exatamente uma vez por linha.
3. **Sem repetição nas colunas:** cada número de 1 a 9 aparece exatamente uma vez por coluna.
4. **Sem repetição nos quadrantes 3×3:** cada número de 1 a 9 aparece exatamente uma vez em cada bloco.
5. **Pistas iniciais:** os números que já vêm preenchidos no tabuleiro entram como cláusulas unitárias, travando aqueles valores na solução.

---

## Como rodar na sua máquina

### 1. Clone o repositório
```bash
git clone [https://github.com/Nalu2/SudokuSolver.git](https://github.com/Nalu2/SudokuSolver.git)
cd SudokuSolver
```

### 2. Crie e ative um ambiente virtual
No **macOS / Linux**:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

No **Windows (PowerShell)**:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Rode o Notebook ou a interface web

Para abrir o **Jupyter Notebook** e ver a modelagem célula por célula:
```bash
jupyter notebook Sudoku.ipynb
```
*(Se abrir pelo VS Code, basta selecionar o kernel `.venv` e clicar em **Run All**.)*

Para abrir a **aplicação interativa no navegador**:
```bash
streamlit run app.py
```

---

## Arquivos do projeto

```text
SudokuSolver/
├── Sudoku.ipynb        # Modelagem lógica completa e testes no notebook
├── app.py              # Interface interativa feita com Streamlit
├── requirements.txt    # Bibliotecas necessárias para rodar o projeto
└── README.md           # Documentação
```

---

## Equipe

- **Ana Luiza Silva Rodrigues** 
- **Jenifer Carolina de Freitas Santos Silva** 
- **João Filipe Fonseca de Oliveira** 