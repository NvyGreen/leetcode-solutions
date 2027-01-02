class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {}
        for i in range(len(s)):
            last[s[i]] = i
        
        seen, stk = set(), []
        for i in range(len(s)):
            c = s[i]
            if c not in seen:
                while len(stk) > 0 and c < stk[-1] and i < last[stk[-1]]: seen.discard(stk.pop())
                seen.add(c)
                stk.append(c)
        
        return ''.join(stk)
