# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root = TreeNode(preorder[0])
        idx = inorder.index(preorder[0])
        left, right = inorder[:idx], inorder[idx+1:]
        if len(left) > 0:
            # pass
            # print(left, preorder[1:1+len(left)])
            root.left = self.buildTree(preorder[1:1+len(left)], left)
        if len(right) > 0:
            # print(preorder[1+len(left):], right)
            root.right = self.buildTree(preorder[1+len(left):], right)

        return root