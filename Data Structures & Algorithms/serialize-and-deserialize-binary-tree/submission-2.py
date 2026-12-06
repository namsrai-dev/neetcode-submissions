# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import ast
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node:
                res.append(node.val)
                queue.append(node.left)
                queue.append(node.right)
            else:
                res.append(node)

        # print(str(res))
        return str(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        res = ast.literal_eval(data)
        counter = 1

        if not res[0]:
            return None

        root = TreeNode(res[0])
        queue = deque([root])


        while queue and counter <= len(res):
            new_root = queue.popleft()
            # print("new_root.val", new_root.val)
            if res[counter]:
                new_root.left = TreeNode(res[counter])
                queue.append(new_root.left)
            counter += 1
            if res[counter]:
                new_root.right = TreeNode(res[counter])
                queue.append(new_root.right)
            counter += 1

        return root
