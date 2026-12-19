class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        res, cnt = 0, Counter(nums)
        mx = max(cnt)

        for a in sorted(cnt):
            if cnt[a] == 0:
                continue
            
            for b in range(a, mx + 1, a):
                if cnt[b]:
                    res += cnt[b] * a
                    cnt[b] = 0
        
        return res
