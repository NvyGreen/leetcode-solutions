class MovingAverage:

    def __init__(self, size: int):
        self.vals = deque([])
        self.size = size
        

    def next(self, val: int) -> float:
        self.vals.append(val)
        while len(self.vals) > self.size:
            self.vals.popleft()
        return sum(self.vals) / len(self.vals)
        


# Your MovingAverage object will be instantiated and called as such:
# obj = MovingAverage(size)
# param_1 = obj.next(val)
