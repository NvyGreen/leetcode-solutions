class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freqs = defaultdict(int)
        start, end, maxWindow = 0, 0, 0

        while end < len(s):
            freqs[s[end]] += 1
            while freqs[s[end]] > 1:
                freqs[s[start]] -= 1
                start += 1
            maxWindow = max(maxWindow, end - start + 1)
            end += 1
        
        return maxWindow
