class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqs = defaultdict(int)
        for c in s:
            freqs[c] += 1
        
        for c in t:
            if freqs[c] <= 0:
                return False
            freqs[c] -= 1
        
        check = set(freqs.values())
        return len(check) == 1 and 0 in check
