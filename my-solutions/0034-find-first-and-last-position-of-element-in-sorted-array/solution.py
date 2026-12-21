class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        lower = self.findBound(nums, target, True)
        if lower == -1: return [-1, -1]
        upper = self.findBound(nums, target, False)
        return [lower, upper]
    

    def findBound(self, nums: list[int], target: int, isLower: bool) -> int:
        start, end = 0, len(nums) - 1
        while start <= end:
            mid = (start + end) // 2
            if nums[mid] == target:
                if isLower:
                    if mid == start or nums[mid - 1] < target:
                        return mid
                    end = mid - 1
                else:
                    if mid == end or nums[mid + 1] > target:
                        return mid
                    start = mid + 1
            elif nums[mid] < target: start = mid + 1
            else: end = mid - 1
        return -1
