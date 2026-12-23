class Solution:
    def isMajorityElement(self, nums: list[int], target: int) -> bool:
        lower = self.findBound(nums, target, True)
        if lower == -1: return False
        upper = self.findBound(nums, target, False)
        return (upper - lower + 1) > (len(nums) / 2)
    

    def findBound(self, nums: list[int], target: int, isLower: bool) -> int:
        start, end = 0, len(nums) - 1
        while start <= end:
            mid = (start + end) // 2
            if nums[mid] == target:
                if isLower:
                    if mid == 0 or nums[mid - 1] < nums[mid]: return mid
                    else: end = mid - 1
                elif mid == len(nums) - 1 or nums[mid + 1] > nums[mid]: return mid
                else: start = mid + 1
            elif nums[mid] < target: start = mid + 1
            else: end = mid - 1
        return -1
