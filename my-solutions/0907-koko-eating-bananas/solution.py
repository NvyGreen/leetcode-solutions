class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        start, end = 1, max(piles)
        while start <= end:
            mid = (start + end) // 2
            hours = self.calcTime(piles, mid)

            if hours <= h:
                end = mid - 1
            else:
                start = mid + 1
        return start
    

    def calcTime(self, piles: list[int], speed: int) -> int:
        hours = 0
        for pile in piles:
            hours += math.ceil(pile / speed)
        return hours
