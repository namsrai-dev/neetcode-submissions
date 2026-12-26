class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        visited = set()
        res = 0
        count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    visited.add((r,c))
                    res = -1
                    count += 1
                elif grid[r][c] == 1:
                    count += 1

        def addRoom(r,c):
            if r < 0 or r == rows or c < 0 or c == cols or (r,c) in visited:
                return
            if grid[r][c] == 1:
                queue.append((r,c))
                visited.add((r,c))

        while queue:
            for i in range(len(queue)):
                r,c = queue.popleft()
                
                addRoom(r+1,c)
                addRoom(r-1,c)
                addRoom(r,c+1)
                addRoom(r,c-1)

            res += 1

        # print(count, len(visited))
        if count != len(visited):
            return -1

        return res