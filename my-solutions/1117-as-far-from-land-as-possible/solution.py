class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        m, n, queue = len(grid), len(grid[0]), deque([])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    queue.append((i, j))
        
        if len(queue) == 0 or len(queue) == m * n: return -1

        roundLen, dist = len(queue), 0
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while len(queue) > 0:
            r, c = queue.popleft()
            for dr, dc in dirs:
                if 0 <= dr + r < m and 0 <= dc + c < n and grid[dr + r][dc + c] == 0:
                    grid[dr + r][dc + c] = 1
                    queue.append((r + dr, c + dc))
            
            roundLen -= 1
            if roundLen == 0:
                dist += 1
                roundLen = len(queue)
        
        return dist - 1
