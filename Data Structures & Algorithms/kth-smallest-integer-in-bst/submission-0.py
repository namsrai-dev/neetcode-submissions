# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        res = 0
        def dfs(root):
            nonlocal count
            nonlocal res
            # count += 1

            if root.left:
                dfs(root.left)

            count += 1
            if count == k:
                print(root.val, count , k)
                res = root.val
            


            if root.right:
                dfs(root.right)

        dfs(root)

        return res