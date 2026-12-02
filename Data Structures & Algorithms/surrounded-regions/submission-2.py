class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c): # dfs to change edge O's into Ts
            if (r < 0 or r >= ROWS or
                c < 0 or c >= COLS or
                board[r][c] != "O"):
                return
            board[r][c] = "T"
            dfs(r - 1,c)
            dfs(r + 1,c)
            dfs(r,c - 1)
            dfs(r,c + 1)

        for r in range(ROWS):
            if board[r][0] == "O":  # dfs only if O and on edge
                dfs(r, 0)
            if board[r][COLS-1] == "O":
                dfs(r, COLS-1)

        for c in range(COLS):
            if board[0][c] == "O":  # dfs only if O and on edge
                dfs(0, c)
            if board[ROWS-1][c] == "O":
                dfs(ROWS-1, c)

        # changes O's to X's and T's into Os
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"