class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        freqs = defaultdict(int)
        for num in nums:
            freqs[num] += 1
        
        total = 0
        for _, freq in freqs.items():
            total += (freq * (freq - 1)) // 2
        
        return total
