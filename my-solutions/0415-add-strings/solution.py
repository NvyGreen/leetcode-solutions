class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        if num1 == '0': return num2
        elif num2 == '0': return num1

        i, j, carry = len(num1) - 1, len(num2) - 1, 0
        result = []
        while i >= 0 or j >= 0:
            x1 = ord(num1[i]) - ord('0') if i >= 0 else 0
            x2 = ord(num2[j]) - ord('0') if j >= 0 else 0
            cnt = x1 + x2 + carry
            result.append(cnt % 10)
            carry = cnt // 10
            i -= 1
            j -= 1
        
        if carry: result.append(carry)
        return ''.join(str(x) for x in result[::-1])
