# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        queue = deque([root])
        print(queue)
        res = None

        while queue:
            node = queue.popleft()
            if self.hasContain(node, p, q):
                res = node
                # if not res:
                #     res = node
                # elif res.val > node.val:
                #     res = node

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return res

    def hasContain(self, root, p, q):
        queue = deque([root])
        res1 = res2 = False
        while queue:
            node = queue.popleft()
            if node == p:
                res1 = True
            elif node == q:
                res2 = True

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return res1 and res2

        return TreeNode()