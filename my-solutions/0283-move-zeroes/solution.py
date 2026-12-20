class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n, swap = len(nums), 0
        while swap < n and nums[swap] != 0: swap += 1
        
        search = swap + 1
        while swap < n and search < n:
            if nums[search] != 0:
                nums[swap], nums[search] = nums[search], nums[swap]
                while swap < n:
                    if nums[swap] == 0: break
                    swap += 1
            search += 1
