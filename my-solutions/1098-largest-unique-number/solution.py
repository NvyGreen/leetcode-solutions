class Solution:
    def largestUniqueNumber(self, nums: list[int]) -> int:
        freqs = defaultdict(int)
        for num in nums:
            freqs[num] += 1
        
        result = -1
        for num, freq in freqs.items():
            if freq == 1:
                result = max(result, num)
        
        return result
