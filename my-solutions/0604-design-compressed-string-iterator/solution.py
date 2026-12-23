class StringIterator:

    def __init__(self, compressedString: str):
        self.compressed = compressedString
        self.ptr = 0
        
        self.cnt, self.nxt = 0, 1
        self._getNextCount()
        

    def next(self) -> str:
        if not self.hasNext(): return ' '

        c = self.compressed[self.ptr]
        self.cnt -= 1

        if self.cnt == 0:
            self.ptr = self.nxt
            self.nxt += 1
            self._getNextCount()
        
        return c
        

    def hasNext(self) -> bool:
        return self.ptr < len(self.compressed)
    

    def _getNextCount(self) -> None:
        while self.nxt < len(self.compressed) and self.compressed[self.nxt].isdigit():
            self.cnt = (self.cnt * 10) + int(self.compressed[self.nxt])
            self.nxt += 1
        


# Your StringIterator object will be instantiated and called as such:
# obj = StringIterator(compressedString)
# param_1 = obj.next()
# param_2 = obj.hasNext()
