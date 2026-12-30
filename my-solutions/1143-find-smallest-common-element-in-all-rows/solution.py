class Solution:
    def smallestCommonElement(self, mat: list[list[int]]) -> int:
        m, n = len(mat), len(mat[0])
        freq = defaultdict(int)
        minVal = float('inf')

        for i in range(m):
            for j in range(n):
                freq[mat[i][j]] += 1
                if i == m - 1 and freq[mat[i][j]] == m: minVal = min(minVal, mat[i][j])
        
        return minVal if minVal != float('inf') else -1
