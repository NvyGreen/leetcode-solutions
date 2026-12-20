class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        mp = {}
        stk = []
        for num in nums2:
            while len(stk) > 0 and stk[-1] < num:
                el = stk.pop()
                mp[el] = num
            stk.append(num)
        
        while len(stk) > 0:
            el = stk.pop()
            mp[el] = -1
        
        result = []
        for num in nums1:
            result.append(mp[num])
        
        return result
