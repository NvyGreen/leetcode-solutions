class Solution:
    def calculate(self, s: str) -> int:
        def evaluate(x, y, op):
            if op == "+":
                return x
            if op == "-":
                return -x
            if op == "*":
                return x * y
            return int(x / y)
        
        stk = []
        curr = 0
        prevOp = "+"
        s += "@"
        
        for c in s:
            if c.isdigit():
                curr = curr * 10 + int(c)
            elif c == "(":
                stk.append(prevOp)
                prevOp = "+"
            else:
                if prevOp in "*/":
                    stk.append(evaluate(stk.pop(), curr, prevOp))
                else:
                    stk.append(evaluate(curr, 0, prevOp))
                
                curr = 0
                prevOp = c
                if c == ")":
                    while type(stk[-1]) == int:
                        curr += stk.pop()
                    prevOp = stk.pop()

        return sum(stk)
