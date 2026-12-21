class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        stk, result = [], [0] * n

        for i in range(n):
            while len(stk) > 0 and temperatures[stk[-1]] < temperatures[i]:
                j = stk.pop()
                result[j] = i - j
            stk.append(i)
        
        return result
