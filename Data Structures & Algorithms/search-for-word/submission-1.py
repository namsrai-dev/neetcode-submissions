class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()
        rows = len(board)
        cols = len(board[0])
        res = False

        def backtrack(wo, path, r, c):
            nonlocal res

            if len(path) == len(word):
                # print("getting true")
                res = True
                return
            
            if r < 0 or c < 0 or r == rows or c == cols or (r, c) in visited or len(wo) < 1 or board[r][c] != wo[0]:
                return



            visited.add((r, c))
            path.append(board[r][c])
            backtrack(wo[1:], path, r+1, c)
            backtrack(wo[1:], path, r-1, c)
            backtrack(wo[1:], path, r, c+1)
            backtrack(wo[1:], path, r, c-1)

            path.pop()

            visited.remove((r, c))

        for r in range(rows):
            for c in range(cols):
                backtrack(word, [], r, c)


        return res