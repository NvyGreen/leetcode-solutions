class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        solutions, board = [], []
        for _ in range(n):
            board.append([0] * n)
        
        for i in range(n):
            solutions += self.queenPlacer(n, self.copyBoard(n, board), 0, i, 1)
        
        return solutions
    

    def queenPlacer(self, n: int, board: list[list[int]], row: int, col: int, placed: int) -> list[list[str]]:
        board[row][col] = 1
        if placed == n: return [self.translate(n, board)]

        self.attack(n, board, row, col)
        solutions = []
        for i in range(n):
            if board[row + 1][i] == 0:
                solutions += self.queenPlacer(n, self.copyBoard(n, board), row + 1, i, placed + 1)
        return solutions
    

    def attack(self, n: int, board: list[list[int]], row: int, col: int) -> None:
        for i in range(n):
            if board[row][i] == 0: board[row][i] = -1
            if board[i][col] == 0: board[i][col] = -1
        
        r, c = row + 1, col + 1
        while r < n and c < n:
            if board[r][c] == 0: board[r][c] = -1
            r += 1
            c += 1
        
        r, c = row - 1, col - 1
        while r >= 0 and c >= 0:
            if board[r][c] == 0: board[r][c] = -1
            r -= 1
            c -= 1
        
        r, c = row + 1, col - 1
        while r < n and c >= 0:
            if board[r][c] == 0: board[r][c] = -1
            r += 1
            c -= 1
        
        r, c = row - 1, col + 1
        while r >= 0 and c < n:
            if board[r][c] == 0: board[r][c] = -1
            r -= 1
            c += 1
    

    def translate(self, n: int, board: list[list[int]]) -> list[str]:
        solution = []
        for i in range(n):
            row = []
            for j in range(n):
                if board[i][j] == 1: row.append('Q')
                else: row.append('.')
            solution.append(''.join(row))
        return solution
    

    def copyBoard(self, n: int, board: list[list[int]]) -> list[list[int]]:
        copied = []
        for i in range(n):
            copied.append(board[i].copy())
        return copied
