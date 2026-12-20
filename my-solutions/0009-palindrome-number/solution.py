class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0: return False
        if x <= 9: return True

        start, result = x, 0
        while start > 0:
            d, r = start // 10, start % 10
            result = (result * 10) + r
            start = d
        
        return x == result
