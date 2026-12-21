class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        return self.helper(n, 0, 0, [])
    

    def helper(self, n: int, left: int, right: int, run: list[str]) -> list[str]:
        if len(run) == n * 2:
            return [''.join(run)]
        
        result = []
        if left < n:
            result += self.helper(n, left + 1, right, run + ['('])
        if right < left and right < n:
            result += self.helper(n, left, right + 1, run + [')'])
        
        return result
