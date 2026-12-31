class Solution:
    def parseTernary(self, expression: str) -> str:
        i, stk = len(expression) - 1, []

        while i > -1:
            c = expression[i]
            if c.isdigit() or c in ('T', 'F'): stk.append(c)
            elif c == '?':
                onTrue = stk.pop()
                onFalse = stk.pop()
                if expression[i - 1] == 'T': stk.append(onTrue)
                else: stk.append(onFalse)
                i -= 1
            i -= 1
        
        return stk[0]
