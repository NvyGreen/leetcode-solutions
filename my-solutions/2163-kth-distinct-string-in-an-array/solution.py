class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freqs = defaultdict(int)
        for s in arr:
            freqs[s] += 1
        
        for s in arr:
            if freqs[s] == 1:
                k -= 1
                if k == 0: return s
        
        return ''
