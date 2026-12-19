class Solution:
    def highFive(self, items: list[list[int]]) -> list[list[int]]:
        gradebook = defaultdict(list)
        for sid, score in items:
            heapq.heappush(gradebook[sid], -score)
        
        result = []
        for sid, scores in gradebook.items():
            total = 0
            for _ in range(5):
                total += -heapq.heappop(scores)
            
            heapq.heappush(result, [sid, total // 5])
        
        return result
