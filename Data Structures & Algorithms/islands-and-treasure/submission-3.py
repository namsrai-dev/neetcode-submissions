class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])

        def bfs(r,c, cnt):
            if r < 0 or r == rows or c < 0 or c == cols or (r, c) in visited:
                return
            if grid[r][c] <= 0 or cnt >= grid[r][c]:
                return

            grid[r][c] = cnt
            visited.add((r,c))

            bfs(r+1,c, cnt+1)
            bfs(r-1,c, cnt+1)
            bfs(r,c+1, cnt+1)
            bfs(r,c-1, cnt+1)

            visited.remove((r,c))


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    visited = set()
                    bfs(r+1,c, 1)
                    bfs(r-1,c, 1)
                    bfs(r,c+1, 1)
                    bfs(r,c-1, 1)