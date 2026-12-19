class Solution:
    def countArrangement(self, n: int) -> int:
        self.visited = [False] * n
        self.cnt = 0
        run = []

        def permute(running: list[int]):
            if len(running) == n:
                print(running)
                self.cnt += 1
                return
            
            for i in range(n):
                if not self.visited[i]:
                    if (i + 1) % (len(running) + 1) != 0 and (len(running) + 1) % (i + 1) != 0:
                        continue
                    self.visited[i] = True
                    permute(running + [i + 1])
                    self.visited[i] = False
        
        permute(run)
        return self.cnt
