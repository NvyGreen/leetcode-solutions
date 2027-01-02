class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        register = {5: 0, 10: 0, 20: 0}
        for bill in bills:
            register[bill] += 1
            if bill == 10:
                if register[5] < 1: return False
                else: register[5] -= 1
            elif bill == 20:
                if register[10] < 1:
                    if register[5] < 3: return False
                    else: register[5] -= 3
                elif register[5] < 1: return False
                else:
                    register[5] -= 1
                    register[10] -= 1
        return True
