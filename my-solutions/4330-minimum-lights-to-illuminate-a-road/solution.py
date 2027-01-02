class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            v = lights[i]
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        diff[n] += 1

        isLit, segLen, result = 0, 0, 0
        for d in diff:
            isLit += d
            if isLit > 0:
                result += (segLen + 2) // 3
                segLen = 0
            else: segLen += 1
        
        return result
