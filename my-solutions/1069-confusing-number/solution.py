class Solution:
    def confusingNumber(self, n: int) -> bool:
        mp = {0: 0, 1: 1, 6: 9, 8: 8, 9: 6}
        num, result = n, 0

        while num > 0:
            d, r = num // 10, num % 10
            if r not in mp:
                return False
            
            result = result * 10 + mp[r]
            num = d
        
        return result != n
