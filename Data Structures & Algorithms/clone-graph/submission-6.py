class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        visited = {node.val: Node(node.val)}
        queue = deque([node])

        while queue:
            my_node = queue.popleft()
            for child in my_node.neighbors:
                if child.val not in visited:
                    visited[child.val] = Node(child.val)  # queue-д нэмэхдээ тэмдэглэнэ
                    queue.append(child)
                visited[my_node.val].neighbors.append(visited[child.val])

        return visited[node.val]