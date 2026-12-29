class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        check = set()
        for c in source:
            check.add(c)
        for c in target:
            if c not in check: return -1
        
        m, n = len(source), len(target)
        i, j, cnt = 0, 0, 1
        while j < n:
            if i >= m:
                cnt += 1
                i = 0
            
            if source[i] == target[j]:
                i += 1
                j += 1
            else:
                i += 1
        
        return cnt
