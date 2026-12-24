class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        count = 0
        res = 0

        def bfs(r, c):
            nonlocal count, res
            if r < 0 or r == rows or c < 0 or c == cols or (r,c) in visited:
                return
            if grid[r][c] == 0:
                return
            visited.add((r,c))
            count+=1
            res = max(count, res)
            bfs(r+1,c)
            bfs(r-1,c)
            bfs(r,c+1)
            bfs(r,c-1)


        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visited and grid[r][c] == 1:
                    count = 1 
                    res = max(count, res)
                    visited.add((r,c))
                    bfs(r+1, c)
                    bfs(r-1, c)
                    bfs(r, c+1)
                    bfs(r, c-1)


        return res