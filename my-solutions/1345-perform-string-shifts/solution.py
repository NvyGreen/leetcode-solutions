class Solution:
    def stringShift(self, s: str, shift: list[list[int]]) -> str:
        finalShift = 0
        for direction, amount in shift:
            if direction == 0:
                finalShift += amount
            else:
                finalShift -= amount
        
        i = finalShift % len(s)
        result = []
        while len(result) < len(s):
            result.append(s[i])
            i = (i + 1) % len(s)
        
        return ''.join(result)
