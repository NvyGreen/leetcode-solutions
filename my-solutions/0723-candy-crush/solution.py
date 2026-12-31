class Solution:
    def candyCrush(self, board: list[list[int]]) -> list[list[int]]:
        m, n = len(board), len(board[0])


        def find() -> set[tuple[int, int]]:
            crushed = set()
            
            for r in range(1, m - 1):
                for c in range(n):
                    if board[r][c] != 0 and board[r][c] == board[r - 1][c] == board[r + 1][c]:
                        crushed.add((r, c))
                        crushed.add((r + 1, c))
                        crushed.add((r - 1, c))
            
            for r in range(m):
                for c in range(1, n - 1):
                    if board[r][c] != 0 and board[r][c] == board[r][c - 1] == board[r][c + 1]:
                        crushed.add((r, c))
                        crushed.add((r, c - 1))
                        crushed.add((r, c + 1))
            
            return crushed
        

        def crush(crushed: set[tuple[int, int]]) -> None:
            for r, c in crushed: board[r][c] = 0
        

        def drop():
            for c in range(n):
                lowestZero = -1

                for r in range(m - 1, -1, -1):
                    if board[r][c] == 0: lowestZero = max(lowestZero, r)
                    elif lowestZero >= 0:
                        board[r][c], board[lowestZero][c] = board[lowestZero][c], board[r][c]
                        lowestZero -= 1
        

        crushed = find()
        while crushed:
            crush(crushed)
            drop()
            crushed = find()
        
        return board
