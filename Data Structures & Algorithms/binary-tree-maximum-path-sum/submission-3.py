# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')
        def dfs(root):
            nonlocal res
            if not root:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)

            # print("sum",max(left, 0) + max(right, 0) + root.val)
            res = max(res, (max(left, 0) + max(right, 0) + root.val))
            return max(max(left, 0), max(right, 0)) + root.val

        dfs(root)

        return res