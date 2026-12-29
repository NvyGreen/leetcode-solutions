class Solution:
    def reverseWords(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        n = len(s)
        start, end = 0, n - 1
        while start < end:
            s[start], s[end] = s[end], s[start]
            start += 1
            end -= 1
        
        start, end = 0, 0
        while end < n:
            if s[end] != ' ':
                end += 1
            else:
                newPos = end + 1
                end -= 1
                while start < end:
                    s[start], s[end] = s[end], s[start]
                    start += 1
                    end -= 1
                start, end = newPos, newPos
        
        end -= 1
        while start < end:
            s[start], s[end] = s[end], s[start]
            start += 1
            end -= 1
