class Solution:
    def longestPalindrome(self, s: str) -> str:
        dp = []
        n = len(s)
        for i in range(n):
            row = [False] * n
            row[i] = True
            dp.append(row)
        
        bestIdx, bestLen, checkLen = 0, 1, 2
        while checkLen <= n:
            for i in range(n):
                if checkLen == 2 and i + 1 < n and s[i] == s[i + 1]:
                    dp[i][i + 1] = True
                    bestIdx, bestLen = i, checkLen
                else:
                    j = i + checkLen - 1
                    if j < n and s[i] == s[j] and dp[i + 1][j - 1]:
                        dp[i][j] = True
                        bestIdx, bestLen = i, checkLen
            checkLen += 1
        
        return s[bestIdx:bestIdx+bestLen]
