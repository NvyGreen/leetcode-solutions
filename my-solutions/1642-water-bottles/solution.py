class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        full, empty, drank = numBottles, 0, 0
        while full > 0:
            drank += full
            empty += full
            full = 0
            full, empty = empty // numExchange, empty % numExchange
        return drank
