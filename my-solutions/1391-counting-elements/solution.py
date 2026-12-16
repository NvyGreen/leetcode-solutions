class Solution:
    def countElements(self, arr: list[int]) -> int:
        mp = defaultdict(int)
        for num in arr:
            mp[num] += 1
        
        result = 0
        for num, freq in mp.items():
            if num + 1 in mp:
                result += freq
        
        return result
