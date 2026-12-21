class Solution:
    mp = {
        '2': ['a', 'b', 'c'],
        '3': ['d', 'e', 'f'],
        '4': ['g', 'h', 'i'],
        '5': ['j', 'k', 'l'],
        '6': ['m', 'n', 'o'],
        '7': ['p', 'q', 'r', 's'],
        '8': ['t', 'u', 'v'],
        '9': ['w', 'x', 'y', 'z']
    }
    
    def letterCombinations(self, digits: str) -> list[str]:
        return self.helper(digits, 0, [])
    

    def helper(self, digits: str, idx: int, run: list[str]) -> list[str]:
        if len(run) == len(digits):
            return [''.join(run)]
        
        digit = digits[idx]
        result = []
        for c in self.mp[digit]:
            result += self.helper(digits, idx + 1, run + [c])
        
        return result
