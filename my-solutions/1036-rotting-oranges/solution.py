class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        queue = deque([])
        fresh = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2: queue.append([i, j])
                elif grid[i][j] == 1: fresh += 1
        if fresh == 0: return 0

        roundLen, minutes = len(queue), 0
        while len(queue) > 0:
            r, c = queue.popleft()

            if r + 1 < m and grid[r + 1][c] == 1:
                grid[r + 1][c] = 2
                queue.append([r + 1, c])
                fresh -= 1
            
            if c + 1 < n and grid[r][c + 1] == 1:
                grid[r][c + 1] = 2
                queue.append([r, c + 1])
                fresh -= 1
            
            if r - 1 >= 0 and grid[r - 1][c] == 1:
                grid[r - 1][c] = 2
                queue.append([r - 1, c])
                fresh -= 1
            
            if c - 1 >= 0 and grid[r][c - 1] == 1:
                grid[r][c - 1] = 2
                queue.append([r, c - 1])
                fresh -= 1
            
            roundLen -= 1
            if roundLen == 0:
                minutes += 1
                roundLen = len(queue)
        
        if fresh > 0: return -1
        return minutes - 1
