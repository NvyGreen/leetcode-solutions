class Solution:
    def reorganizeString(self, s: str) -> str:
        freqs = defaultdict(int)
        for c in s:
            freqs[c] += 1
        
        heap = []
        for c, freq in freqs.items():
            heapq.heappush(heap, (-freq, c))
        
        result = []
        while len(heap) > 0:
            freq, c = heapq.heappop(heap)
            if len(result) == 0 or c != result[-1]:
                result.append(c)
                if freq + 1 != 0:
                    heapq.heappush(heap, (freq + 1, c))
            else:
                if len(heap) == 0:
                    return ''
                
                freq2, c2 = heapq.heappop(heap)
                result.append(c2)
                if freq2 + 1 != 0:
                    heapq.heappush(heap, (freq2 + 1, c2))
                heapq.heappush(heap, (freq, c))
        
        return ''.join(result)
