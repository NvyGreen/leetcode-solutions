class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        m, n = len(grid), len(grid[0])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    islands += 1
                    self.helper(grid, i, j, m, n)
        return islands
    

    def helper(self, grid: List[List[int]], row: int, col: int, m: int, n: int) -> None:
        grid[row][col] = '0'

        if row + 1 < m and grid[row + 1][col] == '1':
            self.helper(grid, row + 1, col, m, n)
        
        if col + 1 < n and grid[row][col + 1] == '1':
            self.helper(grid, row, col + 1, m, n)
        
        if row - 1 >= 0 and grid[row - 1][col] == '1':
            self.helper(grid, row - 1, col, m, n)
        
        if col - 1 >= 0 and grid[row][col - 1] == '1':
            self.helper(grid, row, col - 1, m, n)
