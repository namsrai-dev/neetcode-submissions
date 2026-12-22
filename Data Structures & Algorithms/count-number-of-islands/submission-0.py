class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        count = 0

        def dfs(r,c):
            
            if r == rows or c == cols or r < 0 or c < 0 or (r, c) in visited:
                return
            print((r,c))
            if grid[r][c] != "1":
                return

            visited.add((r, c))

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for r in range(rows):
            for c in range(cols):
                # print(visited)
                if (r, c) not in visited and grid[r][c] == "1":
                    count += 1
                    dfs(r, c)

        return count