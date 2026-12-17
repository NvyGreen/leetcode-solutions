class Solution:
    def validWordSquare(self, words: list[str]) -> bool:
        n = len(words)
        for i in range(n):
            col = []
            for j in range(n):
                if i < len(words[j]):
                    col.append(words[j][i])
            
            if ''.join(col) != words[i]:
                return False
        return True
