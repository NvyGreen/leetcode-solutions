class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dedup = set()
        for num in nums:
            if num in dedup:
                return True
            dedup.add(num)
        return False
