class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        result, n = 0, len(nums)

        for b in range(30, -1, -1):
            target = result | (1 << b)
            costs = []

            for num in nums:
                missing = target & ~num
                if missing == 0: costs.append(0)
                else:
                    highestBit = missing.bit_length() - 1
                    nextBit = highestBit
                    
                    while ((num >> nextBit) & 1) == 1:
                        nextBit += 1
                    mask = (1 << nextBit) - 1
                    costs.append(((num & ~mask) | (1 << nextBit) | (target & mask)) - num)
            
            costs.sort()
            totalCost = sum(costs[:m])
            if totalCost <= k:
                result = target
        
        return result
