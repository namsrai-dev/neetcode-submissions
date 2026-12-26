class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set()
        len_grid = len(grid)

        def bfs(r,c, cnt):
            if r < 0 or r == len_grid or c < 0 or c == len_grid or (r, c) in visited:
                return
            if grid[r][c] <= cnt:
                return

            grid[r][c] = cnt
            visited.add((r,c))

            bfs(r+1,c, cnt+1)
            bfs(r-1,c, cnt+1)
            bfs(r,c+1, cnt+1)
            bfs(r,c-1, cnt+1)


        for r in range(len_grid):
            for c in range(len_grid):
                if grid[r][c] == 0:
                    visited = set()
                    bfs(r+1,c, 1)
                    bfs(r-1,c, 1)
                    bfs(r,c+1, 1)
                    bfs(r,c-1, 1)