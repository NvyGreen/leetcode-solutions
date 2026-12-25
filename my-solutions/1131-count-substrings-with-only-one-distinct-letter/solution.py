class Solution:
    def countLetters(self, s: str) -> int:
        n, total, start = len(s), 0, 0
        for end in range(n + 1):
            if end == n or s[start] != s[end]:
                subLen = end - start
                total += (1 + subLen) * subLen // 2
                start = end
        return total
