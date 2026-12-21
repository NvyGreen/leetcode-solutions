class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for word in strs:
            freqs = [0] * 26
            for c in word:
                freqs[ord(c) - ord('a')] += 1
            groups[tuple(freqs)].append(word)
        
        return list(groups.values())
