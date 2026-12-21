class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        return self.helper(n, k, [])
    

    def helper(self, n: int, k: int, run: list[int]) -> list[list[int]]:
        if len(run) == k:
            return [run]
        
        result = []
        if len(run) == 0:
            for i in range(1, n + 1):
                result += self.helper(n, k, run + [i])
        else:
            for i in range(run[-1] + 1, n + 1):
                result += self.helper(n, k, run + [i])
        
        return result
