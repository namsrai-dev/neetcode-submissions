# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:
            return res
        queue = deque([[root, 0]])

        while queue:
            arr = queue.popleft()
            # print("arr",arr)
            node = arr[0]
            level = arr[1]
            if len(res) < level + 1:
                res.append([])
            res[level].append(node.val)
            if node.left:
                queue.append([node.left, level+1])
            if node.right:
                queue.append([node.right, level+1])


        return res
