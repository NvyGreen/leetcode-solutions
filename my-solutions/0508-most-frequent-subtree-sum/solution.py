# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        self.freqs = defaultdict(int)
        self.maxFreq = 0

        def sumHelper(node: TreeNode | None) -> int:
            if node is None:
                return 0
            
            total = node.val + sumHelper(node.left) + sumHelper(node.right)
            self.freqs[total] += 1
            self.maxFreq = max(self.maxFreq, self.freqs[total])
            return total
        
        sumHelper(root)
        result = []

        for total, freq in self.freqs.items():
            if freq == self.maxFreq:
                result.append(total)
        
        return result
