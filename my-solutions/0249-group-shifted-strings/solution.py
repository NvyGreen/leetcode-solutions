class Solution:
    def groupStrings(self, strings: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for s in strings:
            key = self.getHash(s)
            groups[key].append(s)
        return list(groups.values())
    

    def getHash(self, s: str) -> str:
        shift = ord(s[0])
        return ''.join(self.shiftChar(c, shift) for c in s)


    def shiftChar(self, c: str, shift: int) -> str:
        return chr((ord(c) - shift) % 26 + ord('a'))
