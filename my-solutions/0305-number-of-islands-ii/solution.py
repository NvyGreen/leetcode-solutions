class Solution:
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:
        parent = [-1] * (m * n)


        def find(p):
            if parent[p] != p: parent[p] = find(parent[p])
            return parent[p]
        

        def union(p1, p2) -> bool:
            r1, r2 = find(p1), find(p2)
            if r1 == r2: return False

            _min = min(r1, r2)
            parent[r1] = _min
            parent[r2] = _min
            return True
        

        ans, cnt = [], 0
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for r, c in positions:
            currId = r * n + c
            if parent[currId] != -1:
                ans.append(cnt)
                continue
            
            parent[currId] = currId
            cnt += 1

            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    neighborId = nr * n + nc
                    if parent[neighborId] != -1:
                        if union(currId, neighborId): cnt -= 1
            ans.append(cnt)
        
        return ans
