class Solution:
    def calculateTime(self, keyboard: str, word: str) -> int:
        mp = {}
        for i in range(len(keyboard)):
            mp[keyboard[i]] = i
        
        prev = keyboard[0]
        total = 0
        for c in word:
            total += abs(mp[prev] - mp[c])
            prev = c
        
        return total
