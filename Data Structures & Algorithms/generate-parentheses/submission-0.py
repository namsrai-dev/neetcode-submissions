class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(s, op, cl):
            if op == n and cl == n:
                res.append(s)

            if op < n:
                backtrack(s+"(", op+1, cl)
            if op > cl:
                backtrack(s+")", op, cl+1)

        backtrack("(", 1, 0)

        return res
