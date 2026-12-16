class Solution:
    def anagramMappings(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums1)
        mp = {}
        for j in range(n):
            mp[nums2[j]] = j

        result = []
        for num in nums1:
            result.append(mp[num])
        
        return result
