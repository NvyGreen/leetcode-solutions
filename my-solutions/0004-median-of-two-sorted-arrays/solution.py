class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)

        start, end = 0, m
        while start <= end:
            m1 = (start + end) // 2
            m2 = (m + n + 1) // 2 - m1

            xl1 = nums1[m1 - 1] if m1 - 1 >= 0 else float('-inf')
            nr1 = nums1[m1] if m1 < m else float('inf')
            xl2 = nums2[m2 - 1] if m2 - 1 >= 0 else float('-inf')
            nr2 = nums2[m2] if m2 < n else float('inf')

            if xl1 <= nr2 and xl2 <= nr1:
                if (m + n) % 2 == 1: return max(xl1, xl2)
                return (max(xl1, xl2) + min(nr1, nr2)) /2
            elif xl1 > nr2: end = m1 - 1
            else: start = m1 + 1
