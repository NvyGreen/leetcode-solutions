class Solution:
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:
        n = len(s)
        if k > n: return 0

        freq = defaultdict(int)
        start, end = 0, 0
        dupes = set()

        while end < k:
            freq[s[end]] += 1
            if freq[s[end]] > 1: dupes.add(s[end])
            end += 1
        
        total = 0 if len(dupes) > 0 else 1
        while end < n:
            freq[s[end]] += 1
            freq[s[start]] -= 1

            if freq[s[end]] > 1: dupes.add(s[end])
            else: dupes.discard(s[end])

            if freq[s[start]] > 1: dupes.add(s[start])
            else: dupes.discard(s[start])

            if len(dupes) == 0: total += 1
            
            start += 1
            end += 1
        
        return total
