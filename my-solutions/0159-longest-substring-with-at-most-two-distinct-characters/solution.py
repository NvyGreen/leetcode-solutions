class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        freq = defaultdict(int)
        start, end, maxLen = 0, 0, 0

        while end < len(s):
            freq[s[end]] += 1

            while len(freq) > 2:
                freq[s[start]] -= 1
                if freq[s[start]] == 0:
                    del freq[s[start]]
                start += 1
            
            maxLen = max(maxLen, end - start + 1)
            end += 1
        
        return maxLen
