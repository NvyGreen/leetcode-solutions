class Solution:
    def isArmstrong(self, n: int) -> bool:
        num, digits = n, []
        while num > 0:
            digits.append(num % 10)
            num //= 10
        
        armstrong = 0
        for digit in digits:
            armstrong += digit ** len(digits)
        
        return n == armstrong
