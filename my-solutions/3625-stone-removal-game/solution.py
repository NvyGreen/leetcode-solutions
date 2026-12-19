class Solution:
    def canAliceWin(self, n: int) -> bool:
        a, b = 10, 9
        aliceTurn = True

        while n > 0:
            if aliceTurn:
                if a > n:
                    return False
                else:
                    n -= a
                    a -= 2
                    aliceTurn = False
            else:
                if b > n:
                    return True
                else:
                    n -= b
                    b -= 2
                    aliceTurn = True
        
        return not aliceTurn
