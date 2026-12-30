# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestKValues(self, root: TreeNode | None, target: float, k: int) -> list[int]:        
        heap = []
        self.helper(root, target, k, heap)
        return [p[1] for p in heap]
    

    def helper(self, node: TreeNode | None, target: float, k: int, heap: list) -> None:
        if node is None: return
        heapq.heappush(heap, (-abs(node.val - target), node.val))
        while len(heap) > k:
            heapq.heappop(heap)
        self.helper(node.left, target, k, heap)
        self.helper(node.right, target, k, heap)
