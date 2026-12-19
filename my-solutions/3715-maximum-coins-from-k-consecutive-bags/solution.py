class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        def helper(lst):
            lst.sort()
            res, curr, j = 0, 0, 0

            for i in range(len(lst)):
                curr += (lst[i][1] - lst[i][0] + 1) * lst[i][2]
                while lst[j][1] < lst[i][1] - k + 1:
                    curr -= (lst[j][1] - lst[j][0] + 1) * lst[j][2]
                    j += 1
                
                part = max(0, lst[i][1] - k - lst[j][0] + 1) * lst[j][2]
                res = max(res, curr - part)
            
            return res
        
        return max(helper(coins), helper([[-r, -l, w] for l, r, w in coins]))
