class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        loner = 0
        
        for shift in range(32):
            bitSum = 0
            for num in nums:
                bitSum += (num >> shift) & 1
            
            lonerBit = bitSum % 3
            loner |= (lonerBit << shift)
        
        if loner >= (1 << 31):
            loner -= (1 << 32)
        
        return loner
