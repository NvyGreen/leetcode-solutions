class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        freq = defaultdict(int)
        for c in s:
            freq[c] += 1
        
        oddCount = 0
        for c, cnt in freq.items():
            if cnt % 2 == 1:
                if oddCount >= 1:
                    return False
                else:
                    oddCount += 1
        
        return oddCount == 0 or len(s) % 2 == 1
