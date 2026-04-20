import streamlit as st
import numpy as np

class SudokuSolver:
    def __init__(self, board):
        self.board = np.array(board)
        self.size = 9

    def get_possibilities(self, r, c):
        if self.board[r][c] != 0:
            return set()
        
        # Numbers already in row, column, and 3x3 box
        nums = set(range(1, 10))
        nums -= set(self.board[r, :])
        nums -= set(self.board[:, c])
        
        start_r, start_c = 3 * (r // 3), 3 * (c // 3)
        nums -= set(self.board[start_r:start_r+3, start_c:start_c+3].flatten())
        return nums

    def constraint_propagation(self):
        """Reduces the search space by filling in naked singles."""
        changed = True
        while changed:
            changed = False
            for r in range(self.size):
                for c in range(self.size):
                    if self.board[r][c] == 0:
                        p = self.get_possibilities(r, c)
                        if len(p) == 1:
                            self.board[r][c] = list(p)[0]
                            changed = True
        return True

    def solve(self):
        # Step 1: Apply Constraint Propagation
        self.constraint_propagation()
        
        # Step 2: Backtracking for remaining cells
        return self._backtrack()

    def _backtrack(self):
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == 0:
                    for num in self.get_possibilities(r, c):
                        self.board[r][c] = num
                        if self._backtrack():
                            return True
                        self.board[r][c] = 0
                    return False
        return True

# --- Streamlit UI ---
st.title("🧩 Advanced Sudoku Solver")
st.write("Backtracking + Constraint Propagation")

# Create 9x9 grid input
if 'board' not in st.session_state:
    st.session_state.board = np.zeros((9, 9), dtype=int)

cols = st.columns(9)
for r in range(9):
    for c in range(9):
        val = cols[c].number_input("", min_value=0, max_value=9, value=int(st.session_state.board[r][c]), key=f"{r}-{c}", label_visibility="collapsed")
        st.session_state.board[r][c] = val

if st.button("Solve Puzzle"):
    solver = SudokuSolver(st.session_state.board)
    if solver.solve():
        st.success("Solved!")
        st.table(solver.board)
    else:
        st.error("No solution exists for this board.")