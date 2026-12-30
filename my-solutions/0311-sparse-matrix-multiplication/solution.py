class Solution:
    def multiply(self, mat1: list[list[int]], mat2: list[list[int]]) -> list[list[int]]:
        m, k, n = len(mat1), len(mat2), len(mat2[0])
        result = []
        for _ in range(m):
            row = [0] * n
            result.append(row)
        
        for i in range(m):
            for j in range(n):
                for o in range(k):
                    result[i][j] += mat1[i][o] * mat2[o][j]
        
        return result
