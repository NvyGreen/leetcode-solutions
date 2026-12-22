class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        queue = deque([0])
        for i in range(1, k):
            self.popBack(nums, queue, nums[i])
            queue.append(i)
        
        result = [nums[queue[0]]]
        for i in range(k, len(nums)):
            self.popFront(nums, queue, k, i)
            self.popBack(nums, queue, nums[i])
            queue.append(i)
            result.append(nums[queue[0]])

        return result
    

    def popBack(self, nums: list[int], q: deque, val: int) -> None:
        while len(q) > 0 and nums[q[-1]] < val: q.pop()
    

    def popFront(self, nums: list[int], q: deque, k: int, idx: int) -> None:
        if len(q) > 0 and q[0] < (idx - k + 1): q.popleft()
